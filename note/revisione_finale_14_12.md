# Revisione completa di main.pdf (14/12/2026)

**Come è nata.**
- Revisione completa di `Progetto_LaTeX/build/main.pdf`, fatta da quattro revisori indipendenti:
  - sezioni 1-2;
  - sezione 3;
  - sezione 4 con la coerenza fra le fasi;
  - impaginazione e figure.
- Ogni segnalazione importante è stata ricontrollata sui sorgenti.
- Nelle sezioni 1-3, rispetto al PDF consegnato per la fase 3, erano cambiati solo la data e lo stato «bloccata» tolto.

**Stato.** Lo stesso giorno l'utente ha deciso cosa correggere subito (parte 1). Il PDF ricompilato ha 25 pagine, con circa 4 righe libere sotto la bibliografia.
- Parte 2: punti da decidere col gruppo, con le proposte.
- Parte 3: scelte già prese che vale la pena riconsiderare, con il perché.
- Parte 4: le altre segnalazioni ancora aperte.

**Convenzioni.**
- Pagine stampate: pagina del file PDF = pagina stampata + 1.
- Dopo le correzioni la sezione 2 parte una pagina più avanti, quindi i riferimenti alle pp. 4-6 della parte 4 possono essere spostati di una.
- File in `Progetto_LaTeX/viste/`, salvo dove indicato.

**Spazio.** Restano circa 4 righe libere. Ogni frase in più va compensata.

---

## 1. Corretto il 14/12 (decisione dell'utente)

| Punto | Cosa è cambiato |
|---|---|
| A1 Requisiti delle Op. 4, 9, 14, 25 | Una frase per ciascuna, come chiedeva già il file delle operazioni. **Magazzino**: consulta «i lotti prossimi alla scadenza e l'occupazione del magazzino per corridoio». **Tecnico**: «parte dalle richieste ancora da evadere per organizzare le visite». **Analista**: «Ogni settimana l'analista confronta l'errore medio della versione in uso con quello della precedente, per verificare che la ricalibrazione abbia migliorato le previsioni.» |
| A2 Sensore | «Dispositivo che misura una grandezza» anche nel dizionario. Tolto dal passo 1 dell'analista l'inciso «il sensore resta lo stesso quando il dispositivo viene sostituito», che non aveva base nei requisiti e contraddiceva la nuova definizione. |
| A5 Tipo della condizione | Nuova riga dei domini: CONDIZIONE.Tipo con *fermo*, *parametro modificato*, *profilo degli ordini*, *turno aggiuntivo* (i quattro esempi dei requisiti). La regola «macchina solo per fermo e parametro modificato» lega due colonne della stessa riga: è un vincolo di ennupla, non di dominio, e resta il vincolo 24. |
| A11 Op. 16 | Ora «2,6 al mese» (31 interventi / 12). Corretto in `Carico_applicativo/operazioni_candidate_14_12.xlsx`, copia del file del 13/12 salvata con Excel, così le formule restano calcolate. `genera_carico.py` ora legge questo file. |
| B3 Figura 5 | La «(0,N)» di Sostituzione lato Componente è sul tratto vicino al rombo, come quella di Scadenza. |
| B7 Formule | Pacchetto `mathastext`: cifre e lettere delle formule sono in Helvetica come il testo. Le formule ci sono solo nelle due valutazioni (pp. 18-20), ma l'impostazione vale per tutto il documento. |
| Indice | Le valutazioni hanno un titolo numerato nell'indice: **4.2.1.1 Valutazione dei costi: stato della cella**, **4.2.1.2 Valutazione dei costi: errore medio della versione del gemello**. L'introduzione della 4.2.1 rimanda a queste due sezioni. La 4.3 si divide in **4.3.1 Tabelle e chiavi esterne**, **4.3.2 Vincoli di chiave**, **4.3.3 Vincoli di dominio**. |

**Per restare in 25 pagine** (i titoli nuovi costavano circa 15 righe), solo impaginazione:
- tabella dei domini su due coppie di colonne affiancate;
- nessuno spazio extra fra le tabelle relazionali;
- meno spazio attorno ai titoli 4.2.x e 4.3.x (sono le sole sottosottosezioni del documento);
- la sezione 2 parte su una pagina nuova. Con le frasi aggiunte, il suo titolo sarebbe rimasto da solo in fondo a p. 4.

