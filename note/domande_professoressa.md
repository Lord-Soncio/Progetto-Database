# Domande per la professoressa (fase 4)

Da leggere a ricevimento. Annotare le risposte sotto ciascuna domanda.

## 1. Una ridondanza tenuta che sparisce nella traduzione

**Il caso.**
- Ogni cella del magazzino ha uno stato, libera o occupata. Lo stato si ricava dalla relazione Collocazione fra pallet e cella.
- Abbiamo valutato questa ridondanza con le tavole degli accessi, e conviene tenerla.
  - Senza lo stato, per creare una missione di ingresso bisognerebbe leggere la Collocazione di tutte le celle, per trovarne una libera.
  - Con lo stato, gli accessi sono circa la metà.
- Collocazione però è uno a uno, facoltativa da tutte e due le parti.
  - Nella traduzione la mettiamo come chiave esterna del pallet nella tabella delle celle, dove ha pochi valori nulli (le celle libere).
  - A quel punto lo stato coincide con quella colonna, vuota o piena, e non lo traduciamo.

**Domande.**
1. Va bene mostrare nel progetto la valutazione di una ridondanza che teniamo nella ristrutturazione e che poi sparisce nella traduzione?
2. Se no, preferisce che traduciamo la Collocazione come tabella a parte, così lo stato resta anche nello schema logico? Oppure che mostriamo un'altra ridondanza?

## 2. I vincoli nuovi dell'eliminazione delle gerarchie

**Il caso.**
- Quando eliminiamo una gerarchia nascono vincoli che nello schema E-R erano garantiti dalla gerarchia stessa.
  - Se accorpiamo le figlie nel padre con un attributo tipo: per esempio, l'esito del controllo c'è solo per le missioni di ingresso e di uscita, e le dimensioni solo per i pallet.
  - Se teniamo solo le figlie: per esempio, il codice di una cella deve essere diverso da quello di ogni baia.
- Nel nostro schema sono 27, da tutte e dieci le gerarchie.
- Nell'esempio di progetto che abbiamo visto non compaiono.

**Domande.**
1. Dobbiamo scrivere questi vincoli nel progetto, o basta la scelta per ogni gerarchia con la sua motivazione?
2. Se vanno scritti, dove li mettiamo?
   - nell'elenco dei vincoli non esprimibili, insieme a quelli dello schema concettuale;
   - oppure con la traduzione, insieme ai vincoli di dominio, di chiave e di integrità referenziale dello schema logico.
