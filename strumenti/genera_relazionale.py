"""Traduzione dello schema E-R ristrutturato nel modello relazionale (fase 4, passo 4).

Le tabelle sono scritte qui come dati; lo script:
  1. controlla la traduzione contro il dizionario dei dati (viste/dizionario.tex):
     - ogni attributo di ogni entita' e relazione ha la sua colonna, salvo le eccezioni dichiarate;
     - ogni relazione e' tradotta (tabella o chiave esterna) o tolta per una scelta della ristrutturazione;
     - ogni chiave esterna punta alla chiave primaria di una tabella che esiste, con colonne che esistono;
     - le colonne di una chiave esterna sono tutte facoltative o tutte obbligatorie;
  2. scrive viste/relazionale.tex nella forma scelta:
     - 'righe': una riga «FK: … REFERENCES …» per chiave esterna, come nelle tracce d'esame della docente;
     - 'compatta': tutte le chiavi esterne della tabella su una riga.

Uso:  python genera_relazionale.py [righe|compatta] [--anteprima]
      --anteprima scrive anche le due forme in strumenti/anteprima_<forma>.tex e le compila.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

QUI = Path(__file__).resolve().parent
# Nel repository lo script sta in strumenti/, accanto a viste/
VISTE = QUI.parent / 'viste'
if not VISTE.is_dir():
    VISTE = QUI.parent / 'Progetto_LaTeX' / 'viste'
DIZIONARIO = VISTE / 'dizionario.tex'
USCITA = VISTE / 'relazionale.tex'


# ---------------------------------------------------------------------------------------------------------------
# Tabelle. Attributi: 'Nome' obbligatorio, 'Nome*' facoltativo; la chiave primaria e' in `chiave`.
# fk: (colonne, tabella, colonne della chiave a cui puntano). da: concetti E-R tradotti nella tabella.
# ---------------------------------------------------------------------------------------------------------------
def T(nome, attributi, chiave, fk=(), da=()):
    return dict(nome=nome, attributi=[a.strip() for a in attributi.split(',')], chiave=chiave, fk=list(fk),
                da=list(da))


TABELLE = [
    # --- Magazzino -------------------------------------------------------------------------------------------
    T('ARTICOLO', 'Codice, Descrizione, FormatoVendita, ElementiPerPallet, DurataConservazione', ['Codice'],
      da=['Articolo']),
    T('LOTTO', 'Articolo, Numero, DataProduzione, DataScadenza, Stato', ['Articolo', 'Numero'],
      fk=[(['Articolo'], 'ARTICOLO', ['Codice'])], da=['Lotto', 'Produzione']),
    T('UDC', 'Codice, Tipo, Peso, Lunghezza*, Larghezza*, Altezza*, Articolo*, Lotto*, NumeroElementi*, '
             'BaiaPicking*', ['Codice'],
      fk=[(['Articolo', 'Lotto'], 'LOTTO', ['Articolo', 'Numero']), (['BaiaPicking'], 'BAIA', ['Codice'])],
      da=['UDC', 'Pallet', 'Contenitore', 'Contenuto', 'Presenza']),
    T('CORRIDOIO', 'Numero, TrasloElevatore', ['Numero'],
      fk=[(['TrasloElevatore'], 'MACCHINA', ['Matricola'])], da=['Corridoio', 'Servizio']),
    T('CELLA', 'Codice, Corridoio, Lato, Colonna, Livello, Profondità, AltezzaMassima, PortataMassima, Pallet*',
      ['Codice'], fk=[(['Corridoio'], 'CORRIDOIO', ['Numero']), (['Pallet'], 'UDC', ['Codice'])],
      da=['Ubicazione', 'Cella', 'Appartenenza', 'Collocazione']),
    T('BAIA', 'Codice, Stato, Ingresso, Uscita, Picking', ['Codice'],
      da=['Ubicazione', 'Baia', 'Baia di ingresso', 'Baia di uscita', 'Baia di picking']),
    T('ORDINE', 'Numero, ClienteDestinatario, DataSpedizionePrevista, Stato, BaiaUscita', ['Numero'],
      fk=[(['BaiaUscita'], 'BAIA', ['Codice'])], da=['Ordine', 'Caricamento']),
    T('RICHIESTA', 'Ordine, Articolo, NumeroElementi', ['Ordine', 'Articolo'],
      fk=[(['Ordine'], 'ORDINE', ['Numero']), (['Articolo'], 'ARTICOLO', ['Codice'])], da=['Richiesta']),
    T('MISSIONE', 'Codice, Tipo, Priorità, Stato, IstanteCreazione, IstanteInizio*, IstanteFine*, '
                  'EsitoControllo*, Motivo*, UDC, CellaOrigine*, BaiaOrigine*, CellaDestinazione*, '
                  'BaiaDestinazione*, Ordine*', ['Codice'],
      fk=[(['UDC'], 'UDC', ['Codice']), (['CellaOrigine'], 'CELLA', ['Codice']),
          (['BaiaOrigine'], 'BAIA', ['Codice']), (['CellaDestinazione'], 'CELLA', ['Codice']),
          (['BaiaDestinazione'], 'BAIA', ['Codice']), (['Ordine'], 'ORDINE', ['Numero'])],
      da=['Missione', 'Missione di ingresso', 'Missione di uscita', 'Missione di trasferimento',
          'Trasferimento tra baie', 'Trasferimento tra celle', 'Selezione', 'Ricevimento', 'Stoccaggio',
          'Estrazione', 'Origine baia', 'Destinazione baia', 'Origine cella', 'Destinazione cella',
          'Completamento']),
    T('TRATTO', 'Missione, NumeroOrdine, Macchina, IstanteInizio*, IstanteFine*', ['Missione', 'NumeroOrdine'],
      fk=[(['Missione'], 'MISSIONE', ['Codice']), (['Macchina'], 'MACCHINA', ['Matricola'])],
      da=['Tratto', 'Svolgimento', 'Esecuzione']),
    # --- Assistenza ------------------------------------------------------------------------------------------
    T('MACCHINA', 'Matricola, Tipo, Descrizione, Stato, AnnoInstallazione, PosizioneImpianto, PortataNominale, '
                  'VelocitàNominale, OreFunzionamento, Cicli, CorsaAsseX*, CorsaAsseY*, Larghezza*, Lunghezza*, '
                  'AreaLavoro*, NumeroStazioni*', ['Matricola'],
      da=['Macchina', 'Traslo-elevatore', 'Trasportatore', 'LGV']),
    T('COMPONENTE', 'Macchina, Codice, Descrizione, DataMontaggio, OreFunzionamento, VitaUtile*',
      ['Macchina', 'Codice'], fk=[(['Macchina'], 'MACCHINA', ['Matricola'])], da=['Componente', 'Composizione']),
    T('ATTIVITÀPIANO', 'Macchina, Numero, Descrizione, Periodicità, UnitàMisura, OreUltimaEsecuzione',
      ['Macchina', 'Numero'], fk=[(['Macchina'], 'MACCHINA', ['Matricola'])], da=['Attività del piano', 'Piano']),
    T('RICHIESTAASSISTENZA', 'Numero, Tipo, IstanteRicezione, Descrizione', ['Numero'],
      da=['Richiesta di assistenza', 'Richiesta del committente', 'Richiesta automatica', 'Richiesta per guasto']),
    T('GUASTO', 'Macchina, Istante, Descrizione, Gravità, Stato, IstanteAllarme, NumeroAllarme, Richiesta',
      ['Macchina', 'Istante'],
      fk=[(['Macchina'], 'MACCHINA', ['Matricola']),
          (['Macchina', 'IstanteAllarme', 'NumeroAllarme'], 'ALLARME', ['Macchina', 'Istante', 'Numero']),
          (['Richiesta'], 'RICHIESTAASSISTENZA', ['Numero'])],
      da=['Guasto', 'Segnalazione', 'Origine', 'Notifica']),
    T('PROGRAMMAZIONE', 'Richiesta, Numero, DataDecisione, DataPrevista', ['Richiesta', 'Numero'],
      fk=[(['Richiesta'], 'RICHIESTAASSISTENZA', ['Numero'])], da=['Programmazione', 'Pianificazione']),
    T('INTERVENTO', 'Numero, Tipo, Data, OraInizio, OraFine, DescrizioneLavoro, Esito, Causa*, DurataFermo*',
      ['Numero'], da=['Intervento', 'Intervento preventivo', 'Intervento correttivo']),
    T('TECNICO', 'Matricola, Nome, Cognome, Telefono, Specializzazione', ['Matricola'], da=['Tecnico']),
    T('RICAMBIO', 'Codice, Descrizione, QuantitàDisponibile, ScortaMinima', ['Codice'], da=['Ricambio']),
    T('RIORDINO', 'Numero, Data, QuantitàRichiesta, DataConsegna*, Tecnico, Ricambio', ['Numero'],
      fk=[(['Tecnico'], 'TECNICO', ['Matricola']), (['Ricambio'], 'RICAMBIO', ['Codice'])],
      da=['Riordino', 'Emissione', 'Rifornimento']),
    T('MANUTENZIONE', 'Intervento, Macchina', ['Intervento', 'Macchina'],
      fk=[(['Intervento'], 'INTERVENTO', ['Numero']), (['Macchina'], 'MACCHINA', ['Matricola'])],
      da=['Manutenzione']),
    T('PARTECIPAZIONE', 'Intervento, Tecnico, OreLavorate', ['Intervento', 'Tecnico'],
      fk=[(['Intervento'], 'INTERVENTO', ['Numero']), (['Tecnico'], 'TECNICO', ['Matricola'])],
      da=['Partecipazione']),
    T('RISOLUZIONE', 'Intervento, Macchina, IstanteGuasto', ['Intervento', 'Macchina', 'IstanteGuasto'],
      fk=[(['Intervento'], 'INTERVENTO', ['Numero']),
          (['Macchina', 'IstanteGuasto'], 'GUASTO', ['Macchina', 'Istante'])], da=['Risoluzione']),
    T('ATTUAZIONE', 'Intervento, Macchina, Attività', ['Intervento', 'Macchina', 'Attività'],
      fk=[(['Intervento'], 'INTERVENTO', ['Numero']),
          (['Macchina', 'Attività'], 'ATTIVITÀPIANO', ['Macchina', 'Numero'])], da=['Attuazione']),
    T('SOSTITUZIONE', 'Intervento, Macchina, Componente', ['Intervento', 'Macchina', 'Componente'],
      fk=[(['Intervento'], 'INTERVENTO', ['Numero']),
          (['Macchina', 'Componente'], 'COMPONENTE', ['Macchina', 'Codice'])], da=['Sostituzione']),
    T('UTILIZZO', 'Intervento, Ricambio, Quantità', ['Intervento', 'Ricambio'],
      fk=[(['Intervento'], 'INTERVENTO', ['Numero']), (['Ricambio'], 'RICAMBIO', ['Codice'])], da=['Utilizzo']),
    T('COMPATIBILITÀ', 'Ricambio, Macchina, Componente, Modifiche', ['Ricambio', 'Macchina', 'Componente'],
      fk=[(['Ricambio'], 'RICAMBIO', ['Codice']),
          (['Macchina', 'Componente'], 'COMPONENTE', ['Macchina', 'Codice'])], da=['Compatibilità']),
    T('RIFERIMENTO', 'Richiesta, Macchina', ['Richiesta', 'Macchina'],
      fk=[(['Richiesta'], 'RICHIESTAASSISTENZA', ['Numero']), (['Macchina'], 'MACCHINA', ['Matricola'])],
      da=['Riferimento']),
    T('SCADENZA', 'Richiesta, Macchina, Attività', ['Richiesta', 'Macchina', 'Attività'],
      fk=[(['Richiesta'], 'RICHIESTAASSISTENZA', ['Numero']),
          (['Macchina', 'Attività'], 'ATTIVITÀPIANO', ['Macchina', 'Numero'])], da=['Scadenza']),
    T('USURA', 'Richiesta, Macchina, Componente', ['Richiesta', 'Macchina', 'Componente'],
      fk=[(['Richiesta'], 'RICHIESTAASSISTENZA', ['Numero']),
          (['Macchina', 'Componente'], 'COMPONENTE', ['Macchina', 'Codice'])], da=['Usura']),
    T('EVASIONE', 'Richiesta, Programmazione, Intervento', ['Richiesta', 'Programmazione', 'Intervento'],
      fk=[(['Richiesta', 'Programmazione'], 'PROGRAMMAZIONE', ['Richiesta', 'Numero']),
          (['Intervento'], 'INTERVENTO', ['Numero'])], da=['Evasione']),
    # --- Prestazioni -----------------------------------------------------------------------------------------
    T('SENSORE', 'Codice, Tipo, Grandezza, UnitàMisura, IntervalloCampionamento, Nome*, Macchina*, Zona*, '
                 'ValoreMinimo*, ValoreMassimo*', ['Codice'],
      fk=[(['Macchina'], 'MACCHINA', ['Matricola'])],
      da=['Sensore', 'Sensore di macchina', 'Sensore ambientale', 'Installazione']),
    T('MISURA', 'Sensore, Istante, Valore', ['Sensore', 'Istante'], fk=[(['Sensore'], 'SENSORE', ['Codice'])],
      da=['Misura', 'Lettura']),
    T('CAMBIODISTATO', 'Macchina, Istante, Numero, StatoPrecedente, StatoNuovo', ['Macchina', 'Istante', 'Numero'],
      fk=[(['Macchina'], 'MACCHINA', ['Matricola'])], da=['Evento', 'Cambio di stato', 'Generazione']),
    T('ALLARME', 'Macchina, Istante, Numero, CodiceAllarme, Gravità', ['Macchina', 'Istante', 'Numero'],
      fk=[(['Macchina'], 'MACCHINA', ['Matricola'])], da=['Evento', 'Allarme', 'Generazione']),
    T('FINETRATTO', 'Macchina, Istante, Numero, Missione, Tratto', ['Macchina', 'Istante', 'Numero'],
      fk=[(['Macchina'], 'MACCHINA', ['Matricola']), (['Missione', 'Tratto'], 'TRATTO', ['Missione', 'NumeroOrdine'])],
      da=['Evento', 'Fine tratto', 'Generazione', 'Conclusione']),
    T('INDICATORE', 'Codice, Nome, Formula, UnitàMisura, Soglia, ValoreObiettivo*', ['Codice'], da=['Indicatore']),
    T('TURNO', 'Data, FasciaOraria', ['Data', 'FasciaOraria'], da=['Turno']),
    T('VALOREREALE', 'Macchina, Indicatore, DataTurno, FasciaTurno, Valore',
      ['Macchina', 'Indicatore', 'DataTurno', 'FasciaTurno'],
      fk=[(['Macchina'], 'MACCHINA', ['Matricola']), (['Indicatore'], 'INDICATORE', ['Codice']),
          (['DataTurno', 'FasciaTurno'], 'TURNO', ['Data', 'FasciaOraria'])],
      da=['Valore reale', 'Calcolo', 'Valutazione', 'Periodo']),
    T('VERSIONEGEMELLO', 'Numero, DataCalibrazione, ErroreMedio*, SimulazioniRiferimento, LivelloIntegrazione',
      ['Numero'], da=['Versione del gemello']),
    T('REPLICAVIRTUALE', 'Macchina, Numero, Velocità, Accelerazione, TempoPresa, TempoDeposito',
      ['Macchina', 'Numero'], fk=[(['Macchina'], 'MACCHINA', ['Matricola'])],
      da=['Replica virtuale', 'Rappresentazione']),
    T('STRUTTURA', 'Macchina, Replica, Versione', ['Macchina', 'Replica', 'Versione'],
      fk=[(['Macchina', 'Replica'], 'REPLICAVIRTUALE', ['Macchina', 'Numero']),
          (['Versione'], 'VERSIONEGEMELLO', ['Numero'])], da=['Struttura']),
    T('SCENARIO', 'Codice, Tipo, Nome, Descrizione, DataTurno*, FasciaTurno*, ScenarioBase*', ['Codice'],
      fk=[(['DataTurno', 'FasciaTurno'], 'TURNO', ['Data', 'FasciaOraria']),
          (['ScenarioBase'], 'SCENARIO', ['Codice'])],
      da=['Scenario', 'Scenario di riferimento', 'Scenario ipotetico', 'Riproduzione', 'Base']),
    T('CONDIZIONE', 'Scenario, Numero, Tipo, Descrizione, Valore*, Macchina*', ['Scenario', 'Numero'],
      fk=[(['Scenario'], 'SCENARIO', ['Codice']), (['Macchina'], 'MACCHINA', ['Matricola'])],
      da=['Condizione', 'Definizione', 'Coinvolgimento']),
    T('SIMULAZIONE', 'Scenario, Versione, Numero, Data, Durata', ['Scenario', 'Versione', 'Numero'],
      fk=[(['Scenario'], 'SCENARIO', ['Codice']), (['Versione'], 'VERSIONEGEMELLO', ['Numero'])],
      da=['Simulazione', 'Realizzazione', 'Impiego']),
    T('VALOREPREVISTO', 'Scenario, Versione, Simulazione, Macchina, Indicatore, Valore',
      ['Scenario', 'Versione', 'Simulazione', 'Macchina', 'Indicatore'],
      fk=[(['Scenario', 'Versione', 'Simulazione'], 'SIMULAZIONE', ['Scenario', 'Versione', 'Numero']),
          (['Macchina'], 'MACCHINA', ['Matricola']), (['Indicatore'], 'INDICATORE', ['Codice'])],
      da=['Valore previsto', 'Previsione', 'Stima', 'Proiezione']),
]

# Concetti dello schema E-R che non diventano tabelle o colonne, per una scelta della ristrutturazione.
TOLTI = {
    'Consegna': "R10: la baia di una missione di uscita e' quella del suo ordine (in attesa del collega)",
}
# Attributi del dizionario che non diventano colonne di una tabella in cui finisce la loro entita'.
ATTRIBUTI_NON_TRADOTTI = {
    ('Ubicazione', 'Stato', 'CELLA'): "R08 soluzione (c): lo stato della cella coincide con Pallet vuoto o pieno",
}
# Colonne nuove della ristrutturazione, oltre a chiavi esterne e attributi del dizionario.
COLONNE_NUOVE = {
    'UDC': {'Tipo'}, 'BAIA': {'Ingresso', 'Uscita', 'Picking'}, 'MISSIONE': {'Tipo'}, 'MACCHINA': {'Tipo'},
    'RICHIESTAASSISTENZA': {'Tipo'}, 'INTERVENTO': {'Tipo'}, 'SENSORE': {'Tipo'}, 'SCENARIO': {'Tipo'},
    'VERSIONEGEMELLO': {'SimulazioniRiferimento'},  # R12b: n, scelta del 12/12
}

# Chiavi alternative (vincoli di chiave oltre alla primaria): (tabella, colonne, perche').
CHIAVI_ALTERNATIVE = [
    ('CELLA', ['Corridoio', 'Lato', 'Colonna', 'Livello', 'Profondità'], 'secondo identificatore della cella'),
    ('CELLA', ['Pallet'], 'Collocazione è uno a uno'),
    ('CORRIDOIO', ['TrasloElevatore'], 'Servizio è uno a uno'),
    ('GUASTO', ['Macchina', 'IstanteAllarme', 'NumeroAllarme'], 'Origine è uno a uno'),
    ('GUASTO', ['Richiesta'], 'Notifica è uno a uno'),
    ('SENSORE', ['Macchina', 'Nome'], 'secondo identificatore del sensore di macchina'),
    ('FINETRATTO', ['Missione', 'Tratto'], 'Conclusione è uno a uno'),
    ('SCENARIO', ['DataTurno', 'FasciaTurno'], 'Riproduzione è uno a uno'),
]

# Vincoli di dominio non ovvi (decisione D4): (attributi, valori).
DOMINI = [
    ('UDC.Tipo', '\\emph{pallet}, \\emph{contenitore}'),
    ('BAIA.Ingresso, Uscita, Picking', r'\emph{sì}, \emph{no}'),
    ('LOTTO.Stato', '\\emph{bloccato}, \\emph{sbloccato}'),
    ('BAIA.Stato', '\\emph{libera}, \\emph{occupata}'),
    ('MISSIONE.Tipo', '\\emph{ingresso}, \\emph{uscita}, \\emph{trasferimento tra baie}, '
                      '\\emph{trasferimento tra celle}'),
    ('MISSIONE.Stato', '\\emph{in coda}, \\emph{in esecuzione}, \\emph{completata}, \\emph{annullata}'),
    ('ORDINE.Stato', '\\emph{ricevuto}, \\emph{rilasciato}, \\emph{in preparazione}, \\emph{evaso}'),
    ('MACCHINA.Tipo', '\\emph{traslo-elevatore}, \\emph{trasportatore}, \\emph{LGV}'),
    ('MACCHINA.Stato; CAMBIODISTATO.StatoPrecedente, StatoNuovo',
     '\\emph{in lavoro}, \\emph{in attesa}, \\emph{in errore}, \\emph{in manutenzione}'),
    ('GUASTO.Stato', '\\emph{aperto}, \\emph{risolto}'),
    ('GUASTO.Gravità', 'intero da 1 a 10'),
    ('ALLARME.Gravità', '\\emph{avviso}, \\emph{anomalia}, \\emph{blocco}'),
    ('RICHIESTAASSISTENZA.Tipo', '\\emph{del committente}, \\emph{automatica}, \\emph{per guasto}'),
    ('INTERVENTO.Tipo', '\\emph{preventivo}, \\emph{correttivo}'),
    ('INTERVENTO.Esito', '\\emph{completato}, \\emph{da completare}'),
    ('TECNICO.Specializzazione', '\\emph{meccanica}, \\emph{elettrica}, \\emph{software}'),
    ('ATTIVITÀPIANO.UnitàMisura', '\\emph{ore}, \\emph{giorni}'),
    ('SENSORE.Tipo', '\\emph{di macchina}, \\emph{ambientale}'),
    ('TURNO.FasciaOraria (e FasciaTurno)', '\\emph{mattino}, \\emph{pomeriggio}, \\emph{notte}'),
    ('VERSIONEGEMELLO.LivelloIntegrazione', '\\emph{modello digitale}, \\emph{ombra digitale}, '
                                            '\\emph{gemello digitale}'),
    ('SCENARIO.Tipo', '\\emph{di riferimento}, \\emph{ipotetico}'),
    ('CONDIZIONE.Tipo', '\\emph{fermo}, \\emph{parametro modificato}, \\emph{profilo degli ordini}, '
                        '\\emph{turno aggiuntivo}'),
]
TIPI_STANDARD = ("Gli altri attributi hanno i domini consueti: codici, nomi, descrizioni e gli altri testi sono "
                 "stringhe; numeri, anni, quantità, cicli, priorità e contatori sono interi non negativi; date e "
                 "istanti sono date e date con ora, l'ora di inizio e quella di fine dell'intervento sono orari; "
                 "ore, durate, tempi e grandezze fisiche (pesi, dimensioni, corse, portate, velocità, "
                 "accelerazioni) sono numeri decimali non negativi; soglie, errori e valori sono numeri decimali.")


# ---------------------------------------------------------------------------------------------------------------
# Controlli
# ---------------------------------------------------------------------------------------------------------------
PAROLE_VUOTE = {'di', 'del', 'della', 'dello', 'dei', 'degli', 'delle', "d'", "all'", "nell'", 'a', 'al', 'alla'}


def colonna(nome_diz):
    """«Istante di creazione» -> «IstanteCreazione»; «Numero d'ordine» -> «NumeroOrdine»."""
    nome = nome_diz.replace("d'", "d' ").replace("all'", "all' ").replace("nell'", "nell' ")
    pezzi = [p for p in nome.split() if p.lower() not in PAROLE_VUOTE]
    return ''.join(p[0].upper() + p[1:] for p in pezzi)


