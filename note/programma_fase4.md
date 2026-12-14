# Programma di lavoro – Fase 4 (progetto logico)

Preparato il 09/12/2026. Consegna: **martedì 22/12/2026**.

Si consegna il documento intero (fasi 1–4), come per la fase 3, in
`Versioni Consegnate/Fase4_CopperGolem_SystemLogistics.pdf`. È l'ultima consegna in PDF: la fase 5 si presenta con il video.

## 1. Cosa chiede la fase 4

Dalle slide del corso (`Slide del corso/progetto.pdf`, slide 9):
1. ristrutturazione dello schema E-R;
2. carico applicativo: tabella dei volumi e tabella delle operazioni;
3. valutazione dei costi per almeno 2 operazioni;
4. traduzione dello schema ristrutturato nel modello relazionale, con i vincoli di dominio, di chiave e di integrità referenziale.

Il progetto finale non deve superare **25 pagine**.

Riferimenti:
- libro, cap. 8 (`Libro di riferimento del corso/Markdown/Capitolo_08.md`):
  - 8.2: carico e costi;
  - 8.3: i quattro passi della ristrutturazione;
  - 8.4: traduzione e tabelle riassuntive;
  - 8.5: esempio completo.
- TurtleBox, sezione 4 (pp. 16–23):
  - ristrutturazione;
  - tabelle del carico;
  - costi di due dati derivati, con tabelle degli accessi;
  - figura dello schema ristrutturato;
  - tabelle con le chiavi esterne.

## 2. Da dove partiamo

- **Schema integrato (fase 3):**
  - 58 entità e 57 relazioni;
  - 11 gerarchie (Missione e Ubicazione su due livelli);
  - un attributo composto (Dimensioni del pallet).
- **In `note_sviluppo_progetto.md`:**
  - volumi (17 voci) e operazioni (19, da OA1 a OC7), scritti il 06/11, prima della fase 3. Mancano i concetti nati dopo: richieste, programmazioni, riordini, turni, versioni, condizioni, tratti…;
  - regole di derivazione, tolte dal PDF il 06/12 «da riprendere nella fase 4»;
  - ridondanze rimandate alla fase 4 nella revisione dell'08/12.
- **Ridondanze già dichiarate nel PDF** (3.4, punto 5): stato della macchina, istante di fine del tratto, Segnalazione.
- **Pagine:** il PDF attuale ne ha 18, quindi restano **circa 7 pagine** per la fase 4.

## 3. Struttura proposta della sezione 4

| Sottosezione | Contenuto | Pagine stimate |
|---|---|---|
| 4.1 Carico applicativo | tabella dei volumi, tabella delle operazioni | 1,4 |
| 4.2 Ristrutturazione dello schema E-R | ridondanze con la valutazione dei costi, eliminazione delle gerarchie, partizionamenti e accorpamenti, identificatori principali | 2,3 |
| Figura | schema E-R ristrutturato, pagina intera ruotata come lo schema integrato | 1 |
| 4.3 Traduzione nel modello relazionale | tabelle con chiavi, chiavi esterne e domini | 2,3 |
| **Totale** | | **circa 7** |

Il carico applicativo va prima della ristrutturazione, come nel libro: le scelte su ridondanze e gerarchie si motivano
con le operazioni, che così hanno già il loro numero. TurtleBox segue invece l'ordine delle slide (decisione D5).

**File nuovi** in `Progetto_LaTeX/viste/`:
- `carico.tex`;
- `ristrutturazione.tex`;
- `ristrutturato_er.tex`;
- `relazionale.tex`.

In `main.tex` si aggiunge `\section{Progettazione logica}` dopo i vincoli.

## 4. Passi di lavoro

### Passo 1 – Carico applicativo (gio 10 – ven 11/12)