**Lasciato com'è per scelta dell'utente:** B1, la mezza pagina bianca a p. 8.

---

## 2. Da decidere col gruppo (con proposte)

### G1 (A3). Tratti per missione

**Il problema.**
- I volumi danno 1.000.000 tratti su 800.000 missioni, cioè 1,25 tratti per missione.
- I requisiti del magazzino dicono invece «Una missione impiega di solito più macchine in sequenza». Con 1,25, almeno tre missioni su quattro usano una sola macchina.
- L'impianto descritto non lo permette: le baie sono fuori dai corridoi, e ogni corridoio ha il suo traslo-elevatore. Un ingresso o un'uscita passa almeno da un trasportatore e da un traslo-elevatore.

**Le stime possibili.**

| Stima | Ipotesi | Tratti all'anno | Per missione |
|---|---|---|---|
| Attuale | | 1.000.000 | 1,25 |
| Minima | ingresso e uscita 2 tratti (trasportatore + traslo); fra celle 1,5; fra baie 1 | 1.520.000 | 1,9 |
| **Per tipo di missione (proposta)** | ingresso 3 (trasportatore di baia, trasportatore di distribuzione, traslo); uscita 3 (al contrario); fra celle 2 (metà nello stesso corridoio con 1 tratto, metà in un altro con 3); fra baie 1 (un LGV) | 2.240.000 | 2,8 |
| Tre per ogni missione | traslo, trasportatore e LGV | 2.400.000 | 3 |

- «Tre per ogni missione» non regge: un LGV non serve a tutte le missioni, perché 4 LGV non possono fare 800.000 viaggi. Inoltre i trasferimenti tra celle dello stesso corridoio usano solo il traslo.
- La stima per tipo dà invece una media pesata su ipotesi che si possono spiegare. La mappa dei volumi, come valore tipico, indicava 2.000.000.

**Cosa cambia con la proposta (2.240.000).**
- **Volumi:** Tratto, Svolgimento ed Esecuzione 2.240.000; Fine tratto e Conclusione 2.240.000; Evento e Generazione 4.250.000 (2.000.000 cambi di stato + 10.000 allarmi + 2.240.000 fine tratto).
- **Frequenza dell'Op. 20:** da 8.247 a 11.644 al giorno.
- **Tavola dell'Op. 1** (stato della cella): «3 × 1,25 S» diventa «3 × 2,8 S». Ogni esecuzione costa 9,3 accessi in più sia con il dato sia senza. I totali al giorno salgono di circa 8.900 accessi in tutti e due i casi; il rapporto resta 1,9 e la scelta non cambia.
- **Testo:** nessuna frase da cambiare. La 4.2.2 parla già di «milioni di eventi».
- **Lavoro:** nuova mappa dei volumi datata, `genera_carico.py`, i numeri della tavola dell'Op. 1, ricompilazione. Circa un'ora.

**L'alternativa senza conti:** scrivere nei requisiti «può impiegare più macchine» invece di «di solito». Resta però poco realistico per l'impianto descritto.

**Proposta:** la stima per tipo di missione.

### G2 (A4). Programmazioni ed evasioni

**Perché è un problema.**
- Non è un errore di cardinalità: Pianificazione è (0,N) dalla parte della richiesta, Evasione è (0,N)-(0,N). Per questo la mappa dei volumi lo dà OK.
- È un'incoerenza con quello che raccontano requisiti e vincoli:
  - i requisiti del tecnico dicono che ogni richiesta viene programmata (data della decisione e data prevista) e poi evasa dagli interventi;
  - il vincolo 17 dice che gli interventi che evadono una richiesta automatica sono preventivi. Ci sono 25 richieste automatiche e 25 preventivi, quindi almeno 25 evasioni e 25 programmazioni.
- Con Programmazione 10 ed Evasione 8:
  - 24 richieste su 34 non vengono mai programmate;
  - 23 interventi su 31 non evadono nessuna richiesta.
- Chi confronta le righe della tabella 6 lo nota subito.
- Non tocca nessuna scelta di progetto. Cambia solo la frequenza dell'Op. 15, che il file delle operazioni ricava dalle programmazioni.

**Proposta:**
- Programmazione 36: una per ognuna delle 34 richieste, più 2 rinvii;
- Evasione 34: ogni richiesta programmata viene evasa una volta. Un intervento può evadere più richieste, quindi con 31 interventi va bene;
- Op. 15: 36 all'anno (3 al mese).

