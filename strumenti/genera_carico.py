"""Scrive viste/carico.tex: tabella dei volumi e tabella delle operazioni (fase 4).

Uso: python genera_carico.py [mappa.xlsx] [operazioni.xlsx]
     (predefiniti: mappa_volumi_12_12.xlsx e operazioni_candidate_14_12.xlsx)

- I volumi sono il «Valore in uso» del foglio Volumi della mappa (valori calcolati: la mappa deve essere
  stata ricalcolata con Excel o scaricata da Google Sheets). Ogni concetto deve avere esito OK.
- Le operazioni sono quelle con «Scelta finale» = Sì nel foglio Operazioni, numerate 1, 2, ... nell'ordine
  dei codici e raggruppate per classe di utenti, senza le lettere delle viste.
- Stampa la corrispondenza fra codici e numeri: i numeri sono citati a mano in ristrutturazione.tex.
"""
import os
import sys

import openpyxl

QUI = os.path.dirname(os.path.abspath(__file__))
# Nel repository lo script sta in strumenti/, accanto a viste/
VISTE = os.path.join(QUI, '..', 'viste')
if not os.path.isdir(VISTE):
    VISTE = os.path.join(QUI, '..', 'Progetto_LaTeX', 'viste')
USCITA = os.path.join(VISTE, 'carico.tex')
MACCHINE = 25  # numero di macchine dell'impianto (parametro della mappa)

CLASSI = [  # prefisso del codice, titolo del gruppo nella tabella (come le sottosezioni dei requisiti)
    ('A', 'Responsabile delle operazioni di magazzino'),
    ('B', "Tecnico dell'assistenza"),
    ('C', 'Analista delle prestazioni e del gemello digitale'),
]


def migliaia(x):
    """Intero con il punto delle migliaia, all'italiana."""
    return f'{int(round(x)):,}'.replace(',', '.')


def tex(s):
    return str(s).replace('&', r'\&').replace('%', r'\%')


def leggi_volumi(percorso):
    wb = openpyxl.load_workbook(percorso, data_only=True)
    ws = wb['Volumi']
    righe = list(ws.iter_rows(values_only=True))
    intest = righe[0]
    i_id, i_nome, i_tipo = intest.index('ID'), intest.index('Concetto'), intest.index('Tipo')
    i_val, i_esito = intest.index('Valore in uso'), intest.index('Esito')
    volumi = []
    for r in righe[1:]:
        if r[i_id] is None:
            continue
        if r[i_val] is None:
            sys.exit(f'{r[i_id]} {r[i_nome]}: manca il valore in uso (mappa non ricalcolata?)')
        if r[i_esito] != 'OK':
            sys.exit(f'{r[i_id]} {r[i_nome]}: esito {r[i_esito]}')
        volumi.append((r[i_nome], r[i_tipo], r[i_val]))
    return volumi


def leggi_operazioni(percorso):
    wb = openpyxl.load_workbook(percorso, data_only=True)
    ws = wb['Operazioni']
    righe = list(ws.iter_rows(values_only=True))
    intest = righe[0]
    i = {k: intest.index(k) for k in ('Cod.', 'Operazione', 'Tipo', 'Frequenza', 'Scelta finale')}
    scelte = [r for r in righe[1:] if r[i['Cod.']] and r[i['Scelta finale']] == 'Sì']
    scelte.sort(key=lambda r: r[i['Cod.']])
    ops = []
    for r in scelte:
        ops.append(dict(cod=r[i['Cod.']], nome=r[i['Operazione']], tipo=r[i['Tipo']],
                        freq=r[i['Frequenza']]))
    for n, o in enumerate(ops, 1):
        o['n'] = n
    return ops


