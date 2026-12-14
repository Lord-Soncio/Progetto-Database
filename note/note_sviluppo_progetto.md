# Note di sviluppo — progetto System Logistics

Note di lavoro del gruppo, **da non inserire nel documento consegnato**. Raccolgono le parti tolte dalle
fasi 1–2 (6/11/2026), utili per le fasi successive. Le cifre sono stime verosimili, non dati reali di
System Logistics.

## Volumi indicativi (per la tabella dei volumi, fase 4)

| Vista | Concetto | Volume |
|---|---|---|
| A | Articoli | circa 400 |
| A | Corridoi del magazzino automatico | 8, ognuno con un traslo-elevatore |
| A | Celle | circa 20.000 |
| A | UDC in giacenza | in media 18.000 |
| A | Missioni | circa 4.000 al giorno |
| A | Ordini di spedizione | circa 150 al giorno |
| B | Macchine installate | circa 150 |
| B | Guasti | circa 30 al giorno |
| B | Ricambi a deposito | circa 800 codici |
| C | Sensori | circa 600 |
| C | Misure | circa 900.000 al giorno (campionamento tipico: 1 minuto) |
| C | Eventi | circa 30.000 al giorno |
| C | Versioni del gemello | alcune all'anno, una per ogni calibrazione |
| C | Repliche per versione | una per macchina, circa 150 |
| C | Simulazioni | 3 al giorno dello scenario di riferimento (una per turno), più alcune a settimana di scenari ipotetici |
| C | Valori reali degli indicatori | 4 indicatori × 150 macchine × 3 turni, circa 1.800 al giorno |
| C | Valori previsti degli indicatori | 4 indicatori × 150 macchine, circa 600 per simulazione |

## Operazioni con frequenza (per la tabella delle operazioni, fase 4)

Nel documento le operazioni sono descritte in prosa, all'inizio di ogni vista, senza numeri.

**Vista A — Responsabile delle operazioni di magazzino**
- OA1 Registrare l'arrivo di una UDC dalla produzione e la sua missione di ingresso (2.000/giorno).
- OA2 Visualizzare la giacenza di un articolo per lotto e per ubicazione (100/giorno).
- OA3 Bloccare o sbloccare un lotto (alcune volte a settimana).
- OA4 Rilasciare un ordine e seguirne le missioni di uscita (150/giorno).
- OA5 Elencare i lotti in giacenza che scadono entro un numero di giorni dato (1/giorno).
- OA6 Visualizzare le missioni in coda e in esecuzione di ogni macchina (50/giorno).

**Vista B — Tecnico dell'assistenza**
- OB1 Aprire un intervento correttivo per uno o più guasti aperti (10/giorno).
- OB2 Chiudere un intervento registrando tecnici, ore lavorate e ricambi usati (12/giorno).
- OB3 Elencare gli interventi preventivi in scadenza nella settimana (1/settimana).
- OB4 Elencare i ricambi sotto la scorta minima (1/giorno).
- OB5 Visualizzare lo storico dei guasti e degli interventi di una macchina (20/giorno).
- OB6 Elencare i componenti vicini alla fine della vita utile (1/settimana).

**Vista C — Analista delle prestazioni e del gemello digitale**
- OC1 Acquisire in automatico misure ed eventi dal campo (in continuo).
- OC2 Calcolare gli indicatori di ogni macchina a fine turno e simulare lo scenario di riferimento dello
  stesso turno (3/giorno).
- OC3 Visualizzare le misure di un sensore o gli eventi di una macchina in un intervallo di tempo
  (50/giorno).
- OC4 Registrare una nuova versione del gemello dopo una calibrazione, con i parametri delle repliche
  (alcune volte all'anno).
- OC5 Definire uno scenario ipotetico e simularlo su una versione del gemello (alcune volte a settimana).
- OC6 Confrontare valori reali e previsti degli indicatori di una macchina (20/giorno).
- OC7 Elencare le macchine segnalate nell'ultima settimana, cioè con scostamento dal previsto oltre la
  soglia, e quelle sotto l'obiettivo contrattuale (1/giorno).

## Costrutti evidenziati nei requisiti (vincoli della fase 1)

Nel PDF ogni costrutto è evidenziato con un colore e un tag (IO, PO, G); qui c'è l'elenco completo per
controllare i vincoli del corso: almeno 2 tra instance-of e part-of e almeno 2 gerarchie, sull'intero
progetto. Ce ne sono 2 instance-of, 3 part-of e 8 gerarchie, quindi i vincoli sono rispettati
(dall'11/11 la vista C ha un costrutto di ogni tipo; sempre dall'11/11 la vista A ha anche la gerarchia
della UDC, introdotta dal suo membro nella riscrittura dei requisiti).
Il 12/11, su decisione del gruppo:
- **ipotesi «macchine su misura»**: ogni macchina è progettata per l'impianto e ha valori suoi, che non
  si raggruppano per modello. Quindi non c'è più l'entità Modello / Tipo di macchina né l'instance-of
  macchina → modello. Portata e velocità nominali sono attributi della macchina e il piano di
  manutenzione è definito per ogni macchina;
- nella A e nella B le macchine si dividono in traslo-elevatori, trasportatori e LGV (gerarchia, con la
  stessa frase in tutte e due le viste);
- il part-of «Il magazzino è diviso in corridoi» non è più evidenziato, perché il magazzino è uno solo.
- Per rendere solida la gerarchia delle macchine servono attributi o legami propri per ogni categoria
  (per esempio il corridoio servito dal traslo-elevatore, il tipo a rulli o a catene del trasportatore,
  un dato dell'LGV da decidere). Se più macchine avessero lo stesso piano di manutenzione, con questa
  ipotesi andrebbe ripetuto.

| Tag | Costrutto | Concetti coinvolti | Vista e paragrafo |
|---|---|---|---|
| IO | instance-of | Lotto è istanza di Articolo | A, Articoli e lotti |
| PO | part-of | Cella fa parte di Corridoio | A, Ubicazioni |
| G | gerarchia | UDC: pallet, contenitore | A, Unità di carico |
| G | gerarchia | Ubicazione: cella, baia | A, Ubicazioni |
| G | gerarchia | Missione: ingresso, uscita, trasferimento | A, Missioni |
| G | gerarchia | Macchina: traslo-elevatore, trasportatore, veicolo laser comandato | A, Macchine |
| G | gerarchia | Macchina: traslo-elevatore, trasportatore, LGV | B, Macchine |
| PO | part-of | Componente fa parte di Macchina | B, Componenti |
| G | gerarchia | Intervento: preventivo, correttivo | B, Guasti |
| IO | instance-of | Simulazione è istanza di Scenario | C, Scenari e simulazioni |
| PO | part-of | Replica (di una macchina) fa parte di Versione del gemello | C, Gemello digitale |
| G | gerarchia | Sensore: di macchina, ambientale | C, Sensori e misure |
| G | gerarchia | Evento: cambio di stato, allarme, fine missione | C, Eventi |

## Ambiguità risolte (sinonimi e omonimi)

**Vista A**
- «Unità di carico» indica una UDC, di cui pallet e contenitore sono i due casi (gerarchia di UDC):
  dall'11/11 «pallet» non è più un sinonimo di UDC. «Posizione» indica un'ubicazione, di cui cella e
  baia sono i due casi (gerarchia di Ubicazione).
- «Prelievo» è un omonimo: è sia l'uscita di una UDC dal magazzino sia la presa di colli in una baia.
  Nel testo si usano quindi «missione di uscita» e «picking».
- Dal 15/11 «Prodotto» è sinonimo di Articolo nel glossario: nel testo compare con questo senso
  («univoco all'interno dello stesso prodotto», «correttezza del prodotto»).
- **Missione** (scelta del 15/11): è l'intero spostamento di una UDC da un'ubicazione di origine a una
  di destinazione, che di solito impiega più macchine in sequenza, ognuna per un tratto. È il senso usato
  dai software di gestione del magazzino (WMS/WCS). Nella letteratura sui magazzini automatici
  «missione» o «ciclo» indica anche il singolo movimento del traslo-elevatore, ma qui non si usa con
  questo senso. Conseguenze nel testo:
  - per ogni macchina impiegata si registrano il «numero d'ordine nella sequenza» (non più
    «posizione», che è il sinonimo di Ubicazione) e gli istanti del suo tratto;
  - nella vista C l'evento di fine missione indica la missione di cui la macchina ha concluso il
    proprio tratto.
- L'identificativo della macchina è la «matricola» sia in A sia in B (dal 15/11; prima A diceva
  «codice»).

**Vista B**
- «Allarme» ed «errore» indicano un guasto; «ordine di lavoro» indica un intervento, da non confondere
  con l'ordine di spedizione della vista A.
- Componente (parte montata sulla macchina) e ricambio (pezzo a deposito) sono concetti distinti.

**Vista C**
- «KPI» e «prestazione» indicano un indicatore; «modello di simulazione» indica il gemello digitale.
- «Modello» da solo non si usa: dal 12/11 nella vista B non c'è più il modello di macchina (macchine su
  misura) e nella vista C compare solo in «modello digitale», uno dei livelli di integrazione.
- «Modello digitale» e «ombra digitale» sono solo livelli di integrazione di una versione del gemello
  (Kritzinger et al. 2018), non concetti distinti. Il livello più alto è scritto «gemello vero e
  proprio» per non confonderlo con il concetto.
- La misura (valore letto da un sensore) è distinta dall'indicatore: l'indicatore è la definizione
  (codice, nome, formula, unità, soglia), il valore reale per macchina e turno è un dato della relazione
  Calcolo.
- La replica è la parte di una versione del gemello che corrisponde a una macchina; non va confusa con
  la macchina fisica.

## Note sugli schemi scheletro e sul raffinamento (fase 3)

- Metodo: strategia inside-out (Atzeni et al., *Basi di dati*, cap. 7). Il glossario contiene solo i
  concetti dello scheletro e la colonna Collegamenti coincide con le relazioni dello scheletro.
- Lo scheletro non ha attributi, cardinalità né gerarchie; di ogni coppia instance-of compare un solo
  concetto.
- Concetti rimasti fuori dagli scheletri, da aggiungere nel raffinamento:
  - Lotto, istanza di Articolo (instance-of della vista A);
  - Corridoio, che contiene le celle (part-of della vista A);
  - Piano di manutenzione (attività con descrizione e periodicità), legato a ogni macchina: dal 12/11
    non c'è più il tipo di macchina (ipotesi «macchine su misura»);
  - sottoclassi di Macchina (traslo-elevatore, trasportatore, LGV), ciascuna con i suoi attributi;
  - Misura, dettaglio del sensore;
  - Simulazione, istanza dello scenario (instance-of della vista C);
  - Versione del gemello e Replica (part-of della vista C): in fase 3 l'entità Gemello digitale diventa
    di fatto Versione del gemello, perché di gemello ce n'è uno solo per impianto, e la relazione
    Rappresentazione diventa l'entità Replica (identificata da versione e macchina, con i parametri);
  - Valore reale (macchina, indicatore, turno) e valore previsto (simulazione, macchina, indicatore):
    reificazioni delle relazioni Calcolo e Previsione;
  - Turno (data e fascia oraria), oggi attributo del valore reale.
- Relazioni dello scheletro della vista A cambiate il 12/11:
  - Missione e Ubicazione sono collegate da un'unica relazione, Cammino, al posto di Origine e
    Destinazione. Nello schema E/R va distinta di nuovo l'ubicazione di origine da quella di
    destinazione (con due relazioni o con un ruolo), perché il testo le nomina tutte e due.
  - Movimentazione (UDC–Missione) diventa Selezione. «Spostamento» è stato scartato perché è il
    sinonimo di Missione nel glossario.
  - Evasione (Ordine–Missione) diventa Completamento. «Risoluzione» è stato scartato perché è già la
    relazione Guasto–Tecnico della vista B.
- UDC (vista A, dal 12/11): non ha più l'attributo «tipo», perché la gerarchia pallet/contenitore lo
  rendeva un doppione. Tutte le UDC hanno codice e peso; il Pallet ha anche lunghezza, larghezza e
  altezza di ingombro, misurate al ricevimento (controllo di sagoma). Nello schema E-R bastano tre
  attributi obbligatori della sottoclasse Pallet, senza un vincolo esterno. Il contenitore per ora non
  ha attributi propri.
- Vincolo non esprimibile da riportare in fase 3: un pallet può essere collocato in una cella solo se
  la sua altezza non supera l'altezza massima della cella e il suo peso non supera la portata. I
  contenitori non vanno mai nelle celle: stanno solo nelle aree di picking.
- Spunti per l'integrazione:
  - la Macchina è il concetto comune alle tre viste;
  - l'allarme (evento della vista C) corrisponde al guasto della vista B; in B diventano guasti solo gli
    allarmi che bloccano la macchina, in C la gravità va dal semplice avviso al blocco;
  - l'evento di fine missione (vista C) si lega alla missione della vista A. Dall'11/11 la vista C non
    registra più la durata del ciclo: il tempo di ciclo si calcola dai tratti di missione della vista A.

## Revisione della vista C (11/11/2026)