def righe_dizionario():
    testo = DIZIONARIO.read_text(encoding='utf-8')
    blocchi = testo.split(r'\begin{xltabular}')[1:]
    out = []
    for b in blocchi:
        corpo = b.split(r'\endfoot', 1)[1].split(r'\end{xltabular}', 1)[0]
        righe = []
        for r in corpo.split(r'\\'):
            r = r.replace(r'\rigadiz', '').strip()
            if '&' in r:
                righe.append([c.strip() for c in r.split('&')])
        out.append(righe)
    return out  # [entita', relazioni]


def attributi_diz(campo):
    """«Codice, Dimensioni (Lunghezza, Larghezza, Altezza), Vita utile (0,1)» -> nomi semplici."""
    if campo.strip() in ('--', ''):
        return []
    campo = re.sub(r'\s*\(0,1\)', '', campo)
    campo = re.sub(r'\w+ \(([^)]*)\)', r'\1', campo)  # attributo composto: i suoi componenti
    return [a.strip() for a in campo.split(',') if a.strip()]


def controlla():
    errori = []
    per_nome = {t['nome']: t for t in TABELLE}
    if len(per_nome) != len(TABELLE):
        errori.append('due tabelle con lo stesso nome')
    entita, relazioni = righe_dizionario()
    tradotti = {}
    for t in TABELLE:
        for c in t['da']:
            tradotti.setdefault(c, []).append(t['nome'])
    nomi_entita = [r[0] for r in entita]
    nomi_relazioni = [r[0] for r in relazioni]
    for n in nomi_entita + nomi_relazioni:
        if n not in tradotti and n not in TOLTI:
            errori.append(f'concetto non tradotto: {n}')
    for n in tradotti:
        if n not in nomi_entita + nomi_relazioni:
            errori.append(f'concetto sconosciuto in `da`: {n}')
    # attributi
    usati = {t['nome']: set() for t in TABELLE}
    for r in entita + relazioni:
        nome, campo = r[0], r[2] if r in entita else r[3]
        for a in attributi_diz(campo):
            for tn in tradotti.get(nome, []):
                if (nome, a, tn) in ATTRIBUTI_NON_TRADOTTI:
                    continue
                cols = [x.rstrip('*') for x in per_nome[tn]['attributi']]
                if colonna(a) not in cols:
                    errori.append(f'{nome}.{a}: manca la colonna {colonna(a)} in {tn}')
                usati[tn].add(colonna(a))
    for t in TABELLE:
        cols = [x.rstrip('*') for x in t['attributi']]
        nulli = {x.rstrip('*') for x in t['attributi'] if x.endswith('*')}
        if len(set(cols)) != len(cols):
            errori.append(f"{t['nome']}: colonne ripetute")
        for k in t['chiave']:
            if k not in cols:
                errori.append(f"{t['nome']}: la chiave {k} non è una colonna")
            if k in nulli:
                errori.append(f"{t['nome']}: la chiave {k} ammette nulli")
        in_fk = set()
        for fc, rt, rc in t['fk']:
            in_fk |= set(fc)
            if rt not in per_nome:
                errori.append(f"{t['nome']}: FK verso la tabella sconosciuta {rt}")
                continue
            if rc != per_nome[rt]['chiave']:
                errori.append(f"{t['nome']}: FK {fc} non punta alla chiave primaria di {rt}")
            if len(fc) != len(rc):
                errori.append(f"{t['nome']}: FK {fc} ha {len(fc)} colonne, la chiave di {rt} {len(rc)}")
            for c in fc:
                if c not in cols:
                    errori.append(f"{t['nome']}: la colonna {c} della FK non esiste")
            facoltative = {c in nulli for c in fc if c not in t['chiave']}
            if len(facoltative) > 1:
                errori.append(f"{t['nome']}: la FK {fc} mescola colonne facoltative e obbligatorie")
        extra = set(cols) - usati[t['nome']] - in_fk - COLONNE_NUOVE.get(t['nome'], set())
        if extra:
            errori.append(f"{t['nome']}: colonne che non vengono dal dizionario né da chiavi esterne: {sorted(extra)}")
    for tn, cols, _p in CHIAVI_ALTERNATIVE:
        if tn not in per_nome or any(c not in [x.rstrip('*') for x in per_nome[tn]['attributi']] for c in cols):
            errori.append(f'chiave alternativa sbagliata: {tn} {cols}')
    return errori