def tabella_volumi(volumi, blocchi=3):
    per_blocco = -(-len(volumi) // blocchi)
    colonne = [volumi[k * per_blocco:(k + 1) * per_blocco] for k in range(blocchi)]
    spec = '@{}' + r' @{\hspace{1.2em}} '.join(['l c r'] * blocchi) + '@{}'
    out = [r'\begin{table}[htbp]', r'\centering', r'{\footnotesize\setlength{\tabcolsep}{3pt}',
           r'\begin{tabular}{' + spec + '}', r'\toprule',
           ' & '.join([r'\textbf{Concetto} & \textbf{Tipo} & \textbf{Volume}'] * blocchi) + r' \\',
           r'\midrule']
    for k in range(per_blocco):
        celle = []
        for col in colonne:
            if k < len(col):
                nome, tipo, val = col[k]
                celle.append(f'{tex(nome)} & {tipo} & {migliaia(val)}')
            else:
                celle.append(' & & ')
        out.append(' & '.join(celle) + r' \\')
    out += [r'\bottomrule', r'\end{tabular}}',
            r'\caption{Tabella dei volumi (E entità, R relazione).}', r'\label{tab:volumi}',
            r'\end{table}']
    return out


def tabella_operazioni(ops):
    out = [r'\begin{table}[htbp]', r'\centering', r'{\footnotesize',
           r'\begin{tabularx}{\textwidth}{@{}r Y c r@{}}', r'\toprule',
           r'\textbf{N.} & \textbf{Operazione} & \textbf{Tipo} & \textbf{Frequenza} \\']
    for pref, titolo in CLASSI:
        gruppo = [o for o in ops if o['cod'].startswith(pref)]
        out.append(r'\midrule')
        out.append(r'\multicolumn{4}{@{}l}{\textit{' + tex(titolo) + r'}} \\')
        for o in gruppo:
            out.append(f"{o['n']} & {tex(o['nome'])} & {o['tipo']} & {tex(o['freq'])} \\\\  % {o['cod']}")
    out += [r'\bottomrule', r'\end{tabularx}}',
            r'\caption{Tabella delle operazioni (I interattiva, B batch).}', r'\label{tab:operazioni}',
            r'\end{table}']
    return out


def main():
    mappa = sys.argv[1] if len(sys.argv) > 1 else os.path.join(QUI, 'mappa_volumi_12_12.xlsx')
    operazioni = sys.argv[2] if len(sys.argv) > 2 else os.path.join(QUI, 'operazioni_candidate_14_12.xlsx')
    volumi = leggi_volumi(mappa)
    ops = leggi_operazioni(operazioni)
    ent = sum(1 for v in volumi if v[1] == 'E')
    rel = sum(1 for v in volumi if v[1] == 'R')
    righe = [
        '%---------------------------------------------------------',
        '% Generato da strumenti/genera_carico.py: non modificare a mano.',
        f'% Volumi: {os.path.basename(mappa)}; operazioni: {os.path.basename(operazioni)}.',
        '%---------------------------------------------------------',
        r'\subsection{Carico applicativo}',
        r'\label{sec:carico}',
        (r"La tabella~\ref{tab:volumi} riporta i volumi di tutte le entità e le relazioni dello schema "
         rf"integrato, per un impianto di {MACCHINE} macchine. Per i dati anagrafici e per lo stato attuale "
         r"dell'impianto (le collocazioni dei pallet e le presenze dei contenitori) il volume è il numero di "
         r"occorrenze presenti; per i dati storici, come missioni, eventi, misure e interventi, è il numero di "
         r"occorrenze registrate in un anno. La tabella~\ref{tab:operazioni} elenca le operazioni scelte per "
         r"le tre classi di utenti, con il tipo e la frequenza media: su queste si basano le scelte della "
         r"ristrutturazione."),
        '',
    ]
    righe += tabella_volumi(volumi)
    righe.append('')
    righe += tabella_operazioni(ops)
    with open(USCITA, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(righe) + '\n')
    print(f'{ent} entità, {rel} relazioni, {len(ops)} operazioni -> {os.path.normpath(USCITA)}')
    print('Corrispondenza: ' + ', '.join(f"{o['cod']}={o['n']}" for o in ops))


if __name__ == '__main__':
    main()