Scelte fatte con il membro della vista C, da ricordare se il testo viene ritoccato:
- l'analista lavora nel servizio clienti di System Logistics e segue l'impianto da remoto;
- il concetto resta «Gemello digitale» (alternativa scartata per ora: «Versione del gemello», che
  eviterebbe un'entità con una sola istanza; da riprendere in fase 3);
- part-of aggiunto: ogni versione del gemello è composta dalle repliche delle macchine;
- confronto: il riferimento di ogni macchina è il valore previsto dal gemello (scenario di riferimento
  simulato a ogni turno), con una soglia di scostamento; solo alcuni indicatori, come la disponibilità,
  hanno anche un valore obiettivo fissato nel contratto di assistenza;
- tolta la durata del ciclo dall'evento di fine missione (si ripeteva con i tratti della vista A);
- pagine della vista C: 1,38 (prima 1,05). Il glossario e lo scheletro di C finiscono a circa 10 pt dal
  fondo di pagina 5: se A, B o i requisiti di C crescono di più di una riga, lo scheletro passa a
  pagina 6 e lascia un bianco. L'impaginazione va ricontrollata quando tutte le viste sono definitive.

## Fase 3, vista C (30/11/2026)

File `Progetto_LaTeX/viste/C_progettazione.tex`, incluso nella nuova sezione 3 di main.tex: evoluzione dello scheletro (10 passi), schema E-R finale (figura ruotata), dizionario dei dati, 14 vincoli non esprimibili. Scelte dell'utente: Gemello digitale -> entità Versione del gemello; Turno come entità; Condizione come entità (identificata da scenario e numero, macchina facoltativa). Ternarie reificate in Valore reale (macchina, indicatore, turno) e Valore previsto (simulazione, macchina, indicatore). Nomi di relazione evitati perché già in A/B: Esecuzione, Composizione, Utilizzo. Fine missione tiene il codice della missione come attributo, da collegare a Missione (A) nell'integrazione.

Aggiornamento 30/11 (commenti dell'utente sulla fase 3 C):
- Replica condivisa tra versioni: relazione Struttura molti a molti, Replica identificata da macchina + numero. Il part-of evidenziato nel testo delle fasi 1-2 resta per ora: l'utente chiede alla professoressa come comportarsi.
- Sottotipo «Fine missione» rinominato «Fine tratto» (la missione è l'intero spostamento, la macchina ne esegue un tratto).
- Simulazione identificata da scenario + versione + numero; Riproduzione verso Turno resta (0,1): le simulazioni ipotetiche non riproducono un turno realmente lavorato.
- Identificatori composti disegnati con arco + pallino pieno (notazione Atzeni) su Misura, Evento, Valore reale, Valore previsto, Replica, Condizione, Simulazione, Turno.

Aggiornamento 01/12 (fase 3 C, modifiche accumulate):
- Sensore di macchina: attributo Nome (punto di misura, es. «sensore temperatura motore»), identificatore secondario Macchina + Nome; il sensore resta lo stesso quando si sostituisce il dispositivo.
- Replica rinominata «Replica virtuale» (come nel testo dei requisiti).
- Vincolo 5 sostituito da regole di derivazione per indicatore (disponibilità, throughput e tempo di ciclo, energia per missione).
- Punto 9 dell'evoluzione riscritto; tolto «Si evita così una relazione ternaria» dal punto 5.
- Schema E-R colorato: entità #E8E4F5/#6F5FA8, relazioni #E3EFDC/#6E9457, cardinalità #8E2C48 (tavolozza lilla e verde salvia).

## Vincoli tolti, da tenere da parte (fase 3, vista C)

- Ex vincolo 9, tolto il 02/12/2026 su richiesta dell'utente (non viene dai requisiti; impedirebbe di tornare ai parametri di una vecchia calibrazione e richiederebbe un trigger in fase 5). Testo per reinserirlo:
  «Una replica virtuale è usata da versioni consecutive: dalla versione in cui nasce fino a quella che precede la calibrazione che la sostituisce.»

Aggiornamento 02/12 (fase 3 C):
- Turno identificato da Data + Fascia oraria; nuova entità Fascia oraria (Nome, Ora di inizio, Ora di fine) collegata da Orario; vincolo 4 sulle fasce che non si sovrappongono (notte: data di inizio).
- Scenario specializzato (t,e) in Scenario di riferimento (Riproduzione (1,1) verso Turno (0,1)) e Scenario ipotetico (Base (1,1) verso lo scenario di riferimento; Definizione (1,N) verso Condizione). Tolti attributo Di riferimento e vincoli 6 e 7; Riproduzione non è più su Simulazione.
- Vincolo sulle repliche: «per ogni macchina presente alla data di calibrazione»; tolto il vincolo delle versioni consecutive (testo salvato sopra); tenuto quello dei valori previsti solo per macchine con replica.
- Schema riorganizzato: blocco scenari in alto a destra, Realizzazione verticale verso Simulazione, Riproduzione lungo il bordo destro, Fascia oraria accanto al Turno.
- 02/12, ripensamento: Fascia oraria torna attributo di Turno (tolte entità Fascia oraria e relazione Orario). Vincolo 4 = dominio: mattino 6-14, pomeriggio 14-22, notte 22-6; il turno di notte ha la data di inizio.

## Fase 3, vista A (02-03/12/2026)

Schema E-R in `viste/A_progettazione.tex`, ricavato dal drawio del collega (`Downloads/schema_er_magazzino_fixed.drawio`). Per ora solo la figura: evoluzione, dizionario e vincoli sono ancora da fare.

Risposte del collega (03/12):
- **Corridoio–Traslo-elevatore:** ogni corridoio ha il suo traslo-elevatore, quindi Servizio resta (1,1)/(1,1). Come immaginare il magazzino: «una serie di scaffalature alternate da traslo-elevatori che inseriscono/recuperano i materiali dalle scaffalature e li depositano su un nastro trasportatore, che li porta all'area designata dove gli LGV li raccolgono/depositano».
- **Stato del lotto:** solo bloccato/sbloccato. Da mettere tra i vincoli (dominio) e nel dizionario.
- **Missioni e baie:** Ricevimento collega Missione di ingresso a Baia di ingresso, Consegna collega Missione di uscita a Baia di uscita. I trasferimenti tra baie restano sulla Baia generica.
- **Gerarchia delle baie:** totale e sovrapposta, (t,s) nella notazione del corso. Il testo dei requisiti dice «le baie … hanno un tipo»: l'utente ha scelto di lasciarlo così (03/12). *Superata dalla revisione 03/12 sotto.*

Revisione dell'utente (03/12):
- **Gerarchia delle baie tolta** (poi reinserita, vedi sotto): Presenza, Caricamento, Consegna, Ricevimento e i trasferimenti tra baie erano collegati direttamente a Baia, con l'attributo multivalore Tipo (1,N).
- **Gerarchia delle baie reinserita** (03/12, scelta finale): un tipo con vincoli esterni sarebbe stato una scelta debole, perché le sottoentità hanno relazioni proprie. Togliere «hanno un tipo» dal testo era l'alternativa, scartata. Le quattro baie (uscita, carico, picking, ingresso) sono disegnate «a lista» a sinistra di Baia, con una linea verticale comune e la freccia (t,s) nel lato sinistro di Baia. Consegna entra da sopra in Baia di uscita, Caricamento e Presenza da sinistra, Ricevimento scende tra Baia e Cella e arriva da sotto in Baia di ingresso. Ubicazione è spostata un po' a sinistra con gli attributi sotto. Il testo «hanno un tipo» resta.
- **Esito del controllo** anche sulla Missione di uscita; aggiornato il paragrafo «Missioni» di `A_requisiti.tex` («registrano anch'esse l'esito del controllo»).
- **Identificatori composti** di Lotto e Tratto: il pallino ora chiude la linea dal lato del collegamento (1,1), come nella vista C.
- **Layout:** Trasferimento tra baie sopra Baia, Trasferimento tra celle sopra Cella; Baia e Cella affiancate con Ubicazione sotto, così i sottotipi di Missione di trasferimento non stanno più in mezzo a quelli di Ubicazione. Attributi dei sottotipi di missione tutti a destra.

Incroci rimasti nello schema: 4, inevitabili (struttura K3,4 tra Missione, Baia, Cella e i sottotipi di missione, più la gerarchia delle baie), disegnati con un archetto: Estrazione sopra la linea di gerarchia di Trasferimento tra baie, Ricevimento sopra quella di Trasferimento tra celle, e sulla discesa di Ricevimento Estrazione e la linea di gerarchia Cella–Ubicazione. Gli archetti (`\hop`) vanno disegnati **per ultimi** nel tikzpicture: se una linea orizzontale viene disegnata dopo, passa sopra l'archetto (errore segnalato dall'utente il 03/12).

### Vincoli non esprimibili proposti (vista A, da analizzare)
**Aggiornamento 04/12:** su richiesta dell'utente i vincoli di A e B ora sono nel PDF (§3.2 «Vista A – Vincoli non esprimibili» in fondo a `viste/A_progettazione.tex`, §3.4 per B), perché i colleghi li verifichino. Il riferimento è il PDF; l'elenco qui sotto è la bozza precedente. Nella revisione:
- aggiunti domini (numero di elementi, peso, dimensioni, altezza e portata > 0; esito del controllo, da valutare);
- aggiunte proposte *da valutare*: scadenza = produzione + durata di conservazione; esito del controllo presente a missione completata; coerenza missione–collocazione; traslo-elevatore del corridoio nei tratti; elementi per pallet;
- **schema A corretto:** Istante di inizio e Istante di fine della Missione e Istante di fine del Tratto ora sono (0,1). Il vincolo 9 («una missione in coda non ha istante di inizio») contraddiceva attributi obbligatori. Due frasi aggiunte all'evoluzione (passi 5 e 7). Esito del controllo resta obbligatorio, con un dubbio tra i vincoli.

Per scelta dell'utente (03/12) i vincoli si scrivono solo per lo schema integrato finale (come nel progetto di riferimento TurtleBox): per ora sono solo annotati qui. La sezione «Vincoli non esprimibili» della vista C resta dov'è; più avanti verrà rinominata «Vincoli» (generale) e vi si aggiungeranno quelli delle viste A, B e dello schema totale.
1. **Lotti di una UDC:** se una UDC contiene più lotti, sono tutti dello stesso articolo (proposta dell'utente). Non si esprime nello schema E-R: Lotto è identificato da Articolo; anche aggiungendo una relazione UDC–Articolo servirebbe comunque il vincolo che l'articolo di ogni lotto contenuto coincida con quello della UDC (vincolo su un ciclo di relazioni).
2. ~~Tipo delle baie nelle relazioni~~: non serve più, la gerarchia delle baie è stata reinserita (03/12).
3. **Domini:** stato del lotto {bloccato, sbloccato} (risposta del collega); stato dell'ubicazione {libera, occupata, bloccata}; stato della missione {in coda, in esecuzione, completata, annullata}; stato della macchina {in lavoro, in attesa, in errore, in manutenzione}.
4. **Trasferimenti:** la baia (o la cella) di origine è diversa da quella di destinazione.
5. **Solo pallet nelle celle:** la UDC selezionata da una missione di ingresso, di uscita o di trasferimento tra celle è un pallet.
6. **Capienza della cella:** un pallet collocato in una cella ha altezza non superiore all'altezza massima e peso non superiore alla portata massima della cella.
7. **Stato della cella:** una cella con un pallet collocato non è «libera»; una cella «occupata» ha un pallet collocato.
8. **Date del lotto:** la data di scadenza non precede la data di produzione.
9. **Istanti della missione:** creazione ≤ inizio ≤ fine; una missione in coda non ha istante di inizio, una completata ha l'istante di fine.
10. **Tratti:** numerati 1, 2, … senza salti nella missione; ogni tratto inizia non prima della fine del precedente e cade tra inizio e fine della missione.
11. **Ordini evasi:** le missioni di uscita che completano un ordine portano UDC con lotti degli articoli richiesti dall'ordine.
12. **Lotti bloccati:** una UDC con un lotto bloccato non è selezionata da una missione di uscita.

(Elenco scritto il 03/12 su richiesta dell'utente: per ora **non** va nel PDF.)

Il 03/12 l'utente ha anche fatto togliere il paragrafo introduttivo e il titolo «Vista A – Schema E-R finale»: la figura sta nella nuova sezione «Vista A – Evoluzione dello schema scheletro», che la richiama.

## Fase 3, vista B (04/12/2026)

Schema E-R in `Progetto_LaTeX/viste/B_progettazione.tex` (incluso in main.tex tra A e C): evoluzione dello scheletro (7 passi) e figura ruotata `fig:er-B`, con le stesse convenzioni di A e C. Ricavato dalla bozza a mano del collega (`Downloads/Bassi Iodati.pdf`). Niente dizionario e niente vincoli nel PDF, come per la vista A.

Correzioni alla bozza (imposte dal testo o da decisioni già prese):
- Componente e Ricambio separati: la gerarchia Componente → Installato / In magazzino univa il pezzo montato e l'articolo a deposito (che ha una quantità). Il collega stesso l'aveva segnata come «probabilmente sbagliata».
- Componente identificato da Macchina + codice di posizione (part-of), non da un codice proprio.
- Intervento–Macchina (relazione Manutenzione) (1,N) invece di (1,1): «una macchina o un gruppo di macchine».
- Risoluzione collega Guasto all'Intervento correttivo (non all'Intervento): Guasto (0,N), perché il lavoro può richiedere più visite; Correttivo (1,N).
- Attributi completati dal testo (Macchina, Intervento, Tecnico, Ricambio); Guasto identificato da Macchina + Istante (come l'Evento della vista C).
- Tutti i rombi hanno un nome: Segnalazione, Composizione, Piano, Manutenzione, Partecipazione (ore lavorate), Risoluzione, Attuazione (ore di funzionamento), Utilizzo (quantità), Compatibilità (modifiche). Evitati «Prelievo» (omonimo nella vista A), «Esecuzione», «Svolgimento» e «Coinvolgimento» (già usati in A e C).
- Attributo della macchina chiamato «Posizione nell'impianto», perché «Posizione» è sinonimo di Ubicazione nel glossario di A.

Scelte dell'utente (questionario del 04/12):
- Guasto: attributo Stato (aperto/risolto); causa e durata del fermo sull'Intervento correttivo, come dice il testo. Scartate la gerarchia Aperto/Risolto della bozza (con il terzo stato «in corso», che il testo non nomina) e i dati sul guasto.
- Attributi della bozza non presenti nel testo: tenuti tutti. Aggiunte le frasi in `B_requisiti.tex`:
  - sottotipi: Traslo-elevatore (Corsa asse X, Corsa asse Y), Trasportatore (Larghezza, Lunghezza), LGV (Area di lavoro, Numero di assi);
  - Modifiche sulla relazione Compatibilità;
  - Descrizione del componente.
  Il significato di «Asse X/Y», «Area» e «N° assi» è una mia interpretazione: da confermare con il collega.
- Riordino (Tecnico–Componente nella bozza): prima tolto, poi **reintrodotto** (04/12, su proposta dell'utente). System Logistics tiene un deposito di ricambi presso lo stabilimento del committente; la base di dati riguarda un solo impianto, quindi «il deposito» è quello locale e il riordino è la richiesta di rifornirlo alla sede.
  - Modellato come entità Riordino (Numero; Data, Quantità richiesta, Data di consegna (0,1)) con Emissione (Riordino (1,1) – Tecnico (0,N)) e Rifornimento (Riordino (1,1) – Ricambio (0,N)).
  - È un'entità, non una relazione Tecnico–Ricambio, perché lo stesso tecnico può riordinare più volte lo stesso ricambio.
  - Requisiti: «deposito dello stabilimento» e la frase «di ogni riordino si registrano numero, data, quantità richiesta e, all'arrivo dei pezzi, la data di consegna».
  - Evoluzione: passo 8.
  - Schema: Tecnico è sotto Intervento (Partecipazione verticale), Riordino sotto Ricambio; i sottotipi di Intervento sono a sinistra, a lista, con la freccia (t,e) nel lato sinistro; Attuazione gira sotto tutto lo schema.
  - Non ho trovato fonti specifiche su System Logistics: nel settore la pratica è diffusa (per esempio TGW, Stöcklin).
- Piano di manutenzione: entità Attività di manutenzione (Macchina + Numero; Descrizione, Periodicità, Unità di misura), collegata all'Intervento preventivo da Attuazione, con le ore della macchina all'esecuzione. Su richiesta dell'utente c'è anche l'attributo «Ore all'ultima esecuzione» dell'attività. È ridondante: si ricava dall'ultima Attuazione, da valutare in fase 4.
  - Le ore all'esecuzione e quelle all'ultima esecuzione **non** sono nel testo dei requisiti: il passo dell'evoluzione lo dice, come per Nome nella vista C. Le frasi nei requisiti erano state scritte e poi tolte per l'impaginazione.

Impaginazione: la frase sui sottotipi allunga il paragrafo «Macchine» di una riga. Lo schema scheletro di A passa così a pagina 5 (stampata) e pagina 4 resta vuota per circa metà. L'utente ha scelto di lasciare il bianco e di sistemare l'impaginazione alla fine della fase 3. Soluzioni già provate:
- `\looseness=-1` sul paragrafo d'apertura di B: non basta;
- testo più corto (anche togliendo «all'interno dello stabile del committente»): non basta;
- `\paragraph` a 0,8 ex (oggi 1,0): funziona;
- in alternativa, togliere la frase dai requisiti e dirlo solo nell'evoluzione.

### Vincoli non esprimibili proposti (vista B, da analizzare)
**Aggiornamento 04/12:** ora sono nel PDF (§3.4, in fondo a `viste/B_progettazione.tex`); il riferimento è il PDF. Correzioni fatte nella revisione rispetto all'elenco qui sotto:
- domini: esito {completato, da completare} (serviva ai punti 10 e 12), misure e ore lavorate > 0, contatori ≥ 0;
- chiusura: causa e durata del fermo si registrano solo a intervento chiuso;
- riordini: all'arrivo la quantità cresce della quantità *richiesta* (non esiste una «quantità consegnata»); il riordino si chiede solo per un ricambio sotto scorta;
- componente vicino al fine vita: soglia della vita utile da fissare (es. 90%);
- «data di montaggio ≥ anno di installazione» marcato *da verificare*: i componenti originali potrebbero essere montati prima dell'installazione;
- regole di derivazione riunite in un punto (rinvio, ritardo, richiesta evasa compresi);
- Sostituzione spostata su Intervento (vedi sotto): vincoli 2, 6 e 7 adattati, più un *(da valutare)* sul prelievo di un ricambio compatibile per ogni componente sostituito.
*Aggiornati il 04/12 dopo il confronto con lo schema indipendente e le scelte P1-P4.*

1. **Domini e valori ammessi:**
   - stato del guasto {aperto, risolto};
   - gravità: scala da 1 a 10 nella bozza del collega, da confermare;
   - specializzazione {meccanica, elettrica, software};
   - unità di misura della periodicità {ore, giorni};
   - periodicità > 0, vita utile > 0, durata del fermo ≥ 0;
   - anno di installazione ≤ anno corrente;
   - quantità disponibile ≥ 0, scorta minima ≥ 0.
2. **Coerenza con le macchine dell'intervento:**
   - un intervento correttivo risolve solo guasti delle macchine a cui si riferisce (Manutenzione), se ne risolve;
   - un intervento preventivo svolge solo attività del piano di quelle macchine, se ne svolge;
   - un intervento preventivo svolge almeno un'attività del piano (Attuazione) o sostituisce almeno un componente (Sostituzione);
   - i componenti che un intervento (preventivo o correttivo) sostituisce appartengono alle sue macchine (Manutenzione).
3. **Date:** la data di un intervento correttivo non precede l'istante dei guasti che risolve.
4. **Orari e chiusura dell'intervento:**
   - ora di inizio < ora di fine;
   - le ore lavorate da ogni tecnico non superano la durata dell'intervento;
   - ora di fine ed esito sono entrambi nulli (intervento aperto) o entrambi valorizzati (intervento chiuso).
5. **Ore all'ultima esecuzione** (non più derivata: è l'unico posto dove si registra la lettura delle ore):
   - **regola di aggiornamento:** quando un intervento preventivo svolge l'attività (Attuazione), diventa il valore delle ore di funzionamento della macchina in quel momento;
   - per un'attività mai eseguita vale un valore di partenza (per esempio le ore della macchina all'attivazione del piano);
   - non supera le ore di funzionamento della macchina.
6. **Componenti:**
   - le ore di funzionamento non superano quelle della macchina;
   - la data di montaggio non precede l'anno di installazione;
   - **regola di aggiornamento:** quando un intervento sostituisce il componente (Sostituzione), la data di montaggio diventa la data dell'intervento e le ore tornano a 0;
   - *(da valutare)* un componente sostituito da un preventivo, se ha una vita utile, era vicino al fine vita;
   - i contatori della macchina e le ore dei componenti sono aggiornati dal sistema (dati del PLC), non dal tecnico.
7. **Ricambi utilizzati:**
   - quantità > 0;
   - la quantità prelevata non supera la quantità disponibile;
   - **regola di aggiornamento:** a ogni prelievo la quantità disponibile del ricambio diminuisce;
   - il ricambio può sostituire almeno un componente di una macchina dell'intervento;
   - *(da valutare)* per ogni componente sostituito l'intervento preleva almeno un ricambio che può sostituirlo (Utilizzo, Compatibilità), salvo pezzi non presenti nel deposito.
8. **Regole di derivazione:**
   - attività in scadenza: ore della macchina − ore all'ultima esecuzione ≥ periodicità (in ore), oppure giorni dalla data dell'ultimo intervento preventivo che l'ha svolta ≥ periodicità (in giorni);
   - componente vicino al fine vita: ore di funzionamento vicine alla vita utile;
   - ricambio sotto scorta: quantità disponibile < scorta minima;
   - ricambio da riordinare: sotto scorta e senza un riordino in attesa (senza data di consegna);
   - intervento aperto: senza ora di fine;
   - macchina ferma: ha almeno un guasto aperto.
9. **Riordini:**
   - quantità richiesta > 0;
   - la data di consegna non precede la data del riordino;
   - all'arrivo la quantità disponibile del ricambio cresce della quantità consegnata.
10. **Richieste di assistenza:**
    - ogni richiesta automatica è collegata ad almeno un'attività del piano (Scadenza) o a un componente (Usura);
    - una richiesta automatica nasce solo per attività in scadenza o per componenti vicini al fine vita (regole del punto 8);
    - *(da valutare)* gli interventi che evadono una richiesta del committente (tramite le sue programmazioni) riguardano le macchine indicate, se ce ne sono; quelli che evadono una richiesta automatica sono preventivi e svolgono le attività in scadenza (Scadenza) o sostituiscono i componenti usurati (Usura) che l'hanno generata;
    - derivazione: una richiesta è evasa se una sua programmazione ha un intervento chiuso con esito «completato».
11. **Programmazioni ed evasione:**
    - la data della decisione non precede l'istante di ricezione della richiesta;
    - la data prevista non precede la data della decisione;
    - la data di un intervento collegato (Evasione) non precede la data della decisione della programmazione;
    - i numeri crescono con la data della decisione;
    - una programmazione senza interventi seguita da un'altra è un rinvio (derivato);
    - ritardo = data dell'intervento − data prevista (derivato);
    - convenzione: ogni intervento che evade una richiesta passa da una sua programmazione, anche fissata il giorno stesso per le urgenze.
12. *(Da decidere)* Alla chiusura di un correttivo con esito «completato», i guasti che risolve passano a «risolto».

Spunti per l'integrazione:
- Macchina: matricola in A e B, codice in C.
- Sottotipi: «LGV» in B, «Veicolo laser comandato» in A; Servizio (A) sul traslo-elevatore.
- Guasto (B) e Allarme (C) sono identificati entrambi da macchina e istante.
- Ore di funzionamento della macchina (B) e dati di campo di C.

### Confronto con uno schema indipendente (04/12/2026)
- Un agente senza accesso al nostro lavoro ha rifatto lo schema della vista B dal testo consegnato (fasi 1-2), da scheletro, ipotesi e regole. Materiale e analisi in `Confronto_VistaB/` (`confronto.md`).
- Esito: stesse entità (tranne Riordino), relazioni, cardinalità, identificatori e gerarchie.
- Decisioni dell'utente (04/12), applicate a requisiti, evoluzione e figura:
  - **P1:** l'intervento nasce quando il tecnico lo apre in loco. Numero, descrizione del lavoro, data e ora di inizio sono obbligatori; Ora di fine, Esito, Causa e Durata del fermo sono (0,1). Scartate la gerarchia «Intervento chiuso» (è uno stato, non un tipo) e la distinzione fra ora prevista ed effettiva.
  - **P2:** «Attività di manutenzione» è stata rinominata **Attività del piano**, perché è una voce del piano e non un'esecuzione. Tolte le ore da Attuazione, senza aggiungere «Ore macchina» su Manutenzione. Le scadenze si calcolano da Ore di funzionamento (Macchina), Ore all'ultima esecuzione e Periodicità; per le attività in giorni si usa la data dell'ultimo preventivo collegato.
  - **P3:** superata da P2. Ore all'ultima esecuzione non è più una ridondanza: è aggiornata a ogni esecuzione (vincolo 5).
  - **P4:** vincoli aggiunti alla lista sopra.
  - **Aggiunte chieste dall'utente:**
    - entità Richiesta di assistenza (Numero, Istante di ricezione, Descrizione), con gerarchia (t,e):
      - Richiesta del committente (Referente; Riferimento → Macchina (0,N)–(0,N));
      - Richiesta automatica (Scadenza → Attività del piano, Usura → Componente, entrambe (0,N)–(0,N));
    - entità Programmazione (Numero + Richiesta, Data della decisione, Data prevista), legata da Pianificazione con Richiesta (0,N) – Programmazione (1,1);
    - **Evasione Programmazione (0,N) – Intervento (0,N)**, su proposta dell'utente. Prima era Richiesta–Intervento; la richiesta ora si raggiunge passando per la programmazione. Una data rinviata non ha interventi, una visita può averne più d'uno (preventivo + correttivo), un intervento può evadere più richieste o nessuna;
    - nuove frasi nell'introduzione di `B_requisiti.tex`.
- **Manutenzione tenuta, minimi a 0** (scelta dell'utente).
  - Con i minimi (1,N) di Attuazione e Risoluzione, le macchine dell'intervento si potevano ricavare, quindi Manutenzione era ridondante. Il vincolo 2 serviva solo a tenerla coerente.
  - Quei minimi però escludevano due casi: la sostituzione di componenti vicini al fine vita (generata dalle richieste automatiche con Usura) e i problemi segnalati dal committente senza allarme del PLC.
  - Ora il preventivo in Attuazione e il correttivo in Risoluzione sono (0,N), e nei requisiti c'è la frase che ammette i due casi. Manutenzione resta l'unica fonte certa delle macchine dell'intervento, e il testo la chiede esplicitamente.
- Lo schema non è più planare: c'è un sottografo K3,3 fra {Macchina, Richiesta automatica, Intervento} e {Attività, Componente, gerarchia delle richieste}, quindi un incrocio è inevitabile.
- **Sostituzione** (richiesta dell'utente, 04/12): **Intervento (0,N) – Componente (0,N)**, cioè i componenti sostituiti da un intervento.
  - Prima era solo sul preventivo (componenti vicini al fine vita). Dopo la revisione l'utente l'ha estesa a tutti gli interventi («Sì, su Intervento»), perché anche un correttivo sostituisce componenti guasti. Ora parte dall'entità padre.
  - Prima la sostituzione si vedeva solo dalla data di montaggio. Ora è registrata: nel paragrafo Guasti l'intervento ha i «componenti sostituiti», e i correttivi risolvono il problema «anche sostituendo componenti guasti».
  - Evoluzione (passo 6) e vincoli 2, 6, 7 e 10 aggiornati.
- **Figura ridisegnata** (04/12) con le posizioni chieste dall'utente:
  - sottotipi di Macchina a sinistra;
  - Richiesta di assistenza sopra Programmazione, e Programmazione sopra Intervento;
  - sottotipi delle richieste a destra;
  - attributi di Intervento sul lato nord, con Partecipazione e Tecnico subito sotto;
  - Attuazione parte dal preventivo, a sinistra, e gira sotto lo schema verso destra.
  - Sostituzione (dopo lo spostamento su Intervento) sta fra Intervento e Componente, sopra Utilizzo; Compatibilità è scesa a y 7,3 per lasciare passare la linea da Componente.
  - Ci sono due incroci con archetto, entrambi sulla linea di Scadenza, che scavalca Sostituzione e Compatibilità. Con Sostituzione il secondo incrocio non si evita.
  - Il disegno misura 25,2 × 17,6 cm, con `\resizebox{!}{\textwidth}`. La scala è circa 0,97 (prima del ridisegno era 0,70; con Sostituzione sul preventivo 0,94).
- I requisiti di B stanno ancora in una pagina. Resta il bianco a pagina 4 stampata (lo scheletro di A va a pagina 5), da sistemare a fine fase 3.

## Fase 3, integrazione delle viste (04/12/2026)

Sezione «Integrazione delle viste» (`sec:integrazione`, figura `fig:er-tot`) in `Progetto_LaTeX/viste/integrazione.tex`, inclusa in main.tex dopo la vista C. Fatta prima della verifica dei colleghi su A e B, per scelta dell'utente.

**Come si modifica (dal 04/12 sera):** `integrazione.tex` è mantenuto **a mano**: testo e figura stanno nello stesso file. Il primo generatore (`integra.py`, che copiava le tre figure così com'erano) dava sovrapposizioni e molto bianco; l'utente ha scelto il ridisegno a mano con tutti gli attributi. Il generatore e i suoi file sono archiviati in `Database/Integrazione_schema/superato/` e non vanno più usati.
- Nomi dei nodi: prefisso a-, b-, c- per le viste; Macchina, i sottotipi e i collegamenti tra le viste non hanno prefisso e stanno in fondo alla figura.
- Vista A: lo scope `a-` è la figura di A copiata com'è, spostata di (0;−18,9), senza Macchina, i sottotipi, Esecuzione e Servizio. Gli attributi del Tratto sono sotto (sopra c'è Conclusione). Se A cambia, si può ricopiare la nuova figura togliendo le stesse righe.
- Viste B e C: ridisposte, quindi una modifica dei colleghi va riportata a mano nel punto giusto.
- Controllo: `python estrai.py` (in `Integrazione_schema`, fuori dal repository) copia il disegno in `schema.tex`; poi `pdflatex prova.tex` lo mette su una griglia (cornice x −3…56, y −23…16) e `./zoom.sh nome x0 y0 x1 y1 dpi` ritaglia un riquadro.
- Attenzione: `-|` e `|-` verso un rombo con una cardinalità hanno disegnato una linea sbagliata (Origine). Per i percorsi lunghi conviene scrivere gli angoli esplicitamente.

**Decisioni dell'utente (04/12):**
- **Macchina:** identificatore Matricola (il «Codice» di C sparisce); attributi = A (Descrizione, Stato) + B (Anno di installazione, Posizione nell'impianto, Portata e Velocità nominali, Ore di funzionamento, Cicli).
- **Sottotipo:** si chiama «LGV» (nome di B), non «Veicolo laser comandato».
- **Fine tratto ↔ Tratto:** relazione **Conclusione**, Fine tratto (1,1) – Tratto (0,1). Tolto l'attributo Codice missione.
- **Guasto ↔ Allarme:** l'utente non vuole che un guasto debba bloccare la macchina (può ridurre l'efficienza), e un guasto non nasce sempre da un allarme del PLC («altrimenti che lavoro fa l'analista?»). Quindi Guasto resta un'entità a sé, con la relazione **Origine** Guasto (0,1) – Allarme (0,1). Codice di errore tolto da Guasto: è il codice dell'allarme. Scartata la sottoentità Guasto ⊂ Allarme. **Superato l'08/12:** ogni guasto nasce da un allarme, Origine è Guasto (1,1) – Allarme (0,1) (vedi «Richiesta per guasto», in fondo).
- **Segnalazione dell'analista:** diventa il sottotipo **Richiesta dell'analista** della Richiesta di assistenza (scelta «Invia una richiesta»), con **Rilevazione** Richiesta dell'analista (1,N) – Macchina (0,N). Il tecnico apre il guasto solo se lo trova (un calo di rendimento può dipendere dal gemello o dal carico). Dal 05/12 è anche nella figura della vista B: le tre richieste stanno in colonna (committente, analista, automatica), con Rilevazione collegata dal lato destro. L'utente ha valutato e scartato l'unione con la richiesta del committente in una «Richiesta manuale». **Superato l'08/12:** Richiesta dell'analista e Rilevazione tolte, al loro posto Richiesta per guasto e Notifica.
- **Ridondanze tenute:** Stato della macchina (= stato nuovo dell'ultimo cambio di stato) e Istante di fine del tratto (= istante del fine tratto). Da valutare nella fase 4.
- **Impaginazione:** una pagina A4 ruotata. L'utente esclude l'A3: teme che la consegna non lo ammetta. Con il ridisegno la figura misura 54,9 × 36,9 cm e va in pagina con scala circa 0,445 (prima 0,35). Il 05/12 le repliche di C sono state distanziate (barra di Macchina 47,8 cm, sottotipi spostati a sinistra di 0,3) per staccare le linee delle chiavi composte dalle cardinalità e allontanare Calcolo dagli archi esterni.

**Disegno (ridisegno a mano):** Macchina è una barra orizzontale lunga 47,8 cm, con la scaletta dei suoi 9 attributi sopra, sotto Attività del piano.
- Attributi chiave (05/12, regola dell'utente per tutti gli schemi): l'attributo dell'identificatore è sempre il più vicino all'entità, cioè il gambo più corto della scaletta. Le chiavi composte (attributo + collegamento (1,1)) sono esenti: l'utente ha visto la versione forzata e ha chiesto di tenerla solo dove viene bene da sola, perché altrove peggiorava lo schema. Resta solo Lotto (Numero da solo a ovest, linea dell'identificatore più semplice); Tratto, Componente, Attività del piano, Replica virtuale, Simulazione e Programmazione sono tornati alla disposizione precedente. Intervento, dalla chiave verso l'esterno: numero, data, ora di inizio, ora di fine, descrizione del lavoro, esito.
- Gerarchie (05/12, regola dell'utente per tutti gli schemi): le sottoentità stanno sulla stessa retta, orizzontale o verticale. Erano storte solo due: nella vista B Richiesta dell'analista, ora in colonna fra Richiesta del committente e Richiesta automatica (per fare posto la parte alta della figura è salita di 1,5 e la figura in pagina è un po' più piccola), e nello schema integrato Scenario di riferimento, ora sulla riga di Scenario ipotetico, a destra della freccia (Base collegata dal basso).
- Sopra la barra: la vista B (richieste in colonna con il terzo sottotipo Richiesta dell'analista; Attività del piano a destra); all'estremo sinistro Evento con i sottotipi e Guasto sopra Allarme (Origine verticale); a destra i sensori e il gruppo Condizione–Scenari.
- Sotto la barra: la vista A; nella sua zona libera in alto a destra i sottotipi di Macchina, Esecuzione, Conclusione e Servizio (verticale fino al Corridoio); a destra le repliche di C su tre colonne (Replica/Versione, Valore previsto/Simulazione, Indicatore/Valore reale/Turno).
- Conclusione passa in un canale appena sotto la barra, dal Fine tratto al Tratto. Riproduzione e Realizzazione girano attorno all'estremo destro della barra: Riproduzione dentro, Realizzazione fuori, perciò Scenario deve stare più in alto di Scenario di riferimento.
- Restano solo gli archetti dentro A e i due di B (Scadenza scavalca Sostituzione e Compatibilità), come nelle figure delle viste.

**Da fare / da proporre al gruppo (non ancora nei requisiti):**
- B, paragrafo Guasti: la frase «Quando una macchina si ferma per un errore, il PLC invia un allarme di blocco che il sistema registra come guasto…» non vale più. Proposta: il guasto si registra quando un allarme segnala un malfunzionamento (che può fermare la macchina o solo ridurne le prestazioni) oppure quando lo trova il tecnico. La gerarchia (t,e) delle richieste ora ha tre sottotipi, anche nella figura di B; dal 05/12 i requisiti di B citano le richieste dell'analista (paragrafo introduttivo). **Superato l'08/12** (guasto solo da allarme, richieste dell'analista tolte).
- C, apertura: dal 05/12 la segnalazione al tecnico avviene «con una richiesta di assistenza» (fatto). **Superato l'08/12:** l'analista segnala la discrepanza al committente.
- Vincoli dello schema integrato e dizionario dei dati: fatti il 06/12 (vedi sotto).

## Riordino del documento (06/12/2026)

**Nomi delle viste.** Nel PDF non compaiono più le lettere: A = «Vista responsabile magazzino», B = «Vista tecnico assistenza», C = «Vista analista prestazioni» (titoli delle sottosezioni 2.x e 3.1–3.3, didascalie, testo). Nella sezione 1 i titoli sono solo il ruolo. In queste note e nei nomi dei file restano le lettere.

**Struttura della sezione 3** (scelta dell'utente): 3.1–3.3 evoluzione degli schemi scheletro delle tre viste, 3.4 integrazione, poi le quattro figure E-R di fila (`A_er.tex`, `B_er.tex`, `C_er.tex`, `integrazione_er.tex`, chiuse da `\FloatBarrier`), 3.5 dizionario dei dati dello schema integrato (`dizionario.tex`, tabelle `xltabular` in `\footnotesize`), 3.6 vincoli non esprimibili in un unico elenco (`vincoli.tex`), ordinati per vista (magazzino, tecnico, analista, integrazione) senza separatori. Il dizionario della sola vista C è stato tolto. Bibliografia senza salto pagina. Risultato: 18 pagine con il dizionario (prima 20 senza).
- Le evoluzioni sono in versione «asciutta» (1-2 righe per passo, motivazione solo se non ovvia). La versione lunga, con i vecchi vincoli per vista e il dizionario di C, è in `Versioni scartate/2026-12-06_fase3_prima_dei_tagli.md`, nel caso i colleghi la preferiscano.
- La pagina della 3.4 resta mezza vuota: le figure partono dalla pagina dopo e il dizionario le deve seguire. Si recupera solo facendo iniziare il dizionario lì, ma verrebbe spezzato dalle quattro figure. L'utente ha scelto di lasciarla così (06/12): non riproporlo.
- Righe del dizionario (richiesta dell'utente, 06/12): fra una voce e l'altra c'è una riga grigia sottile, `\rigadiz` in `dizionario.tex` = `\arrayrulecolor{black!40}\specialrule{0.3pt}{-0.5pt}{1.5pt}`, con `colortbl` caricato in main.tex. Lo spazio è asimmetrico di proposito: in ogni riga della tabella c'è più spazio sotto la linea di base che sopra le maiuscole, quindi la riga grigia sale di 0,5pt e l'aria va sotto. Così il testo sta a 2,4pt da entrambe le righe (misurato), con la stessa altezza totale di prima. Usare sempre le righe di booktabs (o `\hline`): con un `\noalign{\hrule}` grezzo longtable/xltabular sbaglia i salti pagina (pagine vuote e Overfull \vbox). Le pagine restano 18.
- `Integrazione_schema/estrai.py` legge ora il disegno da `viste/integrazione_er.tex`.

**Vincoli, decisioni del 06/12.**
- Vista A: tolte tutte le voci «da valutare», come chiesto dal collega (esito del controllo superato/non superato, scadenza = produzione + durata di conservazione, esito obbligatorio a missione completata, coerenza con la collocazione, traslo-elevatore del corridoio, elementi per pallet).
- Vista B, voci incerte risolte da me (da far confermare):
  - gravità: non più 1–10, ma una scala unica per allarmi e guasti, *avviso*, *anomalia*, *blocco* (il testo di C dice «dal semplice avviso fino al blocco della macchina»);
  - tenuta la regola «un correttivo chiuso con esito completato porta i suoi guasti a *risolto*»;
  - tenuto, riformulato: gli interventi che evadono una richiesta automatica sono preventivi; quelli che evadono una richiesta del committente o dell'analista riguardano almeno una delle macchine indicate, se ce ne sono;
  - tolti: componente sostituito da un preventivo solo se vicino al fine vita (troppo rigido: un'attività del piano può sostituire pezzi in anticipo); data di montaggio non prima dell'installazione (i pezzi originali sono montati prima); un ricambio prelevato per ogni componente sostituito (ha eccezioni, non è un vincolo);
  - tolti perché non sono vincoli sui dati: contatori aggiornati dal PLC e non dal tecnico; valore di partenza delle ore all'ultima esecuzione; ogni intervento che evade una richiesta passa da una programmazione (lo dice già lo schema).
- Aggiunti dall'integrazione: domini di stato della macchina e cambio di stato uniti, livello di integrazione della versione (modello, ombra, gemello digitale), gravità comune, stato della macchina = ultimo cambio di stato, Conclusione (stessa macchina, stesso istante), Origine (stessa macchina, guasto non prima dell'allarme).

**Regole di derivazione (tolte dal PDF, da riprendere nella fase 4 per i dati derivati).** L'utente ha scelto di seguire il progetto d'esempio: nel PDF solo vincoli di integrità e domini; restano nel PDF le regole che legano attributi memorizzati (stato della macchina, ore all'ultima esecuzione, quantità disponibile, data di montaggio, stato del guasto, valore reale, errore medio).
- Attività in scadenza: le ore della macchina meno le ore all'ultima esecuzione raggiungono la periodicità (in ore), oppure i giorni dall'ultimo intervento preventivo che l'ha svolta raggiungono la periodicità (in giorni).
- Componente vicino al fine vita: le ore di funzionamento superano una soglia della vita utile (da fissare, per esempio il 90%).
- Ricambio sotto scorta: quantità disponibile minore della scorta minima; da riordinare se è sotto scorta e non ha un riordino in attesa (senza data di consegna).
- Intervento aperto: non ha l'ora di fine.
- Macchina ferma: il suo stato è *in errore* (prima «ha almeno un guasto aperto», da correggere perché un guasto non blocca per forza la macchina).
- Richiesta evasa: una sua programmazione ha un intervento chiuso con esito *completato*.
- Rinvio: programmazione senza interventi seguita da un'altra; ritardo di un intervento: differenza tra la sua data e la data prevista della programmazione.
- Macchina da segnalare in un turno: lo scarto tra valore reale e valore previsto dalla simulazione dello scenario di riferimento di quel turno, sulla versione più recente, supera la soglia dell'indicatore.
- Cella libera/occupata: occupata se ha un pallet collocato. Lo Stato dell'ubicazione è quindi in parte ridondante con Collocazione (per le celle); nell'analisi delle ridondanze della fase 4 decidere se tenerlo (per lo stato *bloccata* serve comunque).
- Quantità disponibile di un ricambio (tolta dai vincoli l'08/12): la quantità prelevata non la supera; diminuisce a ogni prelievo (Utilizzo) e cresce della quantità richiesta all'arrivo di un riordino (data di consegna). Regola di aggiornamento da realizzare nella fase 4/5.
- Stato precedente di un cambio di stato (tolto dai vincoli l'08/12): coincide con lo stato nuovo del cambio di stato precedente della stessa macchina, ed è diverso dallo stato nuovo. È quindi un dato ridondante: nell'analisi delle ridondanze della fase 4 decidere se tenerlo.

## Commenti del collega della vista magazzino (08/12/2026)

Il collega ha commentato la versione su GitHub del 05/12 (vincoli con i titoli in grassetto). Decisioni:

- **Un lotto per UDC** (scelta dell'utente, dopo il dubbio del collega): Contenuto passa da UDC (1,N) – Lotto (0,N) a **UDC (1,1) – Lotto (0,N)**, con l'attributo Numero di elementi sempre sulla relazione (in fase 4 finisce nella tabella UDC insieme al lotto). Cambiati: `A_er.tex`, `integrazione_er.tex`, dizionario, frase dei requisiti A («Ogni unità contiene elementi di un solo lotto: si registrano il lotto e il numero di elementi», prima «Per ogni articolo contenuto in un'unità si registrano lotto e numero di elementi»), passo 1 dell'evoluzione di A.
  - Motivi: la frase dei requisiti e il vincolo «lotti della stessa UDC dello stesso articolo» insieme davano già un solo lotto per UDC; un lotto bloccato non ferma merce buona; una sola data di scadenza per UDC (uscite FEFO più semplici); il vincolo sull'articolo unico sparisce.
  - Lotto resta (0,N): il lotto esiste prima dell'arrivo della prima UDC e dopo l'uscita dell'ultima (stato di blocco e date restano).
  - Un lotto può stare su più UDC (un lotto di produzione riempie molti pallet; lo presuppone anche «Elementi per pallet»).
  - Limite: un contenitore di picking non si può rabboccare con un lotto nuovo prima di essere svuotato.
  - **UDC (0,1)** (scelta dell'utente, stesso giorno): con (1,1) una UDC vuota non si poteva registrare, per esempio un contenitore di picking svuotato che resta nella baia. Ora Contenuto è **UDC (0,1) – Lotto (0,N)**. Requisiti A: «Un'unità può essere vuota, altrimenti contiene elementi di un solo lotto: si registrano il lotto e il numero di elementi». Evoluzione A, passo 1: «…la partecipazione della UDC è facoltativa, perché può essere vuota».
- **Vincoli:** tolto «I lotti contenuti in una stessa UDC sono tutti dello stesso articolo» (ora lo dice la cardinalità); tolto «Stato della cella» (richiesta del collega: quasi tautologico; la ridondanza è annotata sopra fra le regole di derivazione); «Una UDC il cui lotto è bloccato non è selezionata da una missione di uscita». L'elenco passa da 39 a 37 voci.
- **Parentesi:** le «(gerarchia totale ed esclusiva)» e il «(la cella)» dei trasferimenti erano già tolti il 06/12. Riscritte in prosa le due rimaste nell'evoluzione di A: «la baia è specializzata in baia di ingresso, di uscita, di picking e di carico…» e «la relazione Servizio lega ogni corridoio al proprio traslo-elevatore». Poi, su richiesta dell'utente, tolte anche le parentesi con il nome della relazione nelle evoluzioni di B («sostituisce (Sostituzione)») e di C (Installazione, Riproduzione, Base, Coinvolgimento): ora nessuna evoluzione ha parentesi. Restano quelle di alcuni vincoli (Manutenzione, Compatibilità, Scadenza, Usura, Origine, «Contenuto e Richiesta»), non toccate.
- PDF: sempre 18 pagine.

**Vincoli ovvi tolti (08/12, scelte dell'utente).** Criterio: via le regole interne a una sola entità (positività, date ordinate, minimo/massimo); restano le regole fra entità diverse e gli elenchi di valori. L'elenco passa da 37 a 29 voci (numeri vecchi):
- tolti per intero: 2 (maggiori di 0 di A), 6 (scadenza ≥ produzione), 12 (maggiori di 0 e ≥ 0 di B, anno di installazione), 20 (quantità disponibile, regola spostata fra le regole di derivazione), 22 (riordino sotto scorta e data di consegna), 28 (minimo ≤ massimo del sensore ambientale);
- 26 (cambio di stato): il dominio degli stati precedente e nuovo è entrato nella voce 1; «diversi» e «stato precedente = stato nuovo del cambio precedente» spostati fra le regole di derivazione (ridondanza);
- accorciati: 7 (resta «in coda senza inizio, completata con fine»), 15 (via «inizio prima della fine»), 25 (via data prevista e numeri crescenti);
- 18 e 19 uniti (ore all'ultima esecuzione e ore del componente);
- 14 (preventivo con almeno un'attività o un componente) spostato subito prima della richiesta automatica;
- 21 riscritto su richiesta dell'utente («deve sostituire»): «Un ricambio prelevato da un intervento è compatibile con almeno uno dei componenti che l'intervento sostituisce (Compatibilità)». Più forte di prima (prima bastava la compatibilità con un componente delle macchine dell'intervento). Presuppone che il pezzo si prelevi nella visita in cui si monta: non è un limite, perché il deposito ricambi è nello stabilimento (scelta del 04/12), quindi un pezzo che non si monta resta nel deposito. Non serve una frase in più nei requisiti e i pezzi difettosi non si gestiscono (decisione dell'utente, per non allargare il progetto). Viti, guarnizioni e simili, che nelle distinte delle macchine hanno codice e posizione, sono componenti a tutti gli effetti; i materiali di consumo come il grasso restano fuori dallo schema (un ricambio deve essere compatibile con almeno un componente).
- non toccato: 30 (numero di versione crescente), non citato dall'utente.
- **Da rivedere:** il vecchio 4, ora 3 («La UDC selezionata da una missione di ingresso, di uscita o di trasferimento tra celle è un pallet»): non dice che un contenitore, sempre in una baia di picking (Presenza (1,1)), può essere spostato solo fra baie di picking. Proposta: «Una missione che sposta un contenitore è un trasferimento tra due baie di picking». Precisazioni dell'utente (08/12): un contenitore può essere spostato tra baie di picking; una volta pallettizzato smette di essere un contenitore e diventa un pallet. Quindi la proposta regge, Selezione resta sulla UDC e non serve una relazione contenitore–pallet (non si tiene lo storico): la UDC passa da contenitore a pallet, o il contenitore si chiude e nasce un pallet. **Risolto (08/12, risposte dell'utente):** il vincolo 3 è ora «Una missione che sposta un contenitore è un trasferimento tra due baie di picking». Più contenitori possono formare un pallet, solo se dello stesso lotto: i contenitori si chiudono e nasce un pallet nuovo, con quel lotto e il totale degli elementi. Non serve un vincolo: i contenitori non restano collegati al pallet e lo schema dà già al pallet un solo lotto. Spedizione dal picking: per scelta dell'utente un pallet passa sempre da una cella prima di uscire per evadere un ordine (lo dice già il testo: la missione di uscita porta la UDC «da una cella a una baia per evadere un ordine»). Il pallet nato al picking entra in una cella con una missione di ingresso, dalla stessa baia se è anche di ingresso (gerarchia sovrapposta) o dopo un trasferimento tra baie; poi esce con una missione di uscita, che completa l'ordine. Nessun limite: Completamento registra sempre quali pallet hanno servito l'ordine. Lo stato dell'ordine non aveva valori definiti: su scelta dell'utente (08/12) il vincolo 1 dice ora «quello dell'ordine ricevuto, rilasciato, in preparazione o evaso» (ricevuto = arrivato dal gestionale del committente; rilasciato = rilasciato dal responsabile, nessuna missione partita; in preparazione = missioni di uscita in corso; evaso = missioni completate). Scartati: con «annullato» (non nei requisiti), solo tre stati, fino a «spedito» (il carico non è un evento dello schema). Possibile regola per la fase 4: un ordine evaso ha almeno una missione di uscita completata che lo completa. Il vecchio 24, ora 18 (interventi che evadono una richiesta automatica sono preventivi): nessuna richiesta nasce da un guasto, da analizzare a parte. Oggi il guasto è registrato dal sistema (allarme di blocco del PLC), le richieste automatiche di SYSTORE sono solo per i preventivi (scadenze e usura) e lo schema non collega richiesta e guasto: il correttivo arriva da una richiesta del committente o dell'analista, oppure senza richiesta (Evasione è facoltativa per l'intervento). Possibili strade: richiesta automatica anche per i guasti (relazione con Guasto, e il vincolo cambia); oppure guasto collegato facoltativamente alla richiesta del committente; oppure lasciare così e scriverlo nei requisiti. Da decidere con il collega della vista tecnico. **Deciso dall'utente l'08/12:** vedi «Richiesta per guasto», in fondo.

**Part-of della vista analista (08/12, richiesta dell'utente: «assolutamente da tenere»).** Con il riordino del 06/12 il passo 7 dell'evoluzione di C era stato accorciato e non spiegava più bene perché il part-of evidenziato nei requisiti (versione composta dalle repliche) non compare nello schema E-R. Il passo ora riprende la motivazione della versione lunga e la lega in modo esplicito al part-of: una calibrazione cambia solo alcune repliche, una replica serve a più versioni, quindi non è identificata dalla versione e la composizione diventa la relazione molti a molti Struttura. Nei tagli futuri questa spiegazione non va tolta.

## Richiesta per guasto e guasti solo da allarme (08/12/2026)

Decisioni dell'utente, partite dal vecchio vincolo 18 (nessuna richiesta nasceva da un guasto):
- **Analista:** se una macchina è fuori soglia, la vede evidenziata nei suoi controlli. Poi decide se ricalibrare il gemello o segnalare la discrepanza al committente, che, se vuole, chiede lui l'intervento. L'analista non apre più richieste di assistenza. Testo di C cambiato in apertura e nel paragrafo Indicatori: la soglia dice quando la macchina viene «evidenziata», non più «segnalata».
- **Richiesta per guasto:** è il nuovo sottotipo della Richiesta di assistenza, al posto di Richiesta dell'analista, che è stata tolta insieme a Rilevazione. SYSTORE la invia in automatico per ogni guasto che registra. Ogni guasto ha la sua richiesta, anche quando si risolve spegnendo e riaccendendo la macchina, senza tecnico. Per questo la relazione **Notifica** è Richiesta per guasto (1,1) – Guasto (1,1). Una richiesta del genere può anche non essere evasa da nessun intervento.
- **Guasto solo da allarme** (risposta al questionario): ogni guasto nasce da un allarme del PLC, quindi Origine è Guasto (1,1) – Allarme (0,1). Se il tecnico trova un problema senza allarme, non è un guasto: lo risolve un correttivo senza guasti (Risoluzione resta facoltativa). Dall'integrazione è stata tolta la frase «un guasto può essere individuato da un tecnico».
- Vincoli: il 18 dice ora che chi evade una richiesta automatica è preventivo e chi evade una richiesta per guasto è correttivo e risolve quel guasto. Le richieste del committente sono invariate. Il 29 dice ora: «Ogni guasto nasce da un allarme della stessa macchina (Origine) e non lo precede».
- Dizionario: Richiesta automatica diventa «…per la manutenzione preventiva», perché anche la richiesta per guasto è generata da SYSTORE. Aggiunte le voci Richiesta per guasto e Notifica; Origine ha ora Guasto (1,1).
- Nomi controllati prima di introdurli: «Notifica» e «Richiesta per guasto» non comparivano altrove. In A esiste la relazione «Richiesta» (Ordine–Articolo), che è un'altra cosa.
- **Disegno di B:** Guasto e le richieste stanno in regioni separate dal ciclo Macchina–Segnalazione–Guasto–Risoluzione–Correttivo–Intervento–Manutenzione, quindi serve almeno un incrocio. In alto ora c'è Richiesta per guasto, al centro Richiesta del committente; Riferimento è passato dove stava Rilevazione, collegato dal lato destro. Notifica, a (11.9,15.0), parte dal lato sud di Guasto, sale tra Segnalazione e Manutenzione e scavalca quest'ultima con un archetto. Manutenzione è scesa a y=9.55 per lasciare spazio.
- **Disegno integrato:** stesso ragionamento, con un archetto su Manutenzione vicino alla barra. Richiesta per guasto è in basso nella colonna delle richieste, al centro il committente; Notifica sta sotto di lei, dove prima c'era Riferimento, e Riferimento è passato dove stava Rilevazione. Il collegamento parte dal lato nord di Guasto. Per lasciargli spazio sono stati fatti tre spostamenti:
  - gli attributi del correttivo passano sopra, come nella figura di B;
  - correttivo e Risoluzione salgono a y=8.9;
  - Manutenzione va a (11.5,8.4), collegata a int.south+(-2.4,0).
- Da segnalare al collega della vista tecnico: la sua vista cambia (requisiti, schema, passo 9 dell'evoluzione).
- Vincolo aggiunto su scelta dell'utente: «L'istante di ricezione di una richiesta per guasto non precede l'istante del suo guasto (Notifica)». Va tenuto per il criterio dell'08/12, perché lega due entità diverse. È stato unito in testa al vincolo 19, che ora segue la catena delle date: guasto, ricezione, decisione, interventi. Le voci restano 29.

**Controllo prima della consegna della fase 3 (08/12/2026).**
- **Confronto con uno script fra la figura integrata e il dizionario:** stesse 58 entità e 57 relazioni, con le stesse cardinalità (anche verso Macchina e fra viste diverse) e gli stessi attributi. Anche i nomi citati nelle evoluzioni, nell'integrazione e nei vincoli esistono negli schemi.
- **Corretti su scelta dell'utente:**
  - *Requisiti B, Guasti:* «si ferma per un errore… allarme di blocco» contraddiceva l'integrazione («un guasto non blocca per forza la macchina») e la gravità avviso/anomalia del vincolo 26. Ora dice: «Quando una macchina ha un malfunzionamento, che può fermarla o solo ridurne le prestazioni, il PLC invia un allarme che il sistema registra come guasto…».
  - *Integrazione, punto 5:* dall'08/12 Origine è (1,1), quindi Segnalazione si ricava da Origine → Allarme → Generazione → Macchina. Ora è elencata fra le ridondanze mantenute, perché fa parte dell'identificatore del guasto. Il vincolo 29 («della stessa macchina») tiene coerente il ciclo.
- **Restano aperti** (non sono errori dello schema):
  - le risposte del collega della vista tecnico: («Numero di assi» dell'LGV risolto, vedi sotto) portata, velocità e cicli; il motivo di Riferimento; «Codice di posizione»; gli attributi facoltativi dell'intervento; la frase sui ricambi; la gravità del guasto, perché lui aveva «confermato il valore» e nel PDF c'è la scala comune;
  - la gravità del guasto: se coincide sempre con quella del suo allarme è un doppione, come il codice di errore;
  - l'approvazione del collega sulla richiesta per guasto;
  - il commit e il push dei sei file nuovi (`A_er`, `B_er`, `C_er`, `integrazione_er`, `dizionario`, `vincoli`);
  - il PDF di consegna della fase 3, con il nome da dare.
- **Risolto (08/12, risposta del collega della vista tecnico):** «Gli LGV hanno un numero di stazioni». L'attributo «Numero di assi» diventa **Numero di stazioni** in:
  - requisiti B («degli LGV l'area di lavoro e il numero di stazioni»);
  - figura B;
  - figura integrata, dove i due attributi dell'LGV sono stati scambiati perché l'etichetta più lunga non tocchi la linea della gerarchia;
  - dizionario.

  Nessun conflitto di nome: «stazioni» compare solo nell'Introduzione, come «stazioni di picking». Resta un numero, non una relazione: le stazioni non sono entità dello schema. Se fossero baie del magazzino servirebbe una relazione LGV–Baia, ma in uno stabilimento di bevande le stazioni di un LGV sono di solito a fine linea di produzione, fuori dal magazzino. Il significato esatto (stazioni servite o posti di carico sul veicolo) non è chiarito; il testo usa le parole del collega.

**Risposte del collega della vista tecnico ai sei punti (08/12/2026, sera).** Chiudono i punti «restano aperti» sopra. Commit e push fatti l'08/12 (e305680); PDF di consegna salvato in `Versioni Consegnate/Fase3_CopperGolem_SystemLogistics.pdf` (18 pagine, copia di build/main.pdf). Il collega ha approvato anche le modifiche sulla richiesta per guasto (08/12, riferito dall'utente), compreso che ogni guasto generi una richiesta anche quando basta riavviare la macchina.
1. *Portata, velocità e cicli della macchina:* restano tutti e tre.
2. *Referente* della richiesta del committente: tolto da requisiti, figura B, figura integrata e dizionario. Non c'era nei requisiti delle fasi 1-2, quindi il collega aveva ragione. Riferimento resta, con le macchine interessate «se indicate».
3. *Codice del componente:* l'attributo si chiama **Codice** (non più «Codice di posizione»); che indichi il posto del pezzo nella macchina è spiegato nel testo, come chiesto dal collega («nel testo, non nei vincoli o note»):
   - requisiti B: «Ogni componente è individuato nella macchina da un codice che ne indica il posto: due pezzi identici della stessa macchina, come due cuscinetti, hanno quindi codici diversi»;
   - evoluzione B, passo 2.
4. *Intervento:* «si fa tutto a fine visita». Ora di fine ed esito diventano obbligatori (tolto (0,1) in figura B, integrata e dizionario); requisiti B: «Al termine di ogni visita… registra un intervento… anche nel caso in cui il lavoro non sia terminato»; evoluzione B, passo 5. **Causa e durata del fermo del correttivo restano (0,1)**, confermato dall'utente: un guasto può richiedere più visite e si registrano solo a lavoro completato (evoluzione B, passo 6). Il vincolo 12 unisce i vecchi 12 e 13: «Un intervento correttivo con esito completato ha causa e durata del fermo, e i guasti che risolve passano allo stato risolto».
5. *Ricambi:* tolto ogni discorso su chi possiede o riordina il magazzino. Requisiti B: «Il committente tiene nel proprio stabilimento un deposito di ricambi, così i piccoli interventi e la manutenzione si fanno subito…». Si usa **deposito** e non «magazzino», per non confonderlo con il magazzino automatico della vista A.
6. *Gravità:* divisa. Allarme: avviso, anomalia o blocco (come nella vista C); guasto: intero da 1 a 10. Vincolo 25. Così la gravità del guasto non è un doppione di quella dell'allarme (dubbio sopra risolto).

**Rinumerazione dei vincoli:** con l'unione del 12 e del 13 i vincoli sono 28. I vecchi 18, 19, 26, 29 sono ora 17, 18, 25, 28. Il messaggio mandato al collega citava i numeri vecchi.

**Controllo dopo le modifiche:** 18 pagine, nessun errore né Overfull; gli script di confronto fra figura integrata, dizionario e testi non trovano differenze; figure B e integrata controllate a vista.

## Revisione finale prima della consegna della fase 3 (08/12/2026)
Rilettura completa del documento, più due revisori indipendenti (uno sui testi, uno sugli schemi). Ogni segnalazione è stata verificata prima di proporla; l'utente ha approvato tutte le proposte con un questionario.

**Schemi (figure 4-7 e dizionario):**
- *Tratti creati con la missione:* Istante di inizio del Tratto ora è (0,1), mentre Svolgimento resta Missione (1,N). Prima una missione in coda non poteva esistere: doveva avere almeno un tratto, e ogni tratto aveva l'istante di inizio obbligatorio. Così si possono anche vedere le missioni in coda di ogni macchina (OA6). Al passo 7 del magazzino è stato aggiunto «I tratti nascono con la missione, quindi anche i loro istanti sono facoltativi».
- *Evento identificato da Macchina + Numero progressivo:* l'istante resta un attributo. Prima un allarme e il cambio di stato che provoca, arrivati nello stesso istante, avrebbero avuto la stessa chiave. I sottotipi ereditano «Macchina, Numero (Evento)». Guasto resta identificato da Macchina + Istante. Il motivo è spiegato al passo 3 dell'analista. **Superato la sera stessa:** la chiave è ora Macchina + Istante + Numero (vedi «Frasi "non presente nei requisiti"», in fondo).
- *Diventano (0,1):*
  - Errore medio della versione: si calcola dopo la calibrazione, dalle simulazioni (passo 6 dell'analista);
  - Esito del controllo delle missioni di ingresso e di uscita: manca finché la missione è in coda (passo 5 del magazzino);
  - Valore della condizione: per esempio il fermo di una macchina non ne ha (passo 9 dell'analista).
- *Ritocchi grafici:*
  - figura integrata: il (0,N) di Compatibilità, prima sopra la linea di Scadenza, ora ha pos=0.25;
  - figura del tecnico: Sostituzione esce da com.south+(-0.6,0), con l'archetto spostato a 21.4/9.8, così non sembra più un'unica linea con Composizione che attraversa Componente;
  - figura del tecnico: il pallino dell'identificatore di Attività del piano è più corto, lontano da Composizione.

**Testi:**
- indice: la bibliografia risultava a p. 16 ma è a p. 17. Ora la voce dell'indice è aggiunta dentro `\bibsection`, senza salto pagina;
- glossario del tecnico: i sinonimi di Guasto passano da «Allarme, Errore» a «Malfunzionamento»;
- passo 6 del tecnico: «tutti questi collegamenti sono facoltativi…», con l'esempio del preventivo ripristinato dalla versione prima dei tagli;
- passo 3 dell'analista: «la macchina conclude solo un tratto della missione, non la missione intera»;
- passo 7 del tecnico: «pezzo del deposito», non «articolo»;
- introduzione della sezione 3: «una relazione reificata lascia il suo nome a uno dei collegamenti della nuova entità»;
- requisiti del magazzino: le baie «hanno uno o più compiti… ingresso, uscita, picking o carico», coerente con la gerarchia (t,s);
- requisiti dell'analista: citazione di Kritzinger et al. 2018 per i livelli di integrazione (ora la bibliografia ha 3 voci);
- refusi: «non è detto che serva», «chiede un intervento» (tolto «lui»), «non tutti gli allarmi sono guasti»;
- dizionario:
  - Intervento preventivo: «svolge attività del piano o sostituisce componenti vicini al fine vita»;
  - Scenario ipotetico: «Scenario che modifica le condizioni di uno scenario di riferimento»;
  - Guasto: tolto «da risolvere»;
  - LGV: «Veicolo laser comandato».

**Vincoli:**
- frase iniziale: «quelli che riguardano una sola vista valgono anche nel suo schema». I vincoli 25-28 non si possono enunciare in una sola vista;
- 5: aggiunti i tratti e l'esito del controllo;
- 8: vale solo per le missioni di uscita in coda o in esecuzione;
- 18: gli interventi che evadono una programmazione si svolgono nella data prevista;
- 26: lo stato precedente di un cambio di stato è lo stato nuovo del cambio precedente.

**Segnalazioni scartate**, perché contraddicono scelte già prese o riguardano altre fasi:
- rinominare Richiesta automatica: deciso l'08/12;
- ridondanze come la data di scadenza del lotto, il valore reale e l'errore medio: si trattano nella fase 4;
- stato «occupata» della cella: tolto su indicazione del collega del magazzino;
- posizione dei pallet nelle baie;
- omonimi «Richiesta» e «Numero d'ordine»;
- sinonimo «Ipotesi» nel glossario dell'analista: il testo della fase 2 non è cambiato;
- correzioni di italiano nei testi delle fasi 1-2 dei colleghi (introduzione, requisiti del magazzino);
- corsivi dei sottotipi nei passi del magazzino;
- vincoli opzionali: 24 «se e solo se», elementi per pallet, valori dell'esito del controllo.

Il PDF di consegna (`Versioni Consegnate/Fase3_CopperGolem_SystemLogistics.pdf`) è stato aggiornato: ha 18 pagine e la data dell'8 dicembre (\today).

## Frasi «non presente nei requisiti» (08/12/2026, sera)
L'utente ha chiesto di eliminare dal PDF le tre frasi «non presente nei requisiti», aggiungendo il dato ai requisiti invece di togliere il costrutto dallo schema.
- **Nome del sensore di macchina** (requisiti dell'analista, «Sensori e misure»): «Un sensore di macchina ha anche il nome del punto di misura, come "motore di sollevamento", diverso per ogni sensore della stessa macchina». Il passo 1 dell'analista ha perso solo l'inciso; schema invariato.
- **Evento** (requisiti dell'analista, «Eventi»): «Più eventi della stessa macchina possono avere lo stesso istante, come un allarme e il cambio di stato che provoca, e un numero progressivo li distingue». Su scelta dell'utente la chiave è **Istante + Numero + Generazione (1,1)**: il numero riparte a ogni istante, altrimenti Macchina + Numero basterebbe già e la chiave non sarebbe minima. Il passo 3 dice «identificato dalla macchina, dall'istante e dal Numero progressivo, che distingue gli eventi comunicati nello stesso istante». Nello schema dell'analista Istante è passato dal lato di Numero (scaletta: Istante 0.95, Numero 0.55), così la linea dell'identificatore taglia Istante, Numero e Generazione e finisce col pallino oltre il collegamento (1,1). Nello schema integrato la linea parte più a sinistra e taglia anche Istante. Dizionario: «Macchina, Istante, Numero» per Evento, con «(Evento)» per i tre sottotipi.
  - Scartato: supporre che due eventi non abbiano mai lo stesso istante. Il PLC lavora a cicli di pochi millisecondi e gli eventi che hanno una sola causa (allarme di blocco e passaggio a «in errore», fine tratto e passaggio a «in attesa», più allarmi da un arresto di emergenza) di solito hanno lo stesso istante.
  - Rischio residuo, lasciato così: Guasto resta Macchina + Istante; due allarmi simultanei della stessa macchina che diventano entrambi guasti avrebbero la stessa chiave.
- **Ore all'ultima esecuzione** (requisiti del tecnico, «Componenti»): «Di ogni attività si registrano anche le ore della macchina all'ultima esecuzione, per sapere quando scadono quelle con periodicità in ore». È necessario e non derivabile: della macchina si conosce solo il contatore attuale, e dagli interventi si ricava solo la data dell'ultima esecuzione. Dal passo 3 del tecnico è stata tolta tutta la frase, che ora ripeterebbe i requisiti. Il testo è del collega della vista tecnico: da avvisare.
- Restano senza frase, perché sono identificatori aggiunti in progettazione dove non c'è una chiave naturale: numero dell'attività del piano, della replica, della simulazione, della condizione e della programmazione, codice dello scenario.

Dopo le modifiche: 18 pagine, nessun errore; nei requisiti le pagine iniziano e finiscono come prima; il dizionario va a capo su una riga in più e il vincolo 2 passa a pagina 16 (PDF 17). PDF di consegna aggiornato.
- **Macchina identificata dalla matricola anche nella vista dell'analista** (richiesta dell'utente, stessa sera): nello schema dell'analista «Codice» è diventato «Matricola». Il pallino è stato spostato di 0.35 verso il basso perché l'etichetta più lunga toccava il collegamento con Stima. Nell'integrazione, al punto 1, è stato tolto «(nella vista analista prestazioni era il codice)». I requisiti dell'analista non citavano un codice della macchina, quindi il testo non cambia.
- **Tolta la sottoentità Baia di carico** (decisione dell'utente e del collega del magazzino, stessa sera): era troppo vicina alla baia di uscita e il testo non spiegava la differenza.
  - Requisiti del magazzino: compiti delle baie «ingresso, uscita o picking», più «Nelle baie di uscita arrivano le UDC prelevate dalle celle e si caricano gli ordini sui camion»; l'ordine arriva con la «baia di uscita».
  - Caricamento ora è Ordine (1,1) – Baia di uscita (0,N). Negli schemi del magazzino e integrato Caricamento era già allineato con Baia di uscita, quindi il collegamento è dritto. Picking e ingresso sono saliti di un posto (y 0.8 e -0.4); la gerarchia resta (t,s).
  - Passi 2 e 9 del magazzino e dizionario aggiornati (riga Baia di carico tolta; Baia di uscita «…e si caricano gli ordini»).
  - Nuovo ciclo Ordine – Completamento – Missione di uscita – Consegna – Baia di uscita – Caricamento: il vincolo 7 ora dice «Le missioni di uscita che completano un ordine arrivano nella sua baia di uscita (Consegna, Caricamento) e portano UDC con lotti degli articoli che l'ordine richiede». Consegna diventa ricavabile da Completamento e Caricamento: ridondanza da valutare nella fase 4.
  - Scartato: togliere anche Consegna. Non servirebbe il vincolo, ma la missione di uscita resterebbe l'unica senza relazione di destinazione, mentre i requisiti danno a ogni missione un'origine e una destinazione.
  - Impaginazione: sempre 18 pagine; il vincolo 7 va su due righe e i vincoli 27-28 passano sulla pagina della bibliografia (PDF 18), che prima aveva solo la bibliografia.
- **Bibliografia: tolta la citazione di Kritzinger** (scelta dell'utente, stessa sera): gli studenti non l'avrebbero consultata davvero e faceva sembrare il lavoro scritto dall'AI. Per un momento era stata tolta anche Atzeni et al., ma l'utente l'ha rimessa: c'era già nel PDF consegnato per le fasi 1-2. Ora la bibliografia ha due voci: [1] Atzeni (legenda dei requisiti), [2] sito di System Logistics (introduzione). La voce di Kritzinger resta in `ref.bib`, ma non è citata.

## Volumi scelti dal gruppo e controlli nuovi della mappa (10/12/2026)
Il gruppo ha scelto i valori nel foglio condiviso (25 macchine, un anno di storico). Le celle nere della colonna «Valore scelto» sono quelle forzate da altri valori: uguaglianze dei lati (1,1), somme e resti delle gerarchie, numero di macchine. Coincidono con i concetti che la mappa calcola da sola.
- **UDC: codice nuovo per ogni pallet** (scelta dell'utente, questionario del 10/12): ogni pallet della produzione ha un codice nuovo, entra una volta ed esce una volta. Quindi Pallet = Collocazione + Missione di uscita (registrati = ancora nelle celle + usciti), e l'ipotesi H14 (pallet per missione di ingresso) è stata tolta.
  - Scartato: pallet riutilizzati. 12.000 pallet con 400.000 ingressi l'anno vorrebbero dire 33 ingressi per pallet; la UDC ricorda solo il lotto attuale, quindi da una missione passata non si risalirebbe al lotto spostato.
- **Controlli aggiunti alla mappa** (prima c'erano cardinalità, coppie distinte, gerarchie, identificatori di Valore reale e Valore previsto, vincoli 15, 16, 19 e 21):
  - bilancio delle celle: ogni missione di ingresso porta un pallet in una cella, ogni missione di uscita lo toglie e una cella ha al più un pallet. I pallet nelle celle all'inizio dello storico (collocati − entrati + usciti) sono fra 0 e il numero di celle. Si trascurano le missioni annullate;
  - codice nuovo per ogni pallet: Pallet ≥ Collocazione + Missione di uscita, Pallet ≤ Missione di ingresso + Cella;
  - identificatori con un istante, con istanti al millisecondo (il PLC lavora a cicli di pochi millisecondi): Misura ≤ 86.400.000 × sensori × giorni, Guasto ≤ 86.400.000 × macchine × giorni. Una misura al secondo per sensore (foglio POCCI) è la media stimata dal gruppo, grossolana, non un massimo (utente, 10/12). Il primo tetto, con istanti al secondo, dava errore su 7·10⁹ misure ed è stato tolto;
  - vincolo 14: Utilizzo ≤ Sostituzione × Ricambio (si prelevano ricambi solo negli interventi con una sostituzione);
  - H10 e H11 ora hanno tipico 0,45 entrambe (prima 0,5 e 0,4), perché il bilancio vuole ingressi ≈ uscite;
  - H51 (misure per sensore al giorno) ha tipico 86.400, una al secondo come la stima del gruppo, e massimo 172.800 (prima 96, 1.440, 8.640).
- **Controllati, senza limiti sui conteggi:**
  - vincoli 2, 3, 10, 17, 22, 24;
  - vincolo 7: Missione di uscita ≥ Richiesta vale solo per gli ordini evasi, quindi è una plausibilità;
  - Tratto ≥ missioni è già nella cardinalità di Svolgimento;
  - Evento ha il Numero nell'identificatore, quindi nessun tetto per istante.
- **Esito con i valori del 10/12:**
  - ERRORE:
    - bilancio delle celle: ingressi 400.000, uscite 300.000, quindi 100.000 pallet in più con 5.000 celle;
    - Pallet 12.000 < 304.500.
  - Misura 7·10⁹ va bene: è sotto il tetto al millisecondo ed è nell'intervallo plausibile.
  - Proposte al gruppo:
    - ingressi = uscite = 350.000;
    - Pallet vuoto, diventa 354.500.
- **File:**
  - `Carico_applicativo/mappa_volumi_10_12_nuovi_controlli.xlsx` è la mappa da importare in Sheets;
  - `aggiorna_mappa.py` ricopia il lavoro del gruppo su una mappa rigenerata;
  - `genera_schema_volumi.py` scrive `schema_volumi/schema_volumi.pdf`, lo schema integrato con i volumi al posto dei nomi. È un documento di lavoro, non va nel PDF.
- **Ipotesi ricalibrate (10/12, su richiesta dell'utente).** Dei 14 valori del gruppo fuori dal plausibile, 12 erano colpa delle ipotesi, pensate per un impianto di 150 macchine con le stime delle note del 06/11:
  - H01 e H02 (quote di traslo-elevatori e LGV): in un impianto piccolo le quote sono più alte. Ora 0,03–0,12–0,30 e 0–0,10–0,25; 5 traslo-elevatori e 4 LGV su 25 macchine vanno bene, e con loro i 16 trasportatori;
  - H27 (tecnici): il minimo dava meno di un tecnico. Ora 0,04–0,12–0,30 per macchina;
  - H28 (codici di ricambio): le macchine uguali condividono i codici. Ora 1–3–8 per macchina;
  - H34 (interventi): un intervento è una visita dei tecnici di System Logistics, e 0,08 al giorno per macchina voleva dire due visite al giorno. Ora 0,002–0,008–0,03;
  - H35 (quota di correttivi): con un buon piano i correttivi sul posto possono essere la minoranza, perché molti guasti si risolvono con un riavvio o a distanza. Ora 0,1–0,4–0,8;
  - H31 e H32 (richieste del committente e automatiche): ora 0,0002–0,002–0,01 e 0,002–0,008–0,03 al giorno per macchina;
  - H24, H25, H26 (attività del piano): il minimo ora vale anche per un piano che raggruppa i controlli in poche visite periodiche (2, 1, 2 per tipo di macchina);
  - H42: Riordino ora si calcola da Utilizzo (riordini per prelievo 0,1–0,5–1,5), perché si riordina per ripristinare la scorta dopo i prelievi. Il gruppo ha 2 riordini per 5 prelievi;
  - H30 (guasti): 0,005–0,03–0,1 al giorno per macchina, circa uno al mese. La stima del 06/11 (0,2) faceva 5 richieste al giorno a System Logistics con 25 macchine.
- **Restano fuori dal plausibile, per valori del gruppo da rivedere:**
  - Guasto 6: uno ogni 4 anni per macchina, con 10.000 allarmi; ogni guasto finirebbe in un correttivo, mentre i requisiti dicono che spesso basta un riavvio;
  - Attuazione 10: con 50 attività nel piano, 22 scadenze in richieste automatiche e 25 preventivi, le attività svolte in un anno dovrebbero essere almeno quante le scadenze.
  - Nota per il gruppo: Sostituzione non è scelta (16 tipico) mentre Utilizzo è 5. Se si abbassa Sostituzione verso i prelievi, il vincolo 15 (preventivi ≤ Attuazione + Sostituzione) vuole più attuazioni.
- Scenario di prova `colloc25k` diventato `colloc60k`, perché con le quote nuove la mappa di base ha 45.000 celle.

## Operazioni scelte dal gruppo (10/12/2026)
- Prima versione del gruppo: 21 operazioni, 7 per vista. Due problemi segnalati all'utente:
  - mancava A11 (conclusione di una missione), l'unica che aggiorna stato della cella, della missione e dell'ordine: senza, quelle ridondanze avevano solo letture e sarebbero sembrate gratis;
  - l'errore medio della versione aveva la scrittura (C10) ma nessuna lettura.
- Il gruppo ha aggiunto A11 e C11: ora sono 23 (A01, A04, A07, A09, A11, A13, A14, A15; B02, B03, B06, B07, B08, B09, B10; C01, C02, C03, C04, C06, C07, C10, C11) e ogni ridondanza che si aggiorna ha almeno una lettura e una scrittura.
- Proposta lasciata al gruppo: togliere A15 (occupazione del magazzino), che non aggiunge scelte coperte (R08 e G02 sono già in A01, A04, A09, A11) e non ha una frase nei requisiti. B06 e C06 restano: sono le uniche letture di tutti i tipi di richiesta e di evento insieme.
- Mancano le frasi dei requisiti per A07, A15, B06 e C11 (criterio 4 del file).
- Frequenze ricalcolate dalla mappa del 10/12 (`operazioni_candidate_10_12.xlsx`, cambiate solo le colonne Frequenza, Al giorno, Si ricava da e una frase del Leggimi). Le stime di B06 e B09 passano da 10 e 20 al giorno a circa una al giorno, perché con 34 richieste e 31 interventi l'anno quelle delle note del 06/11 erano troppo alte. Le frequenze di A01 e degli altri concetti del magazzino cambieranno ancora quando il gruppo correggerà ingressi e uscite nella mappa.

## Valutazione delle scelte di ristrutturazione (11/12/2026)
- **Richiesta dell'utente:**
  - valutare le 27 scelte (R01–R12, G01–G10, P01–P02, K01–K03) con volumi legali e plausibili;
  - cambiare i valori solo dentro la valutazione, senza toccare la mappa del gruppo;
  - formato scelto: un PDF di lavoro rigenerabile. La sezione del progetto si scrive dopo le decisioni del gruppo.
- **Script:** `Carico_applicativo/genera_valutazione.py <mappa calcolata> <operazioni>` scrive `Carico_applicativo/valutazione/valutazione_scelte.pdf` (19 pagine).
  - Legge le operazioni scelte dalla colonna «Scelta finale».
  - Ricalcola i volumi con `verifica_mappa.modello_python` e si ferma se un esito non è OK.
  - I numeri dei vincoli citati nel testo si cercano in `viste/vincoli.tex`, quindi restano giusti se l'elenco cambia.
- **Correzioni dei volumi.** Valgono solo nella valutazione e solo per i concetti con ERRORE; spariscono quando il gruppo corregge la mappa:
  - ingressi 400.000 e uscite 300.000 → 350.000 tutti e due (bilancio delle celle);
  - Pallet 12.000 → calcolato, 354.500 (codice nuovo per ogni pallet).
- **Valori fuori dal plausibile: restano quelli del gruppo (11/12 sera).**
  - La prima versione correggeva anche Guasto (6 → 274), Attuazione (10 → 75) e Programmazione (10 → 31).
  - Un collega ha chiesto di ignorare i «consigli» della mappa: gli intervalli plausibili sono fatti male e risentono ancora delle note del 06/11.
  - Ora lo script corregge solo gli ERRORE, cioè i valori che violano i vincoli dello schema, e non segnala più i valori fuori dal plausibile.
  - Le proposte non cambiano. Cambiano solo i costi legati a guasti e richieste: Segnalazione (R04) 0,3 accessi al giorno con il dato e 1.200 senza; Richiesta di assistenza (G07) 34 con una tabella.
  - Il motivo di R06 non cita più un numero di guasti senza intervento: con 6 guasti sarebbe stato 0.
- **Mappa senza note del 06/11 né esito «fuori dal plausibile» (11/12, su richiesta dell'utente).**
  - `genera_mappa.py`: tolte le colonne «Note del 06/11 (un anno)» e «Note nel plausibile?» con i loro commenti, e i valori delle note dai concetti. L'esito è solo OK o ERRORE. Le colonne interne nascoste passano da U-V a S-T.
  - Leggimi: gli intervalli plausibili sono solo indicazioni; il tipico dà un valore ai concetti lasciati vuoti.
  - Parametri: il numero di macchine parte da 25 (scelta del gruppo del 10/12), non più da 150.
  - Allineati `verifica_mappa.py`, `genera_schema_volumi.py` (niente più giallo) e `genera_valutazione.py`. Quest'ultimo ora si ferma se una formula del gruppo nella colonna «Valore scelto» non ha il valore calcolato: altrimenti la prenderebbe per una cella vuota e userebbe il tipico.
  - Le motivazioni della scheda Ipotesi citano ancora le note del 06/11 come origine degli intervalli: non giudicano più nulla, quindi sono rimaste.
  - Nuova mappa da importare in Sheets: `Carico_applicativo/mappa_volumi_11_12.xlsx`. Contiene il lavoro del gruppo del 10/12, ripassato con `aggiorna_mappa.py`, ed è ricalcolata con Excel.
  - Controllo con `verifica_mappa.py controlla`: 0 differenze. Volumi identici al 10/12. Guasto e Attuazione ora OK; restano 9 ERRORE (pallet, ingressi e uscite). Valutazione con gli stessi totali.
- **Valori nuovi del gruppo (11/12, download di Sheets).**
  - Cambiati solo tre valori: Missione 800.000 → 700.000, Missione di ingresso 400.000 → 350.000, Missione di uscita 300.000 → 350.000. Il resto del file è uguale a quello del 10/12.
  - Ripassati con `aggiorna_mappa.py` sulla mappa senza note del 06/11. Ricalcolata con Excel in `Carico_applicativo/mappa_volumi_11_12.xlsx`, che sostituisce la versione precedente; verifica: 0 differenze.
  - Bilancio delle celle a posto. Restano 4 ERRORE:
    - Pallet 12.000: deve essere almeno 354.500, oppure va lasciato vuoto (la mappa lo calcola);
    - Missione 700.000 = solo ingressi + uscite: lascia 0 missioni di trasferimento contro 60.000 + 40.000 trasferimenti scelti. Va portata a 800.000, oppure vanno tolti i trasferimenti. L'errore compare su Trasferimento tra celle, Origine cella e Destinazione cella.
  - `genera_valutazione.py`: nuova correzione di tipo «somma». Una voce può essere attivata dall'errore di un concetto calcolato da lei; nel PDF compare come «errore a valle». Missione = somma dei quattro tipi = 800.000. Totali identici a prima.
  - Le frequenze «Al giorno» di `operazioni_candidate_10_12.xlsx` vengono ancora dai volumi del 10/12, per esempio A01 da 400.000 ingressi. La valutazione le ricalcola da sé.
- **Convenzioni di conteggio**, scritte anche nel PDF:
  - accesso diretto dall'identificatore; da un'occorrenza si raggiungono quelle collegate con un accesso alla relazione e uno all'entità;
  - una selezione su un attributo, anche su un intervallo di tempo, legge solo le occorrenze che la soddisfano;
  - conteggi, somme, l'ultima occorrenza e la presenza di una relazione leggono tutte le occorrenze collegate, perché non si suppongono indici né ordinamenti;
  - una sottoentità si conta con il padre;
  - le tabelle riportano solo gli accessi che cambiano; le operazioni non scelte sono in grigio e restano fuori dai totali.
- **Attenzione alle convenzioni:** con un accesso ordinato per istante (un indice) l'ultimo cambio di stato costerebbe pochi accessi, e R01 e R02 cambierebbero esito. La convenzione segue il libro, che per gli aggregati conta tutte le occorrenze collegate (Residenza nell'esempio di 8.3.1, Afferenza in TurtleBox).
- **Ipotesi aggiunte:**
  - un sensore di energia per macchina;
  - C07 confronta una settimana (21 turni);
  - 10 tratti aperti per macchina;
  - 2 guasti aperti;
  - lotti in scadenza = lotti di 30 giorni.
- **Proposte, da decidere nel gruppo:**
  - si tengono R01, R02, R03, R04, R05, R07, R08, R11 e R12 (valori reali ed errore medio);
  - R06 non è una ridondanza: un guasto si chiude anche con un riavvio, senza intervento (B04);
  - si tolgono R09 (stato dell'ordine: circa 23.000 accessi al giorno con il dato, 96 senza) e R10 (Consegna: nessuna operazione scelta la legge);
  - R08 va deciso con P02: se Collocazione diventa la colonna «pallet collocato» della cella, lo stato può valere solo libera o bloccata;
  - gerarchie: confermate le proposte di partenza. G09 Evento passa a tre tabelle: stessi costi di una sola, niente valori nulli, chiavi esterne verso il tipo giusto;
  - P01: niente partizionamento, perché A14 e B07 raddoppierebbero le letture;
  - P02, dove va la chiave esterna:
    - Servizio nel corridoio, Notifica nel guasto, Riproduzione nello scenario;
    - Conclusione nel fine tratto, Collocazione nella cella;
    - Origine nel guasto: riusa la macchina della chiave, quindi il vincolo 28 diventa una chiave esterna;
  - K01 e K03: identificatori naturali; K02: un codice per la Simulazione; Cella e Sensore di macchina: il codice.
- **D2:** proposta nuova R01 (si tiene) + R09 (si toglie), due casi opposti, con le tavole complete in appendice. R05 con questi volumi dà 0,04 contro 9 accessi al giorno.

## Mappa corretta dal gruppo e operazioni aggiunte (11/12/2026)
- **Mappa:** il gruppo ha corretto Pallet (12.000 → 354.500) e Missione (700.000 → 800.000). File `Carico_applicativo/mappa_volumi_11_12_ok.xlsx`, scaricato da Sheets.
  - `verifica_mappa.py controlla`: 114 concetti OK, 0 differenze fra Sheets e il modello Python.
  - La valutazione non applica più correzioni. I testi su correzioni e mappa del gruppo compaiono solo quando servono.
- **Scelte senza un confronto vero.** Con le 23 operazioni scelte:
  - nessuna leggeva lo stato dell'ordine (R09): A10, l'avanzamento di un ordine, legge comunque le missioni;
  - nessuna leggeva Consegna (R10);
  - nessuna distingueva le opzioni della gerarchia Baia (G03).
- **Scelte dell'utente** (questionario dell'11/12), contro il mio consiglio per R10 e G03:
  - nuova A19 «Elencare gli ordini da rilasciare», requisito «rilascia gli ordini di spedizione» e lo stato dell'ordine;
  - nuova A20 «Visualizzare le UDC in arrivo a una baia di uscita», requisito «Nelle baie di uscita arrivano le UDC prelevate dalle celle e si caricano gli ordini sui camion»;
  - A05 «Visualizzare il contenuto di un'ubicazione» diventa scelta.
  - Le due nuove sono in `genera_operazioni.py`. Frequenza: Ordine al giorno (95,9), una consultazione per ordine.
- **Nuovo file delle operazioni:** `Carico_applicativo/operazioni_candidate_11_12.xlsx`.
  - È rigenerato con la mappa corretta, quindi anche la colonna «Al giorno» è aggiornata.
  - Pareri e «Scelta finale» del gruppo sono ricopiati per codice: il gruppo aveva cambiato solo quelle colonne.
  - A05, A19 e A20 hanno «Sì» e una nota.
  - Le operazioni scelte sono 26, oltre le 10–20 che l'utente si era dato.
- **Ipotesi nuove della valutazione:**
  - ordini da rilasciare = ordini al giorno (arrivano circa un giorno prima del rilascio);
  - 2 ordini in preparazione, quindi 20 missioni di uscita in corso, circa 2,9 per baia;
  - metà delle consultazioni di un'ubicazione riguarda una baia.
- **Risultati:**
  - R09 ora si tiene: 33.332 accessi al giorno con il dato contro 36,9 milioni senza. Senza il dato, A19 leggerebbe tutti i 35.000 ordini e i 350.000 Completamento. Senza A19 converrebbe toglierlo.
  - R10 si toglie comunque. Con lo stato dell'ordine, A20 parte dagli ordini in preparazione (circa 9,7 accessi) e Consegna non serve; resta il costo di scriverla al rilascio (1.918 al giorno). Se si togliesse R09, Consegna converrebbe.
  - G03: opzione 1, con 25 accessi al giorno contro 100.
  - G02: A05 costa 50 accessi al giorno in più con due tabelle; opzioni 1 e 2 restano pari entro l'1%, la proposta 2 resta.
  - R08: A05 non cambia nulla, perché le UDC presenti si leggono comunque da Collocazione.
- **D2:** proposta R01 + R09, che si tengono tutti e due per motivi diversi. Consegna (R10) è l'esempio di un dato che si toglie.
- **Da fare per il gruppo:** importare in Sheets il nuovo file delle operazioni, oppure riportarci a mano A19, A20 e la scelta di A05. Valutare se A19 e A20 meritano una frase nei requisiti del magazzino.

## R01 rifatta con il metodo delle slide (11/12/2026)
- **Correzioni dell'utente:**
  - A14 con il dato non costa 0 ma 25 letture: le tabelle mostravano solo gli accessi diversi;
  - non serve rileggere tutto lo storico per trovare l'ultimo cambio di stato.
- **Il metodo è quello delle slide della prof** (`Slide del corso/D2-dderivati.pdf`, `D4-esempio-completo.pdf`):
  - una tavola completa per ogni operazione, con e senza il dato;
  - lettura 1 L, aggiornamento 1 L + 1 S, inserimento 1 S più le associazioni;
  - da A a B attraverso X si fanno Vol(X)/Vol(A) accessi;
  - costo = (L + 2S) × frequenza, poi si confrontano i totali e la memoria.
- **Le slide E1/E2 (metodi di accesso)** sono progettazione fisica: gli indici sono della fase 5. Nella fase 4 si contano occorrenze senza indici.
- **Scelta dell'utente: ultimo cambio di stato cercato fra gli eventi dell'ultimo turno della macchina.**
  - Sono circa 113 eventi, di cui circa 75 cambi di stato, contro i 120.400 dell'anno. Avevamo proposto 1, 2 o 3 turni; l'utente ha scelto 1.
  - L'ipotesi si giustifica con l'identificatore di Evento (macchina, istante, numero), che nella fase 5 avrà il suo indice.
  - Con la stessa ipotesi si leggono gli allarmi dell'ultimo giorno; i guasti aperti si cercano fra tutti i 6 guasti.
- **Operazioni di R01:**
  - C02: tutto l'evento, con quote 0,66 per i cambi di stato e 0,33 per i fine tratto;
  - A14 e B07: le operazioni intere.
- **Risultato:** 65.626 accessi al giorno con il dato contro 615.132 senza, quindi si tiene. Il pareggio è a circa 3,3 eventi per macchina. Lo stato precedente (R02) non entra nel conto.
- **Generatore:** in `genera_valutazione.py` R01 ha `completa=True` ed è disegnata da `ridondanza_completa`; la sua voce è stata tolta dall'appendice.
- **Da fare:**
  - Le altre scelte hanno ancora le tabelle «solo differenze» e vanno rifatte allo stesso modo.
  - È ancora aperta la regola per le selezioni su attributi non identificatori: leggere tutte le occorrenze, come vorrebbero le slide E senza indice, o solo quelle selezionate.

## Tutte le ridondanze con le tavole complete (11/12/2026, sera)
- **Regola delle selezioni (scelta dell'utente, «dipende da caso a caso»):** i dati si possono supporre ordinati per identificatore.
  - Una selezione su attributi dell'identificatore legge solo le occorrenze che la soddisfano. Esempi: gli eventi di una macchina in un turno; i valori reali di una macchina nei turni di un periodo; le misure di un sensore in un turno.
  - Una selezione su altri attributi legge tutte le occorrenze. Esempi: lo stato di ordini, celle e guasti; la scadenza dei lotti; il tipo di evento.
  - Il dubbio dell'utente su Generazione: Generazione fa parte dell'identificatore esterno di Evento (macchina, istante, numero), quindi ha lo stesso ordine; nella traduzione finisce nella tabella Evento.
- **Correzione di R01 (B07):** gli allarmi dell'ultimo giorno ora sono gli eventi dell'ultimo giorno di tutte le macchine (circa 8.247 Evento e 8.247 Generazione, con e senza il dato), non più 27 allarmi. Il tipo non fa parte dell'identificatore.
- **Nelle tavole entrano solo le operazioni scelte.** Quelle non scelte (A02, B04, B13) sono citate nel testo del motivo. Nel motivo di R08 è citata anche A05: è scelta, ma costa uguale con e senza il dato.
- **Risultati (accessi al giorno, con / senza il dato):**
  - R01: 66.076 / 615.582, si tiene (circa 9,3 volte);
  - R02: 3.751.559 / 3.771.071, si tiene (19.512 in meno; lo stato precedente si prende dalla macchina che C02 legge comunque);
  - R03: 4.065.173 / 6.056.954, si tiene (A13 legge tutti i tratti della macchina, che non sono ordinati per tempo);
  - R04: 464 / 488, si tiene;
  - R05: 41 / 50, si tiene;
  - R07: 11.644 / 20.400, si tiene;
  - R08: 4.911.377 / 9.242.534, si tiene (A01 legge tutte le celle in tutti e due i casi);
  - R09: 5.722.747 / 47.891.418, si tiene;
  - R10: 2.311.963 / 2.309.949, si toglie (2.014 in meno);
  - R12a: 3.695.096 / 28.936.026, si tengono;
  - R12b: 3.032 / 57.057, si tiene.
  - Nessuna proposta cambia.
- **Generatore:**
  - Le righe delle tavole si costruiscono con funzioni comuni: `righe_C02`, `righe_B07`, `righe_A11`, `righe_A09`, `righe_C03`, `righe_C10`, `righe_calcolo`.
  - Ogni voce è (concetto, costrutto, accessi con, accessi senza, perché), con `U`, `CON`, `SENZA` e `riga`.
  - Grandezze nuove: eventi in un giorno, tratti per missione, contenuti per UDC, lotti per articolo, ordini e missioni per baia, sensori per macchina, e le medie per intervento, per ricambio e per scenario.
  - L'appendice con le tavole complete di R09 è stata tolta: ora sono tutte nella sezione 4.
- ~~Da fare: gerarchie e partizionamento con le tabelle «solo differenze»~~. Fatto: vedi la sezione seguente. Le gerarchie erano G01–G10, non G01–G05.

## Gerarchie e partizionamento con le tavole complete (11/12/2026, notte)
- **Regola delle ricerche (scelta dell'utente):** «Atteniamoci a quello che la professoressa ha indicato come procedimento PER TUTTO».
  - Da un'occorrenza di A attraverso X si raggiungono Vol(X)/Vol(A) occorrenze di X. Una ricerca che non trova niente non costa, anche quando un'occorrenza si cerca in più tabelle (opzione 2).
  - Unica eccezione: uno storico ordinato per identificatore si legge solo in parte (una finestra). Vale solo se l'attributo che interessa è il primo della chiave composta, o segue attributi già fissati, come macchina e poi istante. Il tipo dell'evento non è nella chiave: chi cerca gli allarmi legge tutti gli eventi della finestra.
  - Le medie «tabelle lette per trovare una missione / macchina / sensore» sono state tolte.
- **Ambito (scelta dell'utente):** una tavola completa per ogni operazione scelta che usa le entità della gerarchia, 68 tavole in tutto.
  - Un'operazione che costa uguale in tutte le opzioni ha una colonna sola («Opzioni 1, 2 e 3»).
  - Il PDF di lavoro passa da 26 a 52 pagine.
- **Come si contano le opzioni:**
  - Le operazioni partono dallo schema con le proposte delle ridondanze: R10 tolta, le altre tenute. La base di ogni operazione è la colonna della sua ultima ridondanza (`base_operazioni`); le operazioni che nessuna ridondanza tocca sono scritte a parte (A04, A05, B02, B06, C01, C04).
  - Le gerarchie si valutano una alla volta: le altre restano come nello schema concettuale.
  - Opzione 3: si contano il padre, la figlia e la relazione uno a uno fra loro, come ogni altra relazione.
  - Opzione 2: quando una relazione del padre si divide per tipo, chi scrive deve sapere il tipo. Per questo C02 (allarmi e fine tratto, G05), B08 (G05) e C01 (G08) leggono la macchina o il sensore.
  - P01 segue l'esempio delle slide D1 (Impiegato diviso in due): chi legge le due parti conta le due entità e la relazione.
- **Correzioni alle ridondanze con la stessa regola:**
  - A09: niente controllo a vuoto delle missioni di un ordine da rilasciare. La cella si legge solo per le UDC ancora in magazzino: 8 × 842 × Vol(Collocazione)/Vol(UDC) ≈ 85,5, non solo per le 10 scelte.
  - A11: l'ordine si scrive una volta per ordine, quando diventa evaso (S = quota di uscita / missioni per ordine).
  - A07: si parte dalla giacenza: Collocazione, Presenza, UDC in magazzino, il loro lotto. Prima mancava il controllo «in giacenza».
  - C10 e C11: si leggono tutte le simulazioni della versione, perché il tipo di scenario non è nella chiave.
  - B09: aggiunti i ricambi prelevati (Utilizzo, Ricambio), che la descrizione dell'operazione chiede.
  - Grandezze nuove: UDC in magazzino, lotti delle UDC in magazzino, simulazioni per versione.
  - Esiti: R07 18.577 / 26.564; R09 5.728.261 / 47.898.562; R10 2.319.203 / 2.317.189 (si toglie, 2.014 in meno); R12b 3.674 / 57.245. Nessuna proposta cambia.
- **Risultati delle gerarchie (accessi al giorno per opzione 1 / 2 / 3):**
  - G01: 11.372.905 / 11.372.613 / 12.846.333. Proposta 1: la 2 risparmia solo 292.
  - G02: 6.459.628 / 6.442.278 / 16.085.693. Proposta 2.
  - G03: 10.673.938 / – / 10.673.950. Proposta 1.
  - G04: 11.178.890 / 11.178.890 / 11.215.602. Proposta 1.
  - G05: 12.586.171 / 12.588.938 / 12.586.171. Proposta 1.
  - G06: 13 / 13 / 16,5. Proposta 1.
  - G07: 2.254 / 2.254 / 2.322. Proposta 1.
  - G08: 80.395.082 / 99.573.164 / 80.396.061. Proposta 1.
  - G09: 3.752.012 / 3.751.516 / 3.804.466. Proposta 2.
  - G10: 15.063 / 14.091 / 16.678. Proposta 1.
  - P01: 12.586.171 senza partizione, 12.591.172 con. Non si partiziona.
- **Da confermare nel gruppo:** G10. L'opzione 2 fa 972 accessi al giorno in meno: con la Realizzazione divisa per tipo, C10 non legge lo scenario. La proposta resta 1 per motivi qualitativi: i tipi non hanno attributi, e Realizzazione si dividerebbe in due. Il PDF lo segnala in rosso e in «Da decidere».
- **Generatore:**
  - `per` costruisce una riga con accessi diversi per opzione. `applica` sostituisce le righe della base (chiave = concetto, con #2 se ripetuto). `inserimento`, `dalla_figlia` e `udc_e_figlie` coprono i casi comuni.
  - Il renderer `Documento.gerarchia(G, base)` sostituisce quello vecchio.

## Gerarchie anche con le regole generali della slide 40 (11/12/2026, notte)
- **Richiesta dell'utente:** tenere tutti e due i ragionamenti, le tavole degli accessi e le regole generali di D1 (slide 40), come nel progetto TurtleBox degli anni precedenti (`Progetto_BasiDiDati_TurtleBox.pdf`, sezione 4.1.1).
- **TurtleBox:** accorpa le figlie nel padre quando le operazioni sulle figlie sono le stesse del padre. Tiene separata con una relazione (soluzione ibrida) una figlia con relazioni proprie.
- **Lettura delle regole, solo con le operazioni scelte:**
  - accessi contestuali (padre e figlie insieme, o tipo non distinto): opzione 1;
  - accessi alle figlie distinti (un tipo per operazione, sempre con il padre): opzione 2;
  - accessi alle figlie separati dal padre: opzione 3. Non si applica mai, perché nessuna operazione scelta usa le figlie senza il padre.
- **Esiti:**
  - opzione 1: G01, G04, G05, G06, G07, G08;
  - opzione 2: G02, G09, G10;
  - G03: gli accessi sono distinti, ma la gerarchia è sovrapposta, quindi opzione 1. Con G02 forma una soluzione ibrida a più livelli.
- **Confronto:**
  - Le regole coincidono con le proposte tranne G10, dove indicano l'opzione 2, come i conteggi (972 accessi al giorno in meno).
  - Con i conteggi coincidono ovunque; G01 resta entro l'1%.
- **Generatore:**
  - `REGOLE_40` contiene per ogni gerarchia (accessi, opzione, perché).
  - Il renderer stampa «Con le regole generali (D1, slide 40): opzione k» dopo il totale degli accessi, in rosso se l'opzione differisce dalla proposta.
  - `da_confermare` scrive la voce di «Da decidere».
  - Il riepilogo riporta anche l'opzione delle regole.
- Il motivo di G10 ora dice che conteggi e regole indicano tutti e due l'opzione 2. La proposta 1 resta da confermare nel gruppo. Il PDF di lavoro è di 53 pagine.

## R12b rivista con l'utente (12/12/2026)
- **Impostazione dell'utente:** come nelle slide, una scrittura e una lettura. La scrittura è l'aggiornamento dopo ogni turno (C10); la lettura è il confronto fra le versioni (C11).
- **Senza il dato l'operazione non sparisce:** non c'è niente da aggiornare, e il calcolo passa nella lettura. C11 rifà da zero la media di ogni versione. Corretta la nota «senza il dato questa operazione non esiste», in C10 e in C03 (R12a).
- **Aggiornamento incrementale (proposto dall'utente):** errore nuovo = (errore attuale × n + errore della nuova simulazione) / (n + 1).
  - n è il numero delle simulazioni di riferimento già nella media. Non è nello schema, quindi C10 lo conta ogni volta: Impiego, Realizzazione e Scenario per tutte le simulazioni della versione, 3 × 333 letture.
- **Esito:** 3.674 accessi al giorno con il dato contro 57.245 senza. Si tiene.
- **Parte «in più» nel PDF (scelta dell'utente):** con n salvato nella versione, C10 passa da 1.260 a 260 accessi per esecuzione (2.915 al giorno in meno).
  - Correzione dell'utente: n va tenuto aggiornato. A ogni simulazione di riferimento aggiunta (C04, ogni turno) la versione che la esegue aumenta n: 1 S in più, perché C04 legge già la versione per trovare l'ultima. Sono 5,8 accessi al giorno; con un aggiornamento completo (1 L + 1 S) sarebbero 8,7.
  - Lo farebbe anche C13 (non scelta), quando riesegue uno scenario di riferimento su un'altra versione.
  - C04 aumenta n prima di C10, quindi la formula diventa (errore × (n − 1) + errore nuovo) / n.
  - Risparmio netto: 2.909 al giorno; il totale con il dato scende a 764, circa 75 volte meno che senza il dato. n occupa 6 × 4 byte.
  - Alternativa non usata: aggiornare n in C10, insieme all'errore, a costo zero. In quel caso n vale «simulazioni già nella media».
- **Generatore:** il campo `bonus` di una ridondanza (op, righe da togliere, spazio, testo) produce la tabella con `Documento.bonus`.

## C10 unita a C04 (12/12/2026, scelta dell'utente)
- **Motivo:** l'evento che fa aggiornare l'errore medio, circa 3 volte al giorno, è l'aggiunta della simulazione dello scenario di riferimento del turno, cioè C04. Come nelle slide, l'aggiornamento di un dato derivato fa parte dell'operazione che cambia i dati da cui deriva. Una C10 rinominata avrebbe contato due volte lo stesso evento.
- **Nel generatore:**
  - `UNITE = {'C10': 'C04'}` toglie C10 dalle operazioni della valutazione; nella sezione «Operazioni e frequenze» una frase spiega che C10 è contata dentro C04.
  - `righe_C04(caso_reali, caso_errore)` sostituisce `righe_C10` e la C04 di `OPERAZIONI_ALTRE`: contiene gli inserimenti, più, con il dato, la riscrittura della versione (1 S), i valori reali del turno (84 L) e il conteggio di n (3 × 333 L).
  - I valori previsti non si rileggono, perché li ha appena calcolati C04. Ipotesi: C04 avviene dopo C03, che calcola i valori reali.
- **Nuovi totali al giorno:**
  - R12b: 5.245 con il dato contro 59.324 senza, circa 11 volte meno. Prima era 3.674 contro 57.245. Il rapporto scende perché la tavola completa conta in entrambe le colonne gli inserimenti di C04 (2.078 al giorno); la differenza assoluta sale da 53.571 a 54.078.
  - R12a: 3.697.309 contro 28.938.227.
  - G05 e P01: +3.166 in tutte le opzioni, perché C04 ora include l'aggiornamento.
  - G10: 14.556 / 13.584 / 16.166, con la stessa differenza di prima fra le opzioni.
- **Parte «in più» con n salvato:** n si aggiorna in C04 nella stessa scrittura della versione, quindi costa 0. Si risparmiano 2.915 accessi al giorno: con il dato si scende a 2.330, contro 59.324 senza.
  - La riga «C04 1 S in più per n» della versione precedente non c'è più: allora l'errore si aggiornava in C10 e C04 scriveva la versione solo per n.
- **Da fare dal gruppo:** togliere C10 (o segnarla come parte di C04) in `operazioni_candidate_11_12.xlsx`.

## R12b nell'ordine di navigazione (12/12/2026, scelte dell'utente)
- **Chi crea lo scenario di riferimento:** C04, per come l'ha definita il gruppo in `genera_operazioni.py` («Crea lo scenario che riproduce il turno, la simulazione sull'ultima versione e un valore previsto…»). Uno scenario di riferimento per turno (1.064). Le scritture sono uguali con e senza il dato.
- **Simulazioni per scenario:** prima 1,47 per ogni scenario, come nella mappa. Ora una per scenario di riferimento, quella di C04 (le riesecuzioni di C13 non sono scelte).
  - Le simulazioni di riferimento sono 1.064, circa 177 per versione; gli ipotetici ne hanno circa 3,1 ciascuno.
  - Nuove grandezze: `simulazioni per scenario di riferimento` (1) e `simulazioni per scenario ipotetico`; `simulazioni per scenario` è stata tolta.
  - Cambiano anche C07 in R12a (21 invece di 30,8) e l'opzione 3 di G10 per C04.
- **Entità attraversate:** si contano anche quando servono solo per passare (convenzione nel PDF: «anche quando l'entità si attraversa soltanto»). In R12b: Simulazione per contare n in C04 (+333 L) e in C11; Turno in C11.
  - Le altre tavole non sono ancora state ricontrollate per questo.
- **Ordine delle tavole:** solo C04 e C11 seguono l'ordine di navigazione, con la lettura e la scrittura della stessa occorrenza in due righe (Versione del gemello 1 L all'inizio, 1 S alla fine). Le altre tavole si riordinano quando si rivedono.
- **Nuovi totali al giorno:**
  - R12b: 6.217 con il dato contro 41.830 senza (circa 6,7 volte meno). Si tiene.
  - Parte «in più» con n salvato: 3.887 accessi al giorno in meno; si scende a 2.330.
  - R12a: 3.697.889 contro 28.938.807.
  - G05 e P01: +972 in tutte le opzioni.
  - G10: 15.136 / 14.164 / 16.505 (fra le opzioni 1 e 2 la differenza resta 972).

## C04 non crea lo scenario di riferimento (12/12/2026, scelta dell'utente)
- **Motivo:** se si simulasse più volte lo stesso scenario di riferimento, la sua creazione verrebbe contata più volte. Lo scenario di riferimento si crea a parte, a fine turno, con un'altra operazione che non tocca l'errore medio e che non è fra quelle scelte. C04 aggiunge solo la simulazione sull'ultima versione; la sua frequenza è quella delle simulazioni di riferimento (una per scenario, quindi 2,9 al giorno).
- **Nella tavola:** Scenario 1 S e Riproduzione 1 S diventano Scenario 1 L, Riproduzione 1 L e Turno 1 L, uguali con e senza il dato.
  - Il turno serve anche senza il dato: lo scenario di riferimento non ha condizioni proprie (in G10 le condizioni sono solo degli ipotetici), quindi si simulano quelle effettive del turno.
- **G10, C04:** `inserimento` diventa `dalla_figlia` (lettura). Il motivo ricorda che la creazione dello scenario costerebbe di più con l'opzione 3.
- **La descrizione di C04** nel file del gruppo («Crea lo scenario che riproduce il turno…») va corretta dal gruppo.
- **Totali al giorno:** R12b 6.211 con il dato contro 41.824 senza. R12a 3.697.883 contro 28.938.801. G10: 15.130 / 14.158 / 16.493. G05 e P01: −6 in tutte le opzioni.

## C04 senza letture inutili (12/12/2026, confronto con la lista dell'utente)
- **Lista dell'utente:** le scritture di C04 sono Simulazione, Realizzazione, Impiego (1 S ciascuna), Valore previsto, Previsione, Stima, Proiezione (84 S ciascuna), in tutto 339 S. Coincidono con le mie.
- **Letture tolte:** Scenario, Riproduzione, Turno, Versione (1 L ciascuna), Macchina (25 L) e Indicatore (4 L), cioè 33 L. Come negli esercizi delle slide («si suppone noto e valido il codice»), C04 registra il risultato della simulazione eseguita dal gemello, e i codici sono noti.
- **Con il dato restano:** Versione 1 L + 1 S, le 4 × 333 L per n e Valore reale 84 L (dall'identificatore, il turno è noto).
- **G05:** con l'opzione 2 Stima si divide per tipo di macchina, quindi C04 legge le 21 macchine (`<macchine con valori reali>`) per sapere in quale Stima scrivere. Aggiunto anche al motivo.
- **G10:** in C04 non c'è più la lettura dello scenario. Resta il conteggio di n (chiave `Scenario`, prima `Scenario#2`).
- **Totali al giorno:**
  - R12b: 6.118 con il dato contro 41.728 senza; con n salvato 2.231 (risparmio 3.887).
  - R12a: 3.697.790 contro 28.938.707.
  - G05: 12.589.817 / 12.592.646 / 12.589.817.
  - G10: 15.037 / 14.065 / 16.394.
  - P01: 12.589.817 / 12.594.819.
- **Da controllare:** la regola «inserimento con codici noti = nessuna lettura» va verificata anche nelle altre tavole, quando si rivedono.

## R12b chiusa e nuovo documento (12/12/2026)
- **File:** `Carico_applicativo/scelte_implementate/valutazione_scelte_implementate.tex` (e .pdf), scritto a mano.
  - Contiene solo le ridondanze che implementiamo: tre, una per vista (la consegna ne chiede almeno due).
  - Per ora c'è R12b; mancano quella del magazzino e quella dell'assistenza, da rivedere una alla volta come R12b.
  - Le operazioni sono numerate (Op. 1, Op. 2), senza i codici con la lettera della vista.
- **R12b definitiva:**
  - Op. 1 = C04 (registrare la simulazione di riferimento, 2,915 al giorno). Ha assorbito C10.
  - Op. 2 = C11 (confronto fra la versione in uso e la precedente, una a settimana).
  - Totali al giorno: 6.370,7 con il dato contro 19.483,0 senza. Si tiene.
  - In più, con n salvato nella versione: 2.483,9 al giorno, risparmio 3.886,8, 24 byte.
- **Il PDF di lavoro `valutazione_scelte.pdf` non è aggiornato** a queste correzioni e resta superato per R12b.

## Volumi di scenari e simulazioni aggiornati (12/12/2026, scelta dell'utente)
- **Ipotesi:** ogni scenario di riferimento si simula sulle ultime due versioni del gemello (per capire come scrivere la prossima); ogni scenario ipotetico in media su due versioni.
  - Scenario ipotetico 300 → 436; Simulazione 2.000 → 3.000 (2.128 di riferimento + 872 ipotetiche).
  - Ne seguono Scenario 1.500, Base 436, Realizzazione e Impiego 3.000, Valore previsto, Previsione, Stima e Proiezione 252.000.
  - Condizione resta 1.000.
- **File nuovi** (i vecchi `_11_12` restano):
  - `mappa_volumi_12_12.xlsx`: ricalcolata con Excel; `verifica_mappa.py controlla` dà 0 problemi, 114 OK.
  - `operazioni_candidate_12_12.xlsx`:
    - C04 rinominata, 5,83 al giorno (Scenario di riferimento × 2);
    - C10 con Scelta finale «No» e nota «unita a C04»;
    - C11 come confronto fra la versione in uso e la precedente;
    - C12 a 1,19 al giorno.
  - Da importare in Sheets.
- **Generatori:**
  - `genera_operazioni.py`: C04 e C11 come sopra.
  - `genera_valutazione.py`:
    - `simulazioni per scenario di riferimento` = 2;
    - C04 con il percorso Scenario–Riproduzione–Turno–Periodo–Valore reale;
    - C11 su due versioni con Periodo.
  - R12b nel PDF di lavoro coincide ora con il documento definitivo: 16.627,8 contro 38.775,2.
- **Rigenerati:**
  - `valutazione/valutazione_scelte.pdf` (54 pagine).
  - `schema_volumi/schema_volumi.pdf` (etichetta 12/12, 114 OK).
- **Altri numeri cambiati:**
  - R12a: 3.709.141 contro 32.630.030.
  - G10: 26.388 / 23.473 / 29.307. L'opzione 2 ora fa 2.915 accessi al giorno in meno.
  - G05: 12.601.168 / 12.604.058 / 12.601.168.
  - P01: 12.601.168 / 12.606.170.

## Errore medio in versione compatta (12/12/2026)
- **Budget di pagine:** il progetto ha al massimo 25 pagine e per la fase 4 ne restano circa 7. Nel `programma_fase4.md` la ristrutturazione ha circa 2,3 pagine, quindi ogni ridondanza deve stare in circa un terzo di pagina.
- **File:** `Carico_applicativo/scelte_implementate/errore_medio_compatto.tex`, pronto per `\input` nel progetto. `prova_spazio.tex` lo misura con l'impaginazione del progetto: 251 pt su 731, circa 0,34 pagine.
- **Sacrifici:**
  - una sola tavola per le due operazioni, con i concetti raggruppati e non più nell'ordine di navigazione;
  - le 339 scritture comuni in una riga;
  - n come colonna della tavola, non come sezione a parte;
  - i volumi non ci sono, perché stanno nella tavola dei volumi del carico applicativo.
- **Op. 1 e Op. 2** vanno sostituite con i numeri della tavola delle operazioni.
- **Versione chiara (scelta dell'utente):** `errore_medio_progetto.tex`, 538 pt su 731, circa 0,74 pagine.
  - Contiene tre ipotesi in elenco, le tavole delle due operazioni con la colonna «Perché» e la tavola di confronto delle tre soluzioni.
  - Si misura con `pdflatex -jobname=prova_progetto "\\def\\file{errore_medio_progetto}\\input{prova_spazio}"`.
  - La versione compatta (0,34 pagine) resta come alternativa.

## R08, stato della cella: ridondanza del magazzino (12-13/12/2026)
- **Scelta:** il collega del magazzino ha scelto R08 come ridondanza da portare nel progetto.
- **Rifatta con le regole di R12b** e con le indicazioni del collega:
  - conclusione di una missione (A11): Missione 1 L + 1 S all'inizio; Completamento diviso fra missione → ordine (0,44 L) e ordine → missioni (4,38 L);
  - arrivo del pallet (A01): diventa «Inserire la missione di ingresso». Si sceglie la cella fra tutte, poi si scrivono missione e tratti, poi il pallet e il suo lotto. Non si leggono né il lotto (il numero di elementi è su Contenuto) né corridoio e traslo-elevatore (supposti noti: il corridoio è nell'identificatore della cella);
  - occupazione del magazzino (A15): invariata;
  - il contenuto di un'ubicazione (A05) costa uguale nei due casi.
- **Totali al giorno:** con il dato 4.906.821,9, senza 9.237.979,5, circa 1,9 volte meno.
  - A11: 43.698,6 / 37.287,7. A01: 4.813.123,3 / 9.128.191,8. A15: 50.000 / 72.500.
- **Ipotesi:** la scelta della cella legge tutte le celle. «Prima cella libera» richiederebbe di stimare dove stanno le celle libere, perché con quella politica non sono sparse a caso (scelta dell'utente).
- **13/12, tolto lo stato «bloccata» (scelta dell'utente):** così lo stato della cella si ricava tutto dalla Collocazione ed è davvero ridondante.
  - Cambiati `A_requisiti.tex` («libera o occupata») e `vincoli.tex`.
  - Lo spazio del dato torna a 5.000 × 1 byte ≈ 5 KB.
  - Lo stato resta sull'ubicazione: per le baie di ingresso e di uscita non si ricava da nessuna relazione.
  - PDF del progetto non ricompilato. Il collega della vista magazzino va avvisato.
- **Da allineare quando si aggiunge R08 ai file:**
  - `genera_valutazione.py`: regola, motivo, A15, la nota «R08 e P02» e le tavole nuove;
  - `genera_operazioni.py` e la tavola delle operazioni: A01 rinominata; A15 «celle libere e occupate per corridoio».

## R08 aggiunta ai file (13/12/2026)
- **Documento delle scelte:** `scelte_implementate/valutazione_scelte_implementate.tex` ha la sezione «Responsabile del magazzino: stato della cella», prima dell'errore medio. Contiene volumi, operazioni, ipotesi, tavole complete con e senza il dato, confronto e conclusione. Compila in 8 pagine senza avvisi.
  - Le operazioni sono Op. 1 (inserimento della missione di ingresso), Op. 2 (conclusione di una missione) e Op. 3 (occupazione).
- **Versione per il progetto:** `scelte_implementate/stato_cella_progetto.tex`, 469 pt su 731, circa 0,64 pagine; controllata a vista.
  - Ha la stessa forma dell'errore medio, con una sola tavola per le tre operazioni.
  - Op. 1-3 vanno sostituite con i numeri della tavola delle operazioni.
- **Generatore della valutazione (`genera_valutazione.py`):**
  - R08 con le righe nuove di A01, la regola senza «bloccata», le ipotesi e il motivo;
  - in A11 la prima riga è «i dati della missione; lo stato diventa completata e si scrive l'istante di fine», e Completamento è diviso in due righe;
  - G05: la nota di A01 dice che le macchine sono codici noti; la nota «R08 e P02» è aggiornata;
  - backup in `scratchpad/genera_valutazione_prima_R08.py`.
  - Stato della missione: lo schema dice «completata», non «terminata» come scriveva il collega.
- **Operazioni:**
  - `genera_operazioni.py` e il nuovo `operazioni_candidate_13_12.xlsx` (ricalcolato con Excel; il file del 12/12 resta):
    - A01 diventa «Inserire la missione di ingresso di un pallet arrivato dalla produzione», con descrizione e concetti nuovi e una nota;
    - A15 diventa «Celle libere e occupate per corridoio».
- **PDF di lavoro rigenerato** con `mappa_volumi_12_12.xlsx` e `operazioni_candidate_13_12.xlsx`: 55 pagine, senza errori.
  - R08: 4.906.821,9 con il dato contro 9.237.979,5 senza.
  - A01 non legge più lotto, corridoio e traslo-elevatore, quindi cambiano:
    - G05: 12.598.339 / 12.601.229 / 12.598.339;
    - P01: 12.598.339 / 12.603.341.
  - Le proposte non cambiano.
- **Progetto:** `build/main.pdf` ricompilato con «libera o occupata»: 18 pagine, nessun overfull. Le modifiche ad `A_requisiti.tex` e `vincoli.tex` non sono committate.

## Decisioni sui punti «da decidere nel gruppo» (13/12/2026, scelte dell'utente)
1. **R10, togliere Consegna:** si aspetta il collega della vista magazzino.
2. **G09, eventi:** le regole della slide 40 indicano l'opzione 2, quindi tre tabelle. Era già la proposta.
3. **K02:** non si aggiunge un codice della simulazione; resta l'identificatore scenario, versione, numero.
   - Il codice farebbe solo risparmiare spazio nella chiave dei valori previsti, senza vantaggi di accessi.
4. **A19 e A20:** restano fra le operazioni scelte, senza frasi nuove nei requisiti. Servono solo a R09 e R10, che nel progetto non si mostrano con le tavole.
5. **R08 e P02:** per ora la Collocazione diventa la colonna del pallet nella cella e lo stato della cella non si traduce (soluzione c).
   - Domanda per la docente in `domande_professoressa.md`.
   - Alternativa (a), se la docente non accetta una ridondanza che sparisce: Collocazione come tabella a parte (pallet, cella), 4.500 righe, niente nulli; lo stato resta nello schema logico.
6. **G10, scenari:** salvando n (R12b) le opzioni 1 e 2 costano uguale (14.727,3 al giorno); la 3 fa 15.578,9. Si segue la regola della slide 40: opzione 2.
   - Nel generatore il dato in più adottato (`bonus` con `adottato=True`) toglie dalla base di C04 le righe del conteggio di n.
   - Per questo anche G05 e P01 scendono di 11.660 accessi al giorno.
7. **Vincoli nuovi delle gerarchie** (14, scritti nel motivo di G01–G08 e G10): come in TurtleBox non vanno nel progetto. Si tengono da parte; domanda per la docente in `domande_professoressa.md`.
8. **D2:** superata, una ridondanza per vista. Manca quella del tecnico: si aspetta il collega.
- PDF di lavoro rigenerato: 54 pagine; la sezione finale riporta questi punti.

## G10 torna all'opzione 1 (14/12/2026, scelta dell'utente)
- **Problema trovato preparando lo schema logico:** con l'opzione 2 (padre accorpato nelle figlie) Realizzazione si copia per ogni figlia, come nella slide 37 e nel libro (8.3.2).
  - La simulazione partecipa a ognuna delle due relazioni con (0,1), quindi lo scenario non può più far parte del suo identificatore (scenario, versione, numero).
  - Restava solo il codice della simulazione, escluso il 13/12 (K02).
- **Scelta:** opzione 1, Scenario con Tipo, contro la regola 2 della slide 40. Gli accessi sono uguali (14.727,3 al giorno per le opzioni 1 e 2); la slide 40 stessa dice che la scelta non si basa solo sugli accessi. È anche la proposta di partenza del gruppo (foglio Decisioni, `programma_fase4.md`).
- **Lettura delle regole:** C04 e C07 usano lo scenario di riferimento sempre con il padre, ma per tutte le gerarchie «contestuali» vuol dire che le operazioni non distinguono le figlie (libro 8.3.2). Con lo stesso schema G02 e G09 sono «distinti» (opzione 2). Per coerenza G10 resta «distinti» per la regola, e l'opzione 1 si motiva con l'identificatore.
- **Effetti sullo schema:**
  - Riproduzione: Scenario (0,1), Turno (0,1); chiave esterna del turno in Scenario, vuota per i 436 ipotetici (P02 lo diceva già).
  - Base: relazione ad anello su Scenario; lo scenario che ha una base (0,1), quello che fa da base (0,N); chiave esterna dello scenario base vuota per i 1.064 di riferimento.
  - Definizione: Condizione (1,1), Scenario (0,N); la condizione resta identificata da scenario e numero.
  - Realizzazione resta com'è: la simulazione tiene il suo identificatore.
- **Vincoli nuovi di G10** (sostituiscono i due dell'opzione 2; in tutto ora 15): turno pieno se e solo se lo scenario è di riferimento; scenario base pieno se e solo se è ipotetico, e la base è di riferimento; almeno una condizione per gli ipotetici, nessuna per quelli di riferimento.
- **Generatore** (copia di prima in `scratchpad/genera_valutazione_prima_G10_opz1.py`):
  - G10 `proposta='1'` e motivo nuovo;
  - K02: aggiunto che con l'opzione 1 l'identificatore si traduce senza valori nulli;
  - «Da decidere nel gruppo»: «Deciso il 13/12» ora parla solo di G09; nuova voce «Deciso il 14/12» per G10;
  - nuovo insieme `DECISE` (per ora solo G10): le scelte già decise contro costi o regole non hanno anche la voce «da confermare».
- PDF di lavoro rigenerato: 54 pagine, senza errori.

## Verifica delle dieci gerarchie (14/12/2026, su richiesta dell'utente)
- **Perché:** dopo l'errore su G10 l'utente ha chiesto di ricontrollare tutte le gerarchie una a una, con le tre opzioni.
- **Controlli:** copertura (l'opzione 2 solo se totale, non se sovrapposta); regola della slide 40 letta allo stesso modo per tutte; costi; relazioni e identificatori.
  - Opzione 2: le relazioni del padre si copiano su ogni figlia. Se un'altra entità vi partecipa con (1,1), in ogni copia diventa (0,1); se la relazione è nel suo identificatore, lo perde.
  - Opzione 1: le relazioni delle figlie passano al padre con minima 0. Se una figlia si identifica con una sua relazione, quell'identificatore prende valori nulli (solo G08: macchina, nome).
- **Esito:** nessuna scelta cambia.
  - L'opzione 2 farebbe perdere l'identificatore in G04 (tratto), G05 (componente, attività del piano, guasto, evento, valore reale, replica virtuale, valore previsto), G07 (programmazione), G08 (misura) e G10 (simulazione). In G03 non si può usare.
  - Va bene solo in G02 (Ubicazione senza relazioni) e G09 (Generazione con (1,1) dal lato dell'evento).
  - L'opzione 3 non perde identificatori e trasforma i vincoli «solo per il tipo X» in chiavi esterne, ma aggiunge tabelle e accessi. In G03, G05 e G08 costa quasi uguale: alternativa accettabile, non migliore.
- **Motivi riscritti in `genera_valutazione.py`** (copia di prima in `scratchpad/genera_valutazione_prima_motivi_gerarchie.py`):
  - G01: con l'opzione 2 ogni missione avrebbe due chiavi esterne (pallet o contenitore), una sempre vuota: 800.000 nulli.
  - G02: la cella tiene il secondo identificatore (corridoio, lato, colonna, livello, profondità).
  - G03, G05, G08: cosa darebbe l'opzione 3.
  - G04, G05, G07, G08: l'argomento degli identificatori. G04: il Tipo ha quattro valori. G06: nessuna entità è identificata dall'intervento.
  - G09: tolta la frase «il numero distingue gli eventi dello stesso istante solo dentro ogni tipo», in contrasto con i requisiti dell'analista. Al suo posto il vincolo: macchina, istante e numero non si ripetono fra le tre tabelle.
  - Vincoli nuovi completati con «se e solo se» e con le partecipazioni obbligatorie (Presenza, Servizio, Notifica, Completamento). Ora sono 27, da tutte e dieci le gerarchie; `domande_professoressa.md` aggiornato.
- PDF di lavoro rigenerato: 55 pagine, senza errori. Costi invariati.

## Traduzione nel modello relazionale: prima bozza (14/12/2026)
- **Scelte dell'utente (questionario):** elenco testuale come libro 8.5.2 e TurtleBox (la figura resta lo schema E-R ristrutturato); tabelle in MAIUSCOLO e attributi in CamelCase; Consegna tolta come propone R10, in attesa del collega.
- **Chiavi esterne:** l'utente voleva sapere se TurtleBox segue regole o va «a sentimento». Segue la notazione delle tracce d'esame della docente (`scritto-01-07-2025.pdf`, `scritto-05-02-2026.docx.pdf`): «FK: colonna REFERENCES Tabella (chiave)», una per riga sotto la tabella. TurtleBox omette la chiave fra parentesi.
  - Misurate le due forme: una FK per riga circa 2,6 pagine, tutte su una riga circa 2,3. Proposta: una per riga, come la docente.
- **Script nuovo** `Schema_relazionale/genera_relazionale.py`:
  - le 46 tabelle (33 da entità, 13 da relazioni molti a molti) e le 68 chiavi esterne sono dati nello script;
  - controlli contro `dizionario.tex`: ogni entità e relazione tradotta o tolta (solo Consegna), ogni attributo ha la sua colonna (salvo lo stato della cella, R08 soluzione c), ogni FK punta alla chiave primaria con colonne esistenti e tutte facoltative o tutte obbligatorie, nessuna colonna senza origine (le nuove: i Tipo, Ingresso/Uscita/Picking, SimulazioniRiferimento);
  - scrive `Progetto_LaTeX/viste/relazionale.tex` (non ancora in `main.tex`) e, con `--anteprima`, le due forme compilate in `Schema_relazionale/anteprima_*.pdf`.
- **Contenuto:** chiavi alternative (secondi identificatori e relazioni uno a uno: CELLA, CORRIDOIO, GUASTO, SENSORE, FINETRATTO, SCENARIO); domini con una frase per i tipi standard e una tabella di 21 righe per gli elenchi di valori. Esito del controllo, tipo di condizione e formato di vendita non hanno un elenco nei requisiti: restano stringhe.
- **Deciso dall'utente (14/12):** una chiave esterna per riga, come nelle tracce della docente. È la forma predefinita dello script (`righe`); `relazionale.tex` è già scritto così.

## Figura dello schema ristrutturato (14/12/2026, passo 5)
- **File:** `Progetto_LaTeX/viste/ristrutturato_er.tex`, copia di `integrazione_er.tex` modificata a mano; non ancora in `main.tex`. Controllo in `Schema_ristrutturato/` (`estrai.py`, `prova.tex` con griglia fino a y = 17, `zoom.sh`); `schema_ristrutturato.pdf` è la figura senza griglia.
- **Scelte dell'utente (questionario):** le tre copie di Generazione si chiamano Generazione stato, Generazione allarme, Generazione fine; per cella e sensore si disegna solo il codice (gli altri identificatori sono chiavi alternative nella traduzione); i ruoli di Base sono «derivato» e «base».
- **Cosa cambia rispetto allo schema integrato:**
  - tolte le sottoentità e Ubicazione; attributi Tipo in UDC, Baia (Ingresso, Uscita, Picking), Missione, Macchina, Intervento, Richiesta di assistenza, Sensore, Scenario; gli attributi delle figlie diventano facoltativi (Motivo compreso);
  - le otto relazioni di origine e destinazione delle missioni diventano quattro (Origine baia, Destinazione baia, Origine cella, Destinazione cella), facoltative per la missione; Consegna tolta;
  - eventi: tre entità con istante, numero e la loro Generazione; Fine tratto disegnato sotto la barra, vicino al tratto;
  - Base ad anello su Scenario; Riproduzione e Definizione passano a Scenario; Simulazioni di riferimento nella versione del gemello (R12b);
  - la cella tiene l'attributo Stato (R08 si tiene; non si traduce per la soluzione c).
- **Disposizione:** stessa dello schema integrato. Spostati: Guasto, Origine, Segnalazione e Risoluzione a sinistra; Richiesta di assistenza al posto delle sue figlie; Tecnico, Emissione e Riordino 0,6 più in alto (per gli attributi nuovi di Intervento); Servizio e Corridoio a destra (attributi dei tipi di macchina sotto la barra). Misura naturale 55,8 × 37,9 cm (integrato 55,2 × 37,3).
- **Controlli fatti:** convenzioni di disegno (scalette, chiavi sul gambo più corto, cardinalità a sinistra, nessuna diagonale), incroci solo i tre archetti di prima, ora disegnati per ultimi; confronto con le 46 tabelle della traduzione.

## Sezione 4 assemblata per la consegna (14/12/2026)
- **Decisione dell'utente:** si procede senza la ridondanza del collega della vista tecnico. Le valutazioni complete sono due (stato della cella e errore medio), quante ne chiede la consegna.
- **File nuovi in `Progetto_LaTeX/viste/`**, inclusi in `main.tex` nella nuova `\section{Progettazione logica}` (dopo i vincoli, prima della bibliografia), nell'ordine di D5:
  - `carico.tex`, generato da `Carico_applicativo/genera_carico.py` (predefiniti `mappa_volumi_12_12.xlsx` e `operazioni_candidate_13_12.xlsx`). Tabella dei volumi con tutti i 114 concetti dello schema integrato, in tre blocchi; tabella delle 25 operazioni con «Scelta finale» = Sì, numerate 1–25 per classe di utenti. Corrispondenza: A01=1, A04=2, A05=3, A07=4, A09=5, A11=6, A13=7, A14=8, A15=9, A19=10, A20=11, B02=12, B03=13, B06=14, B07=15, B08=16, B09=17, B10=18, C01=19, C02=20, C03=21, C04=22, C06=23, C07=24, C11=25.
  - `ristrutturazione.tex`, scritto a mano: 4.2.1 ridondanze (una riga per le dieci senza tavole, poi i testi di `stato_cella_progetto.tex` ed `errore_medio_progetto.tex` con le operazioni rinumerate: Op. 1/6/9 e Op. 22/25), 4.2.2 gerarchie, 4.2.3 partizionamenti e accorpamenti, 4.2.4 identificatori. I motivi sono riassunti da quelli di `genera_valutazione.py`; i vincoli nuovi delle gerarchie non ci sono (domanda alla docente).
  - `ristrutturato_er.tex` (figura 8, pagina ruotata) e `relazionale.tex`.
  - Se si cambiano i numeri delle operazioni, vanno ricopiati a mano in `ristrutturazione.tex` (commento in testa al file).
- **Pagine:** il PDF ha 25 pagine, il limite del corso. La prima compilazione ne dava 26; recuperate senza togliere contenuti:
  - `genera_relazionale.py`: `\parskip` 0 dentro le tabelle, spazio fra le tabelle 0,4 ex invece di 0,6, e ogni tabella resta sulla stessa pagina delle sue FK (`\nopagebreak` in `\fkrel`);
  - frase iniziale della sezione 4 tolta, introduzione della traduzione accorciata, qualche parola in meno nelle voci con l'ultima riga quasi vuota.
  - Margine: circa 7 righe libere sotto la bibliografia. Ogni aggiunta può far tornare 26 pagine. Riserve, se servono: errore medio in versione compatta (`errore_medio_compatto.tex`, circa 0,4 pagine in meno) o chiavi esterne tutte su una riga (forma `compatta`, circa 0,3 pagine in meno).
- **Ancora aperti:** R10 (collega del magazzino), R08 soluzione (c) e vincoli delle gerarchie (docente), data del frontespizio (`\today`), copia in `Versioni Consegnate/`, commit.
- **Revisione indipendente della sezione 4 (14/12, un agente senza il mio contesto).** Tutti gli «Op. N» corrispondono alla tabella; i conti delle due valutazioni sono stati ricalcolati e tornano; asterischi e (0,1) della figura coincidono. Corretto (copie di prima in `scratchpad/*_prima_revisione.*`):
  - Riproduzione: la chiave non sta «dalla parte con meno nulli» (il turno non ne avrebbe); ora il motivo è che lo scenario si crea dopo il turno, quindi la chiave si scrive con lo scenario.
  - Dimensioni: la figura tiene l'attributo composto, quindi il testo dice che diventa lunghezza, larghezza e altezza nella traduzione.
  - Missione: le relazioni di origine e destinazione sono sette dopo aver tolto Consegna; diventa facoltativo solo il motivo (l'esito lo era già).
  - Frase generale nell'introduzione delle gerarchie: le relazioni delle figlie passano al padre con minima 0 (copre Presenza, Completamento, Servizio, Notifica, Installazione, Riproduzione, Definizione); tolte le menzioni singole.
  - Formule più precise: «missioni in coda e in esecuzione» (Op. 7), Op. 20 legge la macchina per aggiornarne lo stato, solo allarmi e fine tratto la leggerebbero in più con le tabelle separate, Consegna e Op. 11, «le altre ridondanze», «identificatori non scelti … chiavi alternative», «con le figlie accorpate», «Il numero $n$».
  - Stato della cella: «quindi le celle libere non si raggiungono direttamente», «(Op. 3)», «le 4.500 Collocazioni», «la UDC spostata».
  - Traduzione (`genera_relazionale.py`): niente sillabazione nei nomi (tabelle a bandiera con `\hyphenpenalty=10000`, chiavi alternative con `\mbox` e `\sloppy`), frase dei domini con orari, anni e grandezze fisiche, *sì*/*no* in corsivo.
- **Segnalazioni non applicate:**
  - Op. 1, «UDC, Contenuto, Selezione 2,95 S»: un pallet appena arrivato ha sempre un lotto, quindi sarebbero 3 S. Cambierebbe i totali già rivisti con l'utente (+95,9 accessi al giorno in tutti e due i casi), non la scelta. Da decidere con l'utente.
  - Figura 8 in mezzo alle tabelle relazionali: anticiparla costerebbe una pagina.
  - Colonna «Richiesta» che punta a RICHIESTAASSISTENZA mentre esiste la tabella RICHIESTA: le FK lo chiariscono.
  - Stile delle valutazioni già rivisto dall'utente («volte meno», «costa uguale», «Senza,»).
  - CONDIZIONE.Tipo senza elenco di valori: i requisiti non lo danno, resta una stringa.
- **PDF finale** `build/main.pdf`: 25 pagine, circa 6 righe libere sotto la bibliografia, nessun overfull.
- **Data del frontespizio (14/12, scelta dell'utente):** resta `\today` in `titlepage.tex`, cioè la data dell'ultima compilazione. Il PDF di oggi dice «14 dicembre 2026»; ricompilando il giorno della consegna la data si aggiorna da sola. La decisione D7 del programma è chiusa così.
- **Revisione completa di main.pdf (14/12, su richiesta dell'utente, senza modifiche):** quattro revisori indipendenti (sezioni 1-2, sezione 3, sezione 4 e coerenza, impaginazione e figure) più controlli trasversali. Esito in `revisione_finale_14_12.md`, da discutere con i colleghi; nessun file del progetto è stato toccato. Priorità suggerite: frasi mancanti nei requisiti per le Op. 4, 9, 14 e 25 (il file delle operazioni diceva già «aggiungere la frase»), descrizione del sensore, valori del tipo di condizione, Op. 16 a 2,6 al mese, mezza pagina bianca a p. 8 (`\FloatBarrier`), cardinalità di Sostituzione nella figura 5, cifre Computer Modern nelle formule. Da decidere col gruppo: tratti per missione (1,25), programmazioni ed evasioni (10 e 8), regole delle ridondanze tenute, «integrità referenziale», ipotesi del carico dell'analista.
- **Correzioni dopo la revisione completa (14/12, decise dall'utente):** frasi nei requisiti per le Op. 4 e 9 (magazzino), 14 (tecnico) e 25 (analista); sensore «Dispositivo che misura una grandezza» anche nel dizionario, con l'inciso «resta lo stesso quando il dispositivo viene sostituito» tolto dal passo 1 dell'analista; riga CONDIZIONE.Tipo nei domini (fermo, parametro modificato, profilo degli ordini, turno aggiuntivo; la regola sulla macchina resta il vincolo 24, che è di ennupla); Op. 16 a 2,6 al mese in `operazioni_candidate_14_12.xlsx` (copia salvata con Excel COM, letta ora da `genera_carico.py`); figura 5, (0,N) di Sostituzione a pos=0.8; `mathastext` per le cifre delle formule.
  - **Indice:** 4.2.1.1 e 4.2.1.2 «Valutazione dei costi: …» (livello 4 numerato solo lì, con `secnumdepth` e `tocdepth` rimessi a 3 dopo); 4.3.1 Tabelle e chiavi esterne, 4.3.2 Vincoli di chiave, 4.3.3 Vincoli di dominio (in `genera_relazionale.py`).
  - **Per restare in 25 pagine** (i titoli costavano circa 15 righe): domini su due coppie di colonne, `\vspace{0pt}` fra le tabelle relazionali, `\subsubsection` più compatto in main.tex (ci sono solo nella sezione 4), `\clearpage` prima della sezione 2 (con le frasi nuove il suo titolo restava solo in fondo a p. 4). Ora restano circa 4 righe libere.
  - **Lasciato:** mezza pagina bianca a p. 8 (scelta dell'utente).
  - **Da portare al gruppo** con le proposte in `revisione_finale_14_12.md`: tratti per missione (proposta 2,8 per tipo di missione, 2.240.000), programmazioni 36 ed evasioni 34, regole delle ridondanze (consigliato non aggiungere), 4.3.1 «Tabelle e vincoli di integrità referenziale», più le cinque scelte già prese da riconsiderare. Le ipotesi dell'analista restano fuori dai requisiti (parere dell'utente).