# ---------------------------------------------------------------------------------------------------------------
# LaTeX
# ---------------------------------------------------------------------------------------------------------------
def tex_attributo(a, chiave):
    nome, nullo = a.rstrip('*'), a.endswith('*')
    s = rf'\underline{{{nome}}}' if nome in chiave else nome
    return s + ('*' if nullo else '')


def tex_colonne(cols):
    return cols[0] if len(cols) == 1 else '(' + ', '.join(cols) + ')'


def chiave_tex(tabella, colonne):
    """Chiave alternativa nel testo, senza sillabare i nomi (\\mbox)."""
    mb = lambda x: r'\mbox{' + x + '}'
    return mb(tabella) + ' (' + ', '.join(mb(c) for c in colonne) + ')'


def tex_tabella(t, forma):
    riga = rf"\tabrel{{{t['nome']}}}{{{', '.join(tex_attributo(a, t['chiave']) for a in t['attributi'])}}}"
    if not t['fk']:
        return riga
    if forma == 'righe':
        fks = [rf"\fkrel{{{tex_colonne(fc)} \textbf{{REFERENCES}} {rt} ({', '.join(rc)})}}" for fc, rt, rc in t['fk']]
        return riga + '\n' + '\n'.join(fks)
    voci = '; '.join(rf"{tex_colonne(fc)} $\to$ {rt}" for fc, rt, _rc in t['fk'])
    return riga + '\n' + rf'\fkrel{{{voci}}}'