**Metodo dei volumi (deciso il 09/12):** prima una «mappa» con gli intervalli, poi la scelta dei valori.
- Si parte dal **numero di macchine** e da **un anno** di dati storici.
- Ogni concetto si calcola con un rapporto medio (ipotesi con minimo, tipico e massimo).
  - Componenti, attività del piano e sensori di macchina si calcolano per tipo di macchina (traslo-elevatore, trasportatore, LGV).
  - Indicatori, turni, versioni del gemello e scenari ipotetici non dipendono dalle macchine: hanno un'ipotesi diretta.
- Per ogni entità e relazione ci sono anche i **limiti assoluti**, oltre i quali il valore non regge le cardinalità dello schema. Si calcolano in due modi:
  - con le sole macchine e i giorni di storico;
  - con i valori in uso degli altri concetti.
- I limiti tengono conto di cardinalità, coppie distinte delle relazioni molti a molti e gerarchie (Baia è (t,s)). Contano anche gli identificatori di Valore reale e Valore previsto e i vincoli 15, 16, 19 e 21.
- Dal 10/12 contano anche:
  - il bilancio delle celle: i pallet nelle celle all'inizio dello storico (collocati − entrati + usciti) sono fra 0 e il numero di celle;
  - il codice nuovo per ogni pallet, scelto dal gruppo: Pallet = Collocazione + Missione di uscita, e al più ingressi + celle;
  - gli identificatori con un istante, con istanti al millisecondo: Misura ≤ 86.400.000 × sensori × giorni, Guasto ≤ 86.400.000 × macchine × giorni. Una misura al secondo per sensore è la media stimata dal gruppo, non un massimo;
  - il vincolo 14: Utilizzo ≤ Sostituzione × Ricambio.
- Strumento: foglio `.xlsx` compatibile con Google Sheets, generato da `Carico_applicativo/genera_mappa.py`. Entità e cardinalità si leggono da `dizionario.tex`.
- Mappa di tutto lo schema: `Carico_applicativo/mappa_volumi.xlsx`, con 114 concetti, 65 ipotesi e 343 controlli (10/12). Le ipotesi sono proposte da rivedere con il gruppo.
- Valori del gruppo (10/12):
  - `mappa_volumi_10_12_nuovi_controlli.xlsx` è la mappa rigenerata con i controlli nuovi. `aggiorna_mappa.py` ci ha ricopiato i valori scelti, le formule, le celle nere e il foglio POCCI. Va importata in Sheets con File > Importa > Sostituisci foglio di lavoro.
  - `schema_volumi/schema_volumi.pdf` è lo schema integrato con i volumi al posto dei nomi, generato da `genera_schema_volumi.py`. È un documento di lavoro, non va nel PDF del progetto.

**Volumi:**
- fissare l'orizzonte dei dati storici (decisione D1);
- completare la tabella con tutte le entità, sottoentità comprese, e con le relazioni;
- per le relazioni con un lato (1,1) il volume è quello dell'entità: in tabella si possono elencare solo le altre (molti a molti e uno a uno facoltative), per risparmiare spazio;
- volumi da stimare, coerenti con quelli già scritti: tecnici, interventi, richieste, programmazioni, riordini, componenti per macchina, attività del piano, tratti per missione, lotti, turni, scenari, condizioni.

**Operazioni:**
- lista ampia di candidate (09/12) in `Carico_applicativo/operazioni_candidate.xlsx`, generata da `genera_operazioni.py`:
  - 50 operazioni, con una proposta di 19;
  - ogni operazione è collegata alle scelte dei passi 2 e 3 che aiuta a decidere;
  - le frequenze si leggono dalla mappa dei volumi.
- scelta del gruppo (10/12) in `Carico_applicativo/operazioni_candidate_10_12.xlsx`, con le frequenze ricalcolate dai volumi scelti:
  - 23 operazioni (8 magazzino, 7 tecnico, 8 analista), che coprono tutte le 27 scelte; il foglio Riepilogo segnala che sono più di 20;
  - da fare prima della tabella: una frase nei requisiti per A07, A15, B06 e C11, che ora non ne hanno;
  - per riportare frequenze nuove nel file del gruppo: `copia_frequenze.py <file del gruppo> <lista rigenerata> <uscita>`.

  Il gruppo ne sceglie 10–20 per la tabella;
