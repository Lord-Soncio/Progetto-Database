# Progetto Basi di Dati: System Logistics (Copper Golem)

Sorgenti LaTeX del progetto, PDF compilato e strumenti per rigenerare le tabelle della fase 4.

**Consegna della fase 4:** martedì 22 dicembre 2026.

**Limite:** 25 pagine in tutto. Oggi il PDF ne ha esattamente 25, con circa 4 righe libere sotto la bibliografia: ogni aggiunta va compensata.

## Struttura

| Percorso | Contenuto |
|---|---|
| `main.tex`, `titlepage.tex`, `ref.bib` | Documento principale (dal template del corso), frontespizio, bibliografia |
| `viste/` | Un file per ogni parte. Sezione 1: `*_requisiti.tex`; sezione 2: `*_analisi.tex`; sezione 3: `*_progettazione.tex`, `integrazione.tex`, `*_er.tex`, `dizionario.tex`, `vincoli.tex`; sezione 4: `carico.tex`, `ristrutturazione.tex`, `ristrutturato_er.tex`, `relazionale.tex` |
| `build/main.pdf` | PDF compilato (versionato: ricompilatelo e committatelo dopo ogni modifica) |
| `strumenti/` | Generatori di `viste/carico.tex` e `viste/relazionale.tex`, con i due Excel che leggono |
| `note/` | Documenti di lavoro: revisione da discutere, domande alla docente, programma della fase 4, note di sviluppo |

## Compilare

**Overleaf.** Caricate la cartella (oppure collegate il repository GitHub) e scegliete `main.tex` come documento principale. I pacchetti usati ci sono tutti.

**In locale con MiKTeX o TeX Live**, dalla cartella del repository:

```
pdflatex -interaction=nonstopmode -output-directory=build main.tex
BIBINPUTS=. bibtex build/main
pdflatex -interaction=nonstopmode -output-directory=build main.tex
pdflatex -interaction=nonstopmode -output-directory=build main.tex
```

In PowerShell la seconda riga è `$env:BIBINPUTS="."; bibtex build/main`.

**Dopo ogni modifica** controllate che le pagine siano ancora 25 (`pdfinfo build/main.pdf`) e che il log non abbia «Overfull» né riferimenti non definiti.

## Tabelle generate (non modificatele a mano)

`viste/carico.tex` e `viste/relazionale.tex` sono scritti da due script: una modifica a mano si perde alla rigenerazione successiva. Gli script vanno lanciati dalla cartella del repository.

- **Volumi e operazioni (tabelle 6 e 7)**
  - Serve Python con openpyxl (`pip install openpyxl`).
  - Comando: `python strumenti/genera_carico.py [mappa.xlsx] [operazioni.xlsx]`.
  - Senza argomenti legge `strumenti/mappa_volumi_12_12.xlsx` e `strumenti/operazioni_candidate_14_12.xlsx`.
  - Gli Excel devono avere i valori calcolati: salvati da Excel, oppure scaricati da Google Sheets come .xlsx.
  - Per cambiare un volume o una frequenza: salvate una copia datata dell'Excel in `strumenti/` e passatela come argomento, oppure aggiornate il nome predefinito nello script.
  - **Attenzione:** i numeri «Op. N» citati in `viste/ristrutturazione.tex` sono scritti a mano. Se cambiano le operazioni scelte, lo script stampa la nuova corrispondenza fra codici e numeri, e il testo va aggiornato.
  - Un volume cambiato va riportato anche nelle tavole dei costi della 4.2.1, se il concetto vi compare.
- **Traduzione relazionale (sezione 4.3)**
  - Comando: `python strumenti/genera_relazionale.py`, solo libreria standard.
  - Le tabelle sono scritte come dati dentro lo script, insieme ai domini (`DOMINI`) e alle chiavi alternative.
  - Prima di scrivere, lo script controlla la traduzione contro `viste/dizionario.tex` (attributi, relazioni, chiavi esterne) e si ferma se trova incoerenze.

## Regole che ci siamo dati per il PDF

- Le viste si chiamano per nome (responsabile magazzino, tecnico assistenza, analista prestazioni), mai con le lettere A, B, C. Niente codici di lavoro (A01, R08, G05…): le operazioni sono «Op. 1…25».
- Nel PDF non vanno note di metodo, elenchi di lavoro, ambiguità o «non presente nei requisiti»: queste cose vanno in `note/`.
- Niente trattini lunghi «—».
- Schemi E-R:
  - attributi a scaletta, con linee solo orizzontali e verticali;
  - cardinalità vicino al rombo e a sinistra del collegamento, percorso dall'entità verso il rombo;
  - identificatori composti con la linea che taglia attributi e collegamenti e il pallino pieno;
  - incroci con l'archetto;
  - niente relazioni ternarie.

## Cosa resta da decidere

Tutto è in `note/revisione_finale_14_12.md`:
- **parte 2:** tratti per missione, programmazioni ed evasioni, regole delle ridondanze, integrità referenziale. Ognuno ha già una proposta;
- **parte 3:** cinque scelte già prese che vale la pena riconsiderare;
- **parte 4:** segnalazioni minori.

In sospeso, in attesa di altri:
- la relazione Consegna, tolta, aspetta la conferma della vista magazzino;
- lo stato della cella non tradotto e i vincoli nati dall'eliminazione delle gerarchie aspettano la risposta della docente (`note/domande_professoressa.md`).

La storia delle decisioni prese finora è in `note/note_sviluppo_progetto.md`.