def scrivi_tex(forma):
    out = [
        '%' + '-' * 57,
        '% Generato da strumenti/genera_relazionale.py (forma: ' + forma + '): non modificare a mano.',
        '%' + '-' * 57,
        r'\subsection{Traduzione nel modello relazionale}',
        r'\label{sec:relazionale}',
        r'\providecommand{\tabrel}[2]{\par\noindent\hangindent=1.6em\hangafter=1\textbf{#1}(#2)\par}',
        r'\providecommand{\fkrel}[1]{\par\nopagebreak\noindent\hangindent=3.2em\hangafter=1\hspace*{1.6em}\textbf{FK}: #1\par}',
        r"Lo schema della figura~\ref{fig:er-ristrutturato} si traduce nelle tabelle seguenti: chiave primaria "
        "sottolineata, asterisco sugli attributi che ammettono valori nulli e, sotto ogni tabella, "
        + ("le chiavi esterne (FK) con la chiave a cui puntano." if forma == 'righe' else
           "le chiavi esterne (FK) con la tabella a cui puntano."),
        r'\subsubsection{Tabelle e chiavi esterne}',
        r'{\small\setlength{\parskip}{0pt}\raggedright\hyphenpenalty=10000\exhyphenpenalty=10000',
    ]
    for t in TABELLE:
        out.append(tex_tabella(t, forma))
        out.append(r"\vspace{0pt}")
    out.append('}')
    alt = '; '.join(chiave_tex(tn, cols) for tn, cols, _p in CHIAVI_ALTERNATIVE)
    per_nome = {t['nome']: t for t in TABELLE}
    con_nulli = [chiave_tex(tn, cols) for tn, cols, _p in CHIAVI_ALTERNATIVE
                 if any(c + '*' in per_nome[tn]['attributi'] for c in cols)]
    out += [
        r'\subsubsection{Vincoli di chiave}',
        r"{\sloppy Oltre alle chiavi primarie, sono chiavi anche: " + alt + ". Quelle con colonne facoltative ("
        + ', '.join(con_nulli) + r") valgono per le righe in cui le colonne sono piene.\par}",
        r'\subsubsection{Vincoli di dominio}',
        TIPI_STANDARD + " Gli attributi con un elenco di valori sono i seguenti.",
        r'\par\smallskip',
        r'{\small\hyphenpenalty=10000\exhyphenpenalty=10000',
        # due coppie di colonne affiancate: la tabella occupa circa meta' dell'altezza
        r'\noindent\begin{tabularx}{\textwidth}{@{}>{\raggedright\arraybackslash}p{3.9cm}'
        r'>{\raggedright\arraybackslash}X@{\hspace{1.2em}}>{\raggedright\arraybackslash}p{3.9cm}'
        r'>{\raggedright\arraybackslash}X@{}}',
        r'\toprule',
        r'\textbf{Attributi} & \textbf{Valori} & \textbf{Attributi} & \textbf{Valori} \\',
        r'\midrule',
    ]
    meta = (len(DOMINI) + 1) // 2
    sx, dx = DOMINI[:meta], DOMINI[meta:] + [('', '')] * (2 * meta - len(DOMINI))
    spezza = lambda a: a.replace('.', '.\\allowbreak ')  # a capo dopo il nome della tabella
    out += [rf'{spezza(a1)} & {v1} & {spezza(a2)} & {v2} \\' for (a1, v1), (a2, v2) in zip(sx, dx)]
    out += [r'\bottomrule', r'\end{tabularx}}', '']
    return '\n'.join(out)