- aggiornarle allo schema finale, con tipo (I interattiva, B batch) e frequenza;
- operazioni che mancano:
  - magazzino: registrare un ordine ricevuto, registrare un lotto;
  - tecnico: ricevere una richiesta e programmarla, registrare un riordino e il suo arrivo, consultare la disponibilità di un ricambio;
  - analista: acquisizione delle misure e degli eventi come due operazioni batch distinte (circa 900.000 e 30.000 al giorno), calcolo dei valori reali a fine turno.
- Ogni operazione deve corrispondere a una frase dei requisiti (sezione 1). Se manca, si aggiunge la frase, come deciso l'08/12 per gli attributi.
- Nel PDF le operazioni sono numerate 1, 2, … e raggruppate per vista, senza le lettere A, B, C.

Serve il parere dei colleghi del magazzino e del tecnico sui numeri e sulle operazioni della loro vista.

### Passo 2 – Analisi delle ridondanze e valutazione dei costi (sab 12 – lun 14/12)

Candidati:

| Dato | Si ricava da | Vista |
|---|---|---|
| stato della macchina | ultimo cambio di stato | magazzino, analista |
| stato precedente del cambio di stato | cambio di stato precedente | analista |
| istante di fine del tratto | fine tratto (Conclusione) | magazzino, analista |
| Segnalazione | Origine → Allarme → Generazione | tecnico |
| quantità disponibile del ricambio | prelievi (Utilizzo) e riordini consegnati | tecnico |
| stato del guasto | correttivi completati (Risoluzione) | tecnico |
| data di scadenza del lotto | data di produzione + durata di conservazione | magazzino |
| stato della cella (occupata) | Collocazione | magazzino |
| stato dell'ordine (evaso) | missioni di uscita completate | magazzino |
| Consegna | Completamento + Caricamento | magazzino |
| stato della missione | istanti di inizio e di fine | magazzino |
| valore reale, errore medio | misure, eventi, simulazioni | analista |

**Valutazione completa per due dati** (decisione D2):
- tabelle degli accessi con e senza il dato, e totale giornaliero;
- per gli altri dati basta una riga di motivazione.

Proposta: quantità disponibile del ricambio e stato della macchina. Sono due casi diversi:
- la quantità disponibile ha poche scritture, ma senza il dato ogni lettura dovrebbe sommare tutto lo storico;
- lo stato della macchina ha moltissime scritture (ogni cambio di stato) e letture frequenti.

**Convenzioni:**
- come nel libro, un accesso in scrittura conta il doppio di uno in lettura;
- niente schemi di navigazione disegnati (TurtleBox li ha): le tabelle degli accessi bastano e risparmiano spazio.

**Valutazione fatta l'11/12**, per tutte le 27 scelte: `Carico_applicativo/genera_valutazione.py <mappa> <operazioni>` scrive `Carico_applicativo/valutazione/valutazione_scelte.pdf`. È un documento di lavoro, non va nel PDF.
- Tavole degli accessi che cambiano e costi al giorno sulle 23 operazioni scelte.
- Volumi del gruppo, corretti solo dentro la valutazione dove la mappa dà ERRORE: ingressi = uscite = 350.000, Pallet calcolato. I valori fuori dal plausibile (Guasto 6, Attuazione 10) restano quelli del gruppo: gli intervalli plausibili non contano (collega, 11/12).
- Proposte: si tengono tutte le ridondanze tranne Consegna (R10). Lo stato del guasto non è una ridondanza, perché un guasto si chiude anche con un riavvio. Lo stato dell'ordine (R09) si tiene grazie all'operazione A19, aggiunta l'11/12.
- Per D2 propone R01 e R09, che si tengono tutti e due per motivi diversi, con le tavole complete in appendice. Con questi volumi la quantità disponibile (R05) dà numeri piccolissimi.

### Passo 3 – Gerarchie, accorpamenti e identificatori (lun 14 – mar 15/12)

Proposta di partenza per le gerarchie, da motivare con le operazioni del passo 1:

| Gerarchia | Proposta | Motivo |
|---|---|---|
| UDC (pallet, contenitore) | accorpamento nel padre, con Tipo | le operazioni leggono la UDC senza distinguere; il pallet ha solo le dimensioni |
| Ubicazione (cella, baia) | accorpamento del padre nelle figlie | Ubicazione non ha relazioni proprie; celle e baie hanno attributi e relazioni diversi |
| Baia (ingresso, uscita, picking) | accorpamento nel padre, con tre attributi sì/no | la gerarchia è sovrapposta: un solo Tipo non basta |
| Missione e trasferimenti | accorpamento nel padre, con Tipo | le otto relazioni di origine e destinazione diventano quattro chiavi esterne facoltative (cella e baia di origine, cella e baia di destinazione); il tratto si riferisce a qualunque missione |
| Macchina (traslo-elevatore, trasportatore, LGV) | accorpamento nel padre, con Tipo | sei attributi facoltativi; Servizio passa al corridoio |
| Intervento (preventivo, correttivo) | accorpamento nel padre, con Tipo | il correttivo ha solo due attributi in più |
| Richiesta di assistenza (tre sottotipi) | accorpamento nel padre, con Tipo | i sottotipi non hanno attributi |
| Sensore (di macchina, ambientale) | accorpamento nel padre, con Tipo | ogni misura si riferisce a un sensore qualunque |
| Evento (tre sottotipi) | da decidere: una tabella sola o tre | circa 30.000 al giorno; la consultazione per macchina e intervallo legge tutti i tipi |
| Scenario (di riferimento, ipotetico) | accorpamento nel padre, con Tipo | Riproduzione e Base diventano chiavi esterne facoltative |

Ogni accorpamento porta vincoli nuovi, per esempio «solo i pallet hanno le dimensioni». Vanno aggiunti ai vincoli non
esprimibili o scritti nella traduzione.

**Accorpamenti e partizionamenti:**
- relazioni uno a uno da accorpare in una delle due tabelle: Servizio, Notifica, Riproduzione, Conclusione, Origine, Collocazione;
- Dimensioni del pallet: diventano tre attributi semplici;
- partizionamento verticale di Macchina, facoltativo, da valutare dopo il passo 2: i dati di progetto da una parte; stato, ore e cicli, aggiornati di continuo, dall'altra.

**Identificatori principali:**
- Cella e Sensore di macchina hanno due identificatori: si sceglie il codice;
- alcune chiavi lunghe vengono ripetute in altre tabelle:
  - Evento: macchina, istante, numero;
  - Simulazione: scenario, versione, numero. Il valore previsto avrebbe così una chiave di cinque attributi;
  - Valore reale: macchina, indicatore, data, fascia.
- Valutare un codice per Simulazione ed eventualmente per Evento.

Serve il parere dei colleghi sulle gerarchie della loro vista.

Valutazione dell'11/12 (stesso PDF del passo 2):
- le proposte di partenza sono confermate;
- per Evento, che era da decidere, tre tabelle: costano come una sola e non hanno valori nulli;
- niente partizionamento di Macchina;
- chiavi esterne delle relazioni uno a uno dal lato senza valori nulli;
- un codice per la Simulazione; identificatori naturali per Evento e Valore reale.

### Passo 4 – Traduzione nel modello relazionale (mer 16 – gio 17/12)

- **Tabelle:** circa 31 dalle entità e 13 dalle relazioni molti a molti, quindi circa 44 in tutto.
- **Formato** (libro 8.4.7 e TurtleBox):
  - `TABELLA(chiave sottolineata, …, Attributo*)`, con l'asterisco per gli attributi che ammettono valori nulli;
  - sotto ogni tabella, le chiavi esterne (`Attributo → TABELLA`).
- **Vincoli di dominio** (decisione D4):
  - una tabella compatta solo per i domini non ovvi, cioè gli elenchi di valori e gli intervalli già nei vincoli 1, 9, 19 e 25, più i nuovi attributi Tipo;
  - una frase per i tipi standard: codici = stringhe, istanti = data e ora, quantità = interi non negativi.