Sono tre numeri in due file Excel, senza cambiare il testo. Priorità media.

### G3 (A6). Regole delle ridondanze tenute

**Il punto.**
- Nella 3.6, per quasi ogni dato derivato tenuto c'è la regola che lo lega alla sua fonte: ore e data di montaggio (vincolo 13), valore reale (20), errore medio (23), stato della macchina (26), istante di fine del tratto (27).
- Servono a dire come il dato resta coerente, e nella fase 5 diventano trigger.
- Le due ridondanze tenute senza regola sono la quantità disponibile del ricambio e lo stato dell'ordine.

**Quali problemi crea.**
- Nessun errore nello schema.
- Il documento però non è uniforme: cinque ridondanze hanno la regola, due no.
- Nella fase 5 le regole serviranno comunque.
- Per lo stato dell'ordine, i quattro valori (*ricevuto*, *rilasciato*, *in preparazione*, *evaso*) non sono mai collegati alle missioni.
- La regola della quantità disponibile era stata tolta l'08/12 perché è una regola di aggiornamento, non una formula: senza la quantità iniziale non si ricava dallo schema.

**Proposte.**
- **(a) Non aggiungere nulla (consigliata, per lo spazio).** I due punti della 4.2.1 dicono già da dove si ricavano i dati: «(prelievi e riordini arrivati)» e «(lo stato delle sue missioni di uscita)». Le regole complete si scrivono nella fase 5 con i trigger.
- **(b) Un vincolo in più nella 3.6, circa 3 righe**, che userebbe quasi tutto lo spazio rimasto. Per esempio: «La quantità disponibile di un ricambio cala della quantità prelevata a ogni intervento (Utilizzo) e cresce della quantità richiesta quando un riordino è consegnato; un ordine è *ricevuto* finché non ha missioni di uscita, *rilasciato* finché sono tutte in coda, *in preparazione* finché non sono tutte completate, poi *evaso*.»

### G4 (A7). Integrità referenziale

**Il punto.**
- Le regole del corso chiedono la traduzione «con i vincoli di dominio, chiave, integrità referenziale».
- Ora l'indice mostra 4.3.2 Vincoli di chiave e 4.3.3 Vincoli di dominio, mentre il terzo tipo si chiama «Tabelle e chiavi esterne».
- Il contenuto c'è tutto (68 chiavi esterne). Il rischio è solo di forma: chi controlla con la lista del corso non trova il termine.

**Proposta, a costo zero:** rinominare la 4.3.1 in **«Tabelle e vincoli di integrità referenziale»**, così l'indice mostra i tre tipi di vincolo della consegna.

In alternativa: nella frase iniziale della 4.3, «le chiavi esterne (FK), cioè i vincoli di integrità referenziale». Si tratta di una modifica di un'espressione in `genera_relazionale.py`.

### G5 (A8). Ipotesi dell'analista che non sono nei requisiti