ANTEPRIMA = r"""\documentclass{article}
\usepackage[italian]{babel}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{geometry}
\geometry{a4paper, margin=2cm}
\usepackage{booktabs,tabularx}
\usepackage{helvet}
\renewcommand{\familydefault}{\sfdefault}
\makeatletter
\renewcommand\paragraph{\@startsection{paragraph}{4}{\z@}{1.0ex \@plus .3ex \@minus .2ex}{-0.6em}{\normalfont\normalsize\bfseries\color{black}}}
\makeatother
\usepackage{xcolor}
\begin{document}
\section{Progettazione logica}
\setcounter{subsection}{2}
\input{FILE}
\end{document}
"""


def anteprima(forma, tex):
    sorgente = QUI / f'relazionale_{forma}.tex'
    sorgente.write_text(tex, encoding='utf-8')
    doc = QUI / f'anteprima_{forma}.tex'
    doc.write_text(ANTEPRIMA.replace('FILE', sorgente.stem), encoding='utf-8')
    pdflatex = shutil.which('pdflatex') or 'pdflatex'
    for _ in range(2):
        r = subprocess.run([pdflatex, '-interaction=nonstopmode', '-halt-on-error', doc.name], cwd=QUI,
                           capture_output=True, text=True, encoding='utf-8', errors='replace')
    log = (QUI / f'anteprima_{forma}.log').read_text(encoding='utf-8', errors='replace')
    pagine = re.search(r'Output written on .*?\((\d+) pages?', log)
    overfull = log.count('Overfull')
    print(f"  {forma}: {pagine.group(1) if pagine else '?'} pagine, {overfull} overfull, exit {r.returncode}")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    forma = args[0] if args else 'righe'
    errori = controlla()
    print(f'{len(TABELLE)} tabelle, {sum(len(t["fk"]) for t in TABELLE)} chiavi esterne')
    if errori:
        print('ERRORI:')
        for e in errori:
            print('  -', e)
        sys.exit(1)
    print('Controlli: OK')
    USCITA.write_text(scrivi_tex(forma), encoding='utf-8')
    print(f'Scritto {USCITA} (forma: {forma})')
    if '--anteprima' in sys.argv:
        for f in ('righe', 'compatta'):
            anteprima(f, scrivi_tex(f))


if __name__ == '__main__':
    main()