- **Controllo con uno script**, come per il dizionario:
  - ogni entità e relazione dello schema ristrutturato ha la sua tabella o la sua chiave esterna;
  - ogni chiave esterna punta a una chiave.
- Può procedere in parallelo al passo 5: entrambi dipendono solo dalle decisioni dei passi 2 e 3.

### Passo 5 – Figura dello schema ristrutturato (mer 16 – ven 18/12)

**Come si costruisce:**
- si parte da una copia di `integrazione_er.tex`;
- si tolgono le sottoentità e Ubicazione;
- si aggiungono gli attributi Tipo e gli attributi ereditati;
- si riducono le relazioni delle missioni e si accorpano quelle uno a uno.

**Controlli:**
- stesse convenzioni di disegno degli altri schemi;
- controllo con `estrai.py` adattato e ingrandimenti a 300 dpi.

È il passo più lungo. Con circa 31 entità invece di 58, il disegno dovrebbe essere più leggibile dello schema integrato.

### Passo 6 – Revisione (sab 19 – dom 20/12)

- PDF di bozza ai colleghi: ognuno controlla volumi, operazioni, gerarchie e tabelle della propria vista.
- Rilettura completa con revisori indipendenti, come per la fase 3.

### Passo 7 – Impaginazione e consegna (lun 21 – mar 22/12)

- Misurare le pagine (limite 25) e sistemare i salti pagina.
- Fissare la data del documento al posto di `\today`: si era deciso di farlo all'ultima consegna, ed è questa.
- Copiare il PDF in `Versioni Consegnate/Fase4_CopperGolem_SystemLogistics.pdf`.
- Fare commit e push.
- Aggiornare `note_sviluppo_progetto.md`.

## 5. Calendario

| Giorni | Lavoro |
|---|---|
| gio 10 – ven 11/12 | passo 1; tabelle ai colleghi entro venerdì sera |
| sab 12 – lun 14/12 | passo 2 |
| lun 14 – mar 15/12 | passo 3; domande sulle gerarchie ai colleghi |
| mer 16 – ven 18/12 | passi 4 e 5 |
| sab 19 – dom 20/12 | passo 6 |
| lun 21/12 | passo 7 |
| mar 22/12 | consegna (giorno di riserva) |

## 6. Decisioni da prendere

| # | Domanda | Proposta |
|---|---|---|
| D1 | Orizzonte dei volumi per i dati storici (missioni, tratti, eventi, misure, interventi) | **deciso il 09/12:** un anno |
| D2 | Quali due dati derivati valutare con i costi | dall'11/12: stato della macchina e stato dell'ordine, che si tengono tutti e due; prima era quantità disponibile del ricambio e stato della macchina |
| D3 | Figura dello schema ristrutturato | sì, a pagina intera |
| D4 | Come scrivere i domini | tabella solo per i domini non ovvi, più una frase per i tipi standard |
| D5 | Ordine delle sottosezioni | carico, ristrutturazione, traduzione (come nel libro) |
| D6 | Le 25 pagine comprendono frontespizio, indice e bibliografia? | chiederlo ai docenti; nel dubbio contare tutto |
| D7 | Data del documento | fissarla, perché è l'ultima consegna in PDF |

## 7. Rischi

- **Pagine.** La stima è già al limite. Rimedi, in quest'ordine:
  1. tabelle in `\footnotesize`, anche su due colonne;
  2. volumi solo per le relazioni che non hanno un lato (1,1);
  3. niente schemi di navigazione;
  4. solo alla fine, tagli alla fase 3: il dizionario, la pagina mezza vuota della 3.4 (che si era scelto di lasciare).
- **Tempi dei colleghi.** I passi 1 e 3 richiedono le loro risposte, sotto Natale: meglio un solo messaggio con tutte le domande di ogni passo.
- **Scelte già chiuse.** La ristrutturazione cambia la forma dello schema, non i requisiti. Non riapre le decisioni delle fasi 1–3: macchine su misura, un lotto per UDC, richiesta per guasto, niente baia di carico…