**Conclusione: va bene così, senza aggiungere frasi ai requisiti (parere dell'utente, condiviso).**
- «Ogni turno si simula sulle ultime due versioni» è un'ipotesi di carico. È già scritta dove serve: nel nome dell'Op. 22 nella tabella 7 e nella valutazione 4.2.1.2.
- Base e gli attributi della condizione sono scelte di progetto, spiegate nel passo dell'evoluzione dell'analista.
- **Ritocco facoltativo, senza righe in più:** in `C_requisiti.tex:65-66`, «Lo scenario di riferimento riproduce le condizioni effettive di ogni turno» si legge come un solo scenario. «Per ogni turno, uno scenario di riferimento ne riproduce le condizioni effettive» lo toglie di mezzo.

---

## 3. Scelte già prese che vale la pena riconsiderare

Erano state scartate in revisioni precedenti, ma i revisori le hanno segnalate di nuovo in modo indipendente. Per ognuna: perché merita dieci minuti, che cosa c'è da scegliere, quanto costa.

### E1. Citazione dei livelli di integrazione (Kritzinger et al. 2018)

**Perché parlarne.**
- I tre livelli (modello, ombra, gemello digitale) sono una classificazione nota della letteratura, non un'invenzione del gruppo.
- Il corso chiede i riferimenti alle fonti con la bibliografia.
- Chi la riconosce può chiedersi da dove venga.

**Perché era stata tolta (scelta dell'utente):** nessuno del gruppo ha letto davvero l'articolo, e la citazione faceva sembrare il testo scritto da un'AI. La voce resta in `ref.bib`, ma non è citata.

**Cosa scegliere.**
- **(a) Lasciarla tolta (consigliata).** Il testo definisce i livelli da solo, in base a come viaggiano i dati, quindi non serve una fonte.
- **(b) Rimetterla solo se qualcuno legge davvero la parte dell'articolo sui tre livelli.**

**Costo:** zero.

### E2. «Ipotesi» come sinonimo di Scenario nel glossario dell'analista

**Perché parlarne.**
- La colonna «Sinonimi» deve contenere parole del testo con lo stesso significato.
- Nel testo «ipotesi» indica solo gli scenari diversi da quello di riferimento, cioè quelli ipotetici, non tutti gli scenari.
- È una piccola imprecisione di terminologia nella fase 2, che è valutata. La vista è dell'utente.

**Cosa scegliere:**
- **(a) Sostituirlo con «--» (consigliata);**
- **(b) lasciarlo.**

Non esiste una voce «scenario ipotetico» a cui spostarlo, perché nasce nella fase 3.

**Costo:** una cella, nessuna riga.

### E3. Nomi che si confondono: «Richiesta» e «Numero d'ordine»

**Perché parlarne.**
- Nello schema ci sono:
  - la relazione **Richiesta** (articoli richiesti da un ordine);
  - l'entità **Richiesta di assistenza**, con i suoi sottotipi.
- Nella traduzione sei tabelle (GUASTO, PROGRAMMAZIONE, RIFERIMENTO, SCADENZA, USURA, EVASIONE) hanno una colonna **Richiesta** che punta a RICHIESTAASSISTENZA, mentre esiste anche la tabella **RICHIESTA**.
- Chi legge la traduzione può pensare che GUASTO.Richiesta punti a RICHIESTA.
- Il nome passerà così com'è nell'SQL della fase 5: cambiarlo dopo costa di più.
- Allo stesso modo, l'attributo **Numero d'ordine** del tratto (la posizione nella sequenza) si confonde con l'entità **Ordine**.

**Cosa scegliere.**
- **(a) Lasciare tutto:** le chiavi esterne chiariscono a cosa punta ogni colonna.
- **(b) Rinominare solo le colonne della traduzione in «RichiestaAssistenza».** Costa solo `genera_relazionale.py`, ma qualche riga della 4.3.1 potrebbe andare a capo, e le righe libere sono 4.
- **(c) Rinominare la relazione Richiesta (per esempio «Riga d'ordine»).** Si sistema all'origine, ma vanno cambiati figure 1, 4, 7, 8, dizionario, requisiti e traduzione. Il nome nuovo va prima confrontato con quelli esistenti: Composizione e Contenuto sono già usati.
- **Per «Numero d'ordine»:** chiamarlo «Posizione nella sequenza», nei requisiti, nel dizionario, nelle figure 4, 7, 8 e nella colonna NumeroOrdine.

**Proposta:**
- (a) per «Richiesta», o al massimo (b) se lo spazio lo permette;
- «Numero d'ordine» da valutare con il collega del magazzino, perché è il suo testo.

### E4. Il nome «Richiesta automatica»

**Perché parlarne.**
- I requisiti del tecnico dicono che SYSTORE invia «in automatico» sia le richieste di manutenzione sia quelle per guasto.
- Il sottotipo chiamato «automatica» comprende però solo le prime, e il testo stesso le chiama «quelle per la manutenzione».
- Il nome non distingue i due sottotipi, perché anche le richieste per guasto sono automatiche.

**Perché era stato tenuto:** era stato deciso l'08/12.

**Cosa scegliere.**
- **(a) Tenerlo.**
- **(b) «Richiesta di manutenzione» ovunque.** Va cambiato in:
  - dizionario, figure 5, 7 e 8;
  - passo 9 del tecnico e vincoli 16-17;
  - valore del dominio RICHIESTAASSISTENZA.Tipo;
  - nome dell'Op. 12.

**Costo di (b):** un'ora circa, soprattutto per le figure.

**Proposta:** decidere con il collega del tecnico; se non c'è tempo, (a).

### E5. Correzioni di italiano nei testi dei colleghi (fasi 1-2)

**Perché parlarne.**
- Le prime pagine sono le prime che la docente legge, e le fasi 1-2 sono valutate.
- Le correzioni sono brevi e quasi sempre della stessa lunghezza, quindi non spostano le pagine.

**Perché erano state lasciate:** rispetto per il testo di ciascuno.

**Le segnalazioni, vista per vista.**
- **Requisiti del magazzino** (`A_requisiti.tex`):
  - «per assicurarsi la correttezza del prodotto» (riga 40): «assicurarsi qualcosa» vuol dire procurarselo. Proposta: «per verificare che la UDC sia conforme»;
  - «individuabile tramite il codice dell'articolo stesso e da un secondo identificatore» (righe 14-15): le due preposizioni non sono parallele. Proposta: «individuato dal codice dell'articolo e da un numero»;
  - «Per svolgere il lavoro ad essi riferito,» (riga 12): «essi» non ha un antecedente. Proposta: toglierlo;
  - «aree di picking» (riga 20) contro «baia di picking» nel resto del documento.
- **Requisiti del tecnico** (`B_requisiti.tex`):
  - «nel caso in cui il lavoro non sia terminato e debba tornare» (righe 9-10): grammaticalmente torna il lavoro;
  - «richieste per gli interventi preventivi in scadenza» (righe 11-13): a scadere sono le attività del piano;
  - la frase di circa 70 parole alla riga 49, con «componenti guasti» che si confonde con il concetto Guasto;
  - «stabile» invece di «stabilimento» (riga 26);
  - il paragrafo «Guasti.» parla per metà di interventi e ricambi.
- **Introduzione e requisiti dell'analista** (testo dell'utente):
  - «lavora come gestore di progetto relativo ad un singolo committente» (`C_requisiti.tex:4`);
  - titolo «Gemello digitale.» al singolare.

**Proposta:** mandare a ciascun collega le righe della sua vista e lasciargli la decisione.

---

## 4. Altre segnalazioni ancora aperte

Sono miglioramenti, da fare solo se c'è tempo e spazio. Il codice è quello della prima stesura dell'elenco.

**Contenuto.**
- **A9:** l'esempio «l'aggiunta di un turno notturno» (`C_requisiti.tex:69`) stona con la fascia *notte* che esiste già (vincolo 19). Proposta: «un turno in più nel fine settimana».
- **A10:** «gemello vero e proprio» nei requisiti, *gemello digitale* come valore nel vincolo 19 e nei domini. Il testo usa quella forma per scelta, per non confonderlo con il concetto; si può aggiungere che il valore si chiama così.
- **A12:** Op. 6 e Op. 13 sono interattive, ma partono da dati acquisiti come le Op. 19 e 20, che sono batch.
- **A13:** l'introduzione dei volumi (`carico.tex:7`) non dice che UDC, pallet, lotti e ordini sono dati storici; 354.500 pallet «presenti» non stanno in 5.000 celle. Si sistema in `genera_carico.py`.
- **A14, ristrutturazione:**
  - quali relazioni di origine e destinazione si uniscono nella Missione;
  - il valore previsto manca fra gli identificatori composti della 4.2.4;
  - «Il numero $n$ non è nello schema» → «nello schema integrato»;
  - «le Dimensioni del pallet» → «della UDC»;
  - nella 4.2.3, la frase sulla Collocazione ha due «:» di seguito;
  - «scenario *derivato*» e «scenario *base*» sono termini nuovi;
  - «occupazione del magazzino» si chiama in due modi fra testo e tabella 7.
- **A15, vincoli della 3.6:**
  - vincolo 5: manca la missione in esecuzione;
  - vincolo 16: Usura può collegare un componente senza vita utile;
  - vincolo 20: «sensori di energia» non è un concetto dello schema;
  - vincolo 21: non dice che le versioni di una replica sono consecutive;
  - vincolo 28: la prima parte la dice già lo schema.
- **A16, sezione 3:**
  - l'introduzione dice che una relazione reificata lascia il nome a un collegamento, ma Simulazione lo dà all'entità;
  - il punto 5 dell'integrazione anticipa la decisione sulle ridondanze;
  - il punto e virgola degli identificatori secondari nel dizionario non è spiegato;
  - la gravità del guasto da 1 a 10 non ha base nei requisiti.
- **A17, sezioni 1-2:**
  - lo stato del lotto manca fra i dati del lotto nei requisiti;
  - scenari, richieste e baie non sono evidenziati come gerarchie (non serve per i minimi);
  - nello scheletro del tecnico, «Utilizzo» lega il tecnico ai componenti e «Manutenzione» copre anche i correttivi.

**Impaginazione e figure.**
- **B2:** figure 7 e 8 con testo a circa 3 punti (le figure 4-6 sono fra 4,9 e 6,2).
- **B4:** cardinalità di Riproduzione attaccata al rombo nelle figure 7 e 8.
- **B5:** tabelle 1-5 mai citate nel testo.
- **B6, didascalie:**
  - le tabelle 4-5 l'hanno sopra, le altre sotto;
  - le tavole dei costi e la tabella dei domini non hanno numero;
  - «Tabella 6: Tabella dei volumi»;
  - la figura 8 ripete «comune alle tre viste».
- **B8, tabelle 4-5:**
  - doppia riga a fine pagina;
  - manca «(continua)»;
  - colonne poco bilanciate.
- **B9, altro:**
  - pagine ruotate con la didascalia diritta;
  - scale diverse nelle figure 4-6;
  - collegamenti grigi;
  - spazio dopo il punto;
  - tre stili di elenco;
  - corsivo dei nomi dello schema e dei valori di stato non uniforme;
  - testo attaccato alle tavole dei costi;
  - metadati del PDF vuoti.
- **Nuovo:** la tabella dei domini ora è su due coppie di colonne, per lo spazio. I valori lunghi vanno a capo su due o tre righe; se si libera spazio, si può tornare a una sola coppia.

**Lingua: sezioni 3 e 4.**
- «un'istanza di Programmazione» (`B_progettazione.tex:28`): meglio «un'occorrenza», per non confonderla con l'instance-of;
- `B_progettazione.tex`: una virgola mancante alle righe 10-11 e una frase da spezzare alle righe 17-18;
- `integrazione.tex`: «che ne porta gli attributi» (riga 11) e due «perché» nella stessa frase (righe 20-21);
- vincolo 16 «o a un componente» → «o ad almeno un componente»; vincolo 22 «e la sua data non precede»;
- «per ora» in `C_progettazione.tex:15`;
- «1,9 volte meno»: già rivisto con l'utente;
- Op. 22 «del turno» → «di un turno»;
- «Gli altri attributi» prima della tabella dei domini.

---

## 5. Già decise, da non riaprire

- «and» nella bibliografia, trattino nel titolo, data automatica del frontespizio.
- Op. 1, «2,95 S» invece di 3 S per il contenuto della UDC: +96 accessi al giorno in tutti e due i casi, la scelta non cambia.
- Posizione della figura 8 fra le tabelle relazionali.
- Mezza pagina bianca a p. 8 (decisione del 14/12).
- In attesa di risposte esterne:
  - Consegna tolta: aspetta il collega del magazzino;
  - stato della cella non tradotto e vincoli delle gerarchie fuori dal PDF: aspettano la docente.

---

## 6. Controlli senza problemi (prima revisione)

- **Regole del corso:**
  - 2 instance-of, 3 part-of, 8 gerarchie, tutte evidenziate;
  - 6, 4 e 6 concetti per vista;
  - glossario e scheletro per ogni vista;
  - tutte le viste entro 1,5 pagine;
  - la fase 4 ha tutte le parti richieste;
  - 25 pagine.
- **Sezioni 2 e 3:** glossari e scheletri coincidono con il testo. Evoluzioni e figure coincidono. Figura integrata e dizionario hanno 57 entità e 57 relazioni con gli stessi nomi, cardinalità e identificatori.
- **Sezione 4:**
  - i volumi rispettano le cardinalità;
  - le frequenze × 365 tornano con i volumi;
  - ogni attributo ha la sua colonna;
  - le chiavi esterne sono facoltative dove il lato è 0;
  - gli elenchi di valori coincidono con il 3.6.
- **Riferimenti:** tutti risolti; indice corretto.
- **Tipografia:** nessun overfull; font incorporati.
- **Regole del gruppo:** niente lettere delle viste, codici di lavoro o trattini lunghi nel PDF.
