# Vision 2027 — p4radigm: la strada per la cura

> **Versione per la finale**, aggiornata con il report «Milano: accessibilità urbana, mobilità e ambiente» (21/11/2026) e con i suoi MVP.
> Dettagli su business case, indicatori e scenari: `team/vision-2027-pilastri.md`.
>
> **Etichette:**
> - **[KIT]** scritto nel kit della sandbox;
> - **[TEAM]** codice o test nella nostra repo, da confermare in console;
> - **[SIM]** simulazione;
> - **[2027]** proposta per il pilota;
> - **[REPORT]** dato preso dal report, fonte citata lì e non riaperta da noi.

---

## In una frase

> **Le stazioni sono accessibili. I viaggi non sempre.**
> Nel 2027 l'ASST e il Comune lavorano insieme. L'agente del Comune dice se un appuntamento è raggiungibile per quella persona, oggi. Gli agenti dell'ASST, se non lo è, **spostano l'appuntamento** prima che la persona rinunci alla cura.

## Sintesi (130 parole)

Milano ha una delle reti di trasporto più estese d'Italia e molti dati pubblici. Il problema, dice il report, **non è la mancanza di dati ma la loro frammentazione**: ATM conosce gli ascensori, ARPA l'aria, il Comune le strade, ISTAT le persone. Nessuno risponde alla domanda di chi deve andare a una visita: *«ce la faccio ad arrivare, io, domani alle 15?»*

Proponiamo due agenti con due mestieri diversi:
- **l'Agente Percorsi del Comune** mette insieme ascensori, fermate, barriere segnalate e caldo, e dice cosa è verificato e cosa no;
- **gli agenti dell'ASST** (i cinque che abbiamo costruito in gara) usano quella risposta per scegliere o spostare l'appuntamento, dentro la priorità decisa dal medico.

Regola: *prima sicuri, poi raggiungibili, poi scelti, poi più sostenibili.* Pilota di 90 giorni nel Municipio 8, dove la vulnerabilità sociale incontra il trasporto più debole.

---

## 1. Il problema a Milano, e chi lo vive

### 1.1 I numeri della slide 1

| Fatto | Fonte | Stato | Perché conta per una visita |
|---|---|---|---|
| Nel 2025 **tutte le stazioni metro** nel Comune hanno raggiunto l'accessibilità motoria; a febbraio 2026 sono entrati in servizio **43 nuovi ascensori e 28 montascale** | Comune (Report Mobilità 2025), ATM | [REPORT]; coerente con la nostra ricerca (comunicato ATM, febbraio 2026) | **Un solo impianto guasto** basta a interrompere un viaggio. «Accessibile» riguarda la stazione, non il viaggio intero. |
| **65 taxi attrezzati su 5.243 licenze**; delle 50 nuove licenze riservate a veicoli accessibili, 10 assegnate | Comune, 2025 | [REPORT]; una nostra ricerca riportava 13 veicoli in più, quindi **da riconciliare** | Il piano B di chi è in carrozzina è scarso: va organizzato in anticipo, non all'ultimo minuto. |
| **66 giorni oltre il limite di PM10** a viale Marche nel 2025, contro i 35 consentiti | Legambiente, Mal'Aria 2026 | **Verificato** | Nei giorni critici chi è fragile vorrebbe muoversi meno, ma la visita è fissata. |
| Caldo estremo: **18 distretti ad alta vulnerabilità (23% della popolazione)**, dove il rischio di emergenze cardiovascolari aumenta del **22%** (studio su 64.881 emergenze). Tra i più vulnerabili Buenos Aires–Porta Venezia e Loreto–Casoretto | Politecnico–AREU (DEIB) | [REPORT] | **Il caldo è un tema sanitario.** Spostare una visita al mattino in un giorno di allerta è una decisione di servizio, non un consiglio clinico. |
| **Transport poverty**: Quarto Oggiaro–Vialba–Musocco, Bovisasca, Figino, Quinto Romano, Baggio, Barona, Chiaravalle tra le zone dove alta vulnerabilità sociale coincide con basso accesso al trasporto pubblico | Transform Transport / Politecnico | [REPORT] | Chi abita lì impiega di più ad arrivare a una visita e ha meno alternative. |
| Corse giornaliere 2016-2024: **metro +33%**, ma **tram −19%, filobus −17%, bus −15%** | TRASPOL, Politecnico | [REPORT] | Pesa di più dove la metro non c'è. |
| **57% delle donne** contro il 28% degli uomini ha paura a camminare da sola di notte; il 20,2% delle donne non esce la sera per paura | Percorso partecipativo del Comune, 2024 | [REPORT]; il Comune precisa che percezione e reati non coincidono | Un appuntamento tardo pomeriggio d'inverno può significare un rientro col buio. |
| **Non esiste un dataset pubblico dei marciapiedi** (larghezza, gradini, rampe, ostacoli) | Report | [REPORT] | È il dato mancante più importante. Le segnalazioni dei pazienti possono aiutare a costruirlo. |

### 1.2 Chi lo vive (criterio 1 della giuria)

- **Persone in carrozzina o con deambulatore**: per loro il viaggio è una catena (mezzo, fermata, ascensore, attraversamento, marciapiede, ingresso) e basta un anello rotto.
- **Anziani** nei quartieri vulnerabili al caldo e lontani dalla metro.
- **Donne e lavoratori** che rientrano la sera.
- **Caregiver**, che organizzano il viaggio di un'altra persona.

### 1.3 Perché proprio il viaggio verso la cura

Il report porta come esempio del problema «orizzontale» proprio questo: *«raggiungi questa visita medica in carrozzina evitando caldo, ascensori guasti e tratti pedonali problematici»*. È il nostro caso.

| Un viaggio qualunque | Il viaggio verso una visita |
|---|---|
| Se salta, si rimanda | Se salta, la priorità clinica scade e il posto va perso. In Lombardia circa una visita prenotata su dieci non avviene: dato regionale dichiarato alla stampa, da verificare |
| Un navigatore cambia **strada** | Solo chi gestisce l'agenda può cambiare **orario, sede o giorno** |
| Spesso deciso all'ultimo minuto | **Noto in anticipo**: si può controllare il giorno prima |
| Fatto spesso da persone autonome | Fatto spesso da persone **fragili** |

---

## 2. Dagli MVP del report alla nostra Vision

Il report propone sette MVP. Non li rifacciamo tutti, e non cambiamo progetto: **li colleghiamo al percorso di cura che abbiamo già costruito.**

| MVP del report | Cosa ne facciamo | Perché | Priorità |
|---|---|---|---|
| **Accessible Journey Agent** | Diventa l'**Agente Percorsi del Comune**. Il CUP gli chiede, per ogni offerta: «questa visita è raggiungibile per questa persona?» | È il cuore: senza questa risposta l'ASST non sa se l'appuntamento è utilizzabile | **1** |
| **Mobility Recovery Agent** | Diventa il **controllo del giorno prima**. A differenza del report, **interviene prima della partenza** e può spostare l'appuntamento, non solo il percorso | È la nostra differenza: «un navigatore cambia strada, noi cambiamo l'appuntamento» | **2** (dipende dai dati ATM in tempo reale) |
| **Barrier Reporting Agent** | Dopo la visita il paziente segnala l'ostacolo trovato; l'agente prepara la segnalazione per il Comune e aggiorna lo stato della sede | Il report lo indica come il più facile da dimostrare. Per il Comune vale doppio: dati precisi sulle barriere vicino ai luoghi di cura | **2** |
| **Heat-Safe Route Agent** | Diventa la **scelta dell'orario**: con un'allerta caldo si propongono gli orari del mattino e lo Spazio Fresco più vicino alla sede | Spostare la visita protegge più che cercare l'ombra lungo la strada | **3** |
| **Night Mobility Agent** | Solo un **vincolo di orario** («non dopo le 17»). Mai etichettare un percorso o un quartiere come «sicuro» | Rischio di stigmatizzare i quartieri, segnalato dal report stesso | vincolo semplice |
| **Transport Poverty Monitor** | Dopo il pilota diventa il **monitor della raggiungibilità delle cure** per ASST e Comune: in quali zone le visite saltano per motivi di viaggio, solo dati aggregati | Forte per le politiche pubbliche (criterio 3), ma non serve per partire | dopo il pilota |
| **Urban Exposure Agent** | **Non lo facciamo** | I modelli ambientali per tratto di strada sono troppo incerti per decisioni su persone fragili | scartato |

### 2.1 L'architettura: due mestieri, due titolari

```
          cittadino
              │
   ┌──────────▼──────────┐   chiede: zona di partenza, sede, ora,    ┌─────────────────────────┐
   │   Agenti dell'ASST  │   esigenza funzionale ("senza scale")     │ Agente Percorsi         │
   │ medico · CUP ·      │ ─────────────────────────────────────────►│ del Comune              │
   │ ospedale ·          │                                           │ GTFS · impianti ATM ·   │
   │ specialista ·       │ ◄─────────────────────────────────────────│ barriere segnalate ·    │
   │ consultorio         │   risponde: verificato / probabile /      │ allerte caldo e aria ·  │
   └──────────┬──────────┘   non verificabile, tratto per tratto      │ Spazi Freschi           │
              │                                                       └────────────▲────────────┘
     registro delle prenotazioni                                                   │
                                                                  segnalazioni dei pazienti
```

- **L'ASST decide l'appuntamento.** Priorità, agende, consenso e registro restano suoi.
- **Il Comune risponde sul viaggio.** Dati di mobilità, barriere, Spazi Freschi e allerte sono suoi.
- **All'Agente Percorsi non arriva nessun dato sanitario.** Riceve una zona (il quartiere, non l'indirizzo), una sede, un orario e un'esigenza funzionale. Non sa per quale visita, né perché.
- **L'Agente Percorsi del Comune serve anche altri servizi** (anagrafe, scuole, servizi sociali). Per il Comune è un investimento che si riusa, e questo risponde alla domanda della giuria: *«il Comune potrebbe davvero metterlo in servizio?»*

Nella sandbox della gara ogni ASST ha esattamente cinque agenti, uno per ruolo [KIT]: un sesto agente non si può pubblicare. Per questo l'Agente Percorsi è [2027], e in finale lo mostriamo come simulazione.

---

## 3. Le due facce dell'ambiente

| | **L'ambiente che colpisce il cittadino** | **L'impatto del viaggio sull'ambiente** |
|---|---|---|
| Cosa | Caldo, smog, nubifragi | Emissioni e chilometri |
| Peso nella regola | Livello 2: **raggiungibile in sicurezza** | Livello 4: **più sostenibile, a parità** |
| Prova a Milano | 18 distretti vulnerabili al caldo, con rischio cardiovascolare +22% [REPORT]; 66 giorni oltre il limite di PM10 | Viaggi a vuoto evitati (si misurano); chilometri e mezzo usato (si stimano) |

**Per chi è fragile l'ambiente non è un dato di sostenibilità: è una condizione per riuscire ad arrivare.**

---

## 4. La regola per le decisioni

> **Prima sicuri, poi raggiungibili, poi scelti, poi più sostenibili.**

1. **Sicuri.** Protocollo, priorità e scadenza decisi dal medico non si toccano. Una red flag va all'emergenza, subito. Non si propone un viaggio con un'allerta rossa sul percorso.
2. **Raggiungibili.** Un'offerta con un tratto **non verificabile** per chi ha chiesto «senza scale» non va per prima. Se è l'unica entro la priorità, si propone dicendolo e si coinvolge l'operatore.
3. **Scelti.** Tra le offerte valide decide il cittadino. Gli diciamo da dove viene ogni informazione e **cosa non abbiamo potuto verificare**.
4. **Più sostenibili.** A parità delle condizioni precedenti, si propone prima l'opzione con meno auto e meno chilometri. Le altre restano visibili.

**Il caso in cui rinunciamo all'opzione più verde.** Una persona in carrozzina, ascensore guasto alla stazione di cambio: l'alternativa è il taxi attrezzato. Si propone il taxi, organizzato in anticipo dall'operatore, perché i taxi attrezzati sono pochi.

**Mai consigli clinici.** Non diciamo «con il caldo lei è a rischio». Diciamo «domani è prevista un'allerta caldo nel pomeriggio: vuole spostare la visita al mattino?», e la persona decide. Il report lo indica come rischio etico, e il kit lo vieta (`no_clinical_advice`).

**Tre stati, sempre.** Ogni tratto del viaggio è **verificato**, **probabile** o **non verificabile**. Il report pone questo come primo principio, ed è lo stesso che applichiamo alle ricevute in gara: *mai comunicare un fatto che il registro non ha confermato.*

---

## 5. La demo per la giuria — Lucia, Quarto Oggiaro

> **SIMULAZIONE.** L'Agente Percorsi del Comune, lo stato degli impianti e le allerte non esistono nella sandbox. Va detto.

**Lucia**, 72 anni, si muove in carrozzina e abita a Quarto Oggiaro, una delle zone con meno trasporto pubblico secondo il report. Ha una **visita fisiatrica con priorità D** domani alle 15:00. Per arrivarci deve prendere un bus e poi la metro, con un cambio.

> **1. CUP → Lucia** *(il giorno prima, ore 18:00)*: Buonasera Lucia, sono l'assistente automatico del centro prenotazioni. Per parlare con una persona scriva «operatore». Ho fatto controllare il viaggio di domani dal servizio percorsi del Comune:
> – l'ascensore della stazione dove cambia linea risulta **fuori servizio** (dato ATM delle 17:45);
> – domani pomeriggio è prevista un'**allerta caldo**.
>
> **2. CUP → Lucia:** Ecco tre possibilità, tutte entro la data indicata dal suo medico:
> **A)** stessa visita, **domani alle 9:30**, in un'altra sede raggiungibile con un solo bus accessibile. La fermata è a 150 metri dall'ingresso;
> **B)** **dopodomani alle 10:00**, nella sede di sempre, se l'ascensore torna in funzione. Ve lo confermo domani sera;
> **C)** tenere le 15:00 con un **taxi attrezzato**, organizzato dall'operatore. Sono pochi: va prenotato stasera.
> Quale preferisce?
>
> **3. Lucia → CUP:** La A. Il marciapiede dalla fermata è a posto?
>
> **4. CUP → Lucia:** La fermata e il bus sono **verificati** come accessibili. Il marciapiede tra fermata e ingresso è **non verificabile**: a Milano non esiste ancora un elenco aggiornato dei marciapiedi. Se trova un ostacolo me lo scriva: lo segnalo al Comune.
>
> **5. Lucia → CUP:** Va bene, la A.
>
> **6. CUP → Lucia:** Visita **confermata dal registro**: domani alle 9:30, via Esempio 12, piano terra. La visita delle 15:00 è annullata e il posto torna disponibile per un altro paziente. Domani, se c'è un problema, risponda «aiuto».
>
> **7. Lucia → CUP** *(il giorno dopo, 10:40)*: Fatto. Davanti all'ingresso c'era un paletto, sono passata a fatica.
>
> **8. CUP → Lucia:** Grazie Lucia. Ho preparato la segnalazione per il Comune: via Esempio 12, paletto davanti all'ingresso, 10:40. Ho segnato la sede come «ostacolo segnalato» per i prossimi pazienti, finché non viene verificata.

| Messaggio | Cosa dimostra | Criterio |
|---|---|---|
| 1 | Dice chi è, come avere una persona, da dove vengono i dati e di quando | 4 Trasparenza |
| 2 | **Non cambia strada: cambia appuntamento**, entro la priorità; il taxi (meno verde) è valido | 2 Impatto, regola |
| 4 | Verificato e non verificabile, detti chiaramente | 4 Trasparenza |
| 6 | Conferma solo dal registro; il posto liberato va a un altro paziente | 3 Fattibilità |
| 8 | Il problema di una persona diventa un dato per il Comune | 3 Fattibilità (il Comune), 1 Milano |

---

## 6. Cosa dimostriamo oggi e cosa verifichiamo nel 2027

| Oggi, nella sandbox della gara | Nel pilota 2027 |
|---|---|
| Cinque agenti che coordinano ricetta, prenotazione, check-in e referto, anche tra ASST e con il consenso [KIT, TEAM] | Agenti collegati alle agende vere dell'ASST |
| Sedi con indirizzi reali di Milano e coordinate, dal dataset del Comune [KIT] | Agente Percorsi del Comune su GTFS DS929, stato degli impianti ATM e Spazi Freschi |
| Vincoli di orario, giorni e carrozzina nelle ricerche tra ASST [TEAM, in parte: l'ospedale fallisce 8 controlli] | Controllo del giorno prima e spostamento della visita |
| Offerte ancora valide quando il cittadino decide: 2 ricevute su 61 conferme prima della correzione, 19 su 21 percorsi prenotati in simulazione dopo [TEAM] | Segnalazioni delle barriere al Comune |
| Nessuna prenotazione comunicata senza la conferma del registro [KIT, TEAM] | Effetto sulle **visite avvenute, gruppo per gruppo** |

### 6.1 Prototipo per la finale (facoltativo, solo se gli sviluppatori hanno 2-3 ore)

Un piccolo **Agente Percorsi simulato** in `tools/`, fuori dalla sandbox. Dati: GTFS DS929 scaricato una volta, coordinate delle sedi già presenti nel kit, lo stato di un ascensore scritto a mano (**simulato**, e dichiarato).

Risponde a «da questa zona a questa sede, alle 15, senza scale» con la fermata accessibile più vicina, i metri a piedi e i tratti nei tre stati.

Bastano **3 casi preparati** (uno verificato, uno con un impianto guasto, uno non verificabile). Se non c'è tempo, la demo resta la conversazione della sezione 5. La roadmap del report (GTFS → punteggio → stato degli impianti → interfaccia → test su 20-30 itinerari) è per il pilota, non per oggi.

---

## 7. Pilota 2027: 90 giorni nel Municipio 8

**Perché il Municipio 8.** Quarto Oggiaro–Vialba–Musocco è tra le zone più critiche dell'indice che incrocia accessibilità e vulnerabilità [REPORT]. È il posto dove il viaggio verso la cura pesa di più, ed è la risposta più forte alla domanda «chi lo vive?».

In alternativa, un **confronto tra due zone**: una povera di trasporti (Municipio 8) e una vulnerabile al caldo (Loreto–Casoretto o Buenos Aires–Porta Venezia, a cavallo dei Municipi 2 e 3). Così il pilota mette alla prova i due problemi principali.

Durata e dimensioni sono ipotesi progettuali.

| Chi | Cosa porta | Stato |
|---|---|---|
| **Comune e Municipio 8** | **Agente Percorsi** (titolare); Portale del Dato (GTFS DS929, incidenti, Spazi Freschi); canale per le segnalazioni delle barriere; servizi per la disabilità; sportelli del Municipio come canale assistito | possibile partner |
| **ASST del territorio** | Agende, prenotazioni, operatori CUP; titolare dei dati sanitari | possibile partner |
| **ATM** | Stato degli impianti: è pubblico nell'app, ma un accesso per altri sistemi **non risulta documentato** | da negoziare |
| **ARPA Lombardia** | Qualità dell'aria (open data regionali) | fonte pubblica |
| **Associazioni** (per esempio LEDHA) e **AREU** | Test con le persone; vulnerabilità al caldo | possibili partner |

**Nessuna collaborazione è confermata.**

**Tre funzioni:**
1. **Offerta raggiungibile.** Il CUP chiede all'Agente Percorsi e ordina le offerte con la regola.
2. **Controllo del giorno prima.** Impianti, allerte e annulli; se serve, propone di spostare la visita.
3. **Segnalazione delle barriere.** Dal paziente al Comune; la sede viene aggiornata.

**Indicatori principali** (elenco completo nella sezione 8.3 di `vision-2027-pilastri.md`):
- **visite avvenute** ÷ prenotazioni;
- prenotazioni **entro la priorità**;
- **mancate presentazioni**;
- **viaggi a vuoto**;
- **spostamenti proposti** nei giorni di allerta o di guasto, e quanti accettati;
- **falsi «verificato»** (tratti dichiarati verificati e trovati impraticabili), che il report chiama «falsi positivi critici»: **obiettivo zero**;
- **segnalazioni** inviate e risolte;
- **comprensione** dei messaggi.

**Tutti gli indicatori si calcolano per gruppo** (carrozzina o deambulatore, oltre 75 anni, lingua diversa dall'italiano, canale assistito). **Se un gruppo peggiora, la funzione si ferma.**

**Si interrompe subito** in quattro casi:
- un falso «verificato» che mette a rischio una persona;
- una prenotazione comunicata senza la conferma del registro;
- un dato sanitario arrivato all'Agente Percorsi;
- un dato condiviso senza consenso.

---

## 8. Governance e trasparenza (criterio 4)

- **L'agente si presenta** e dice come raggiungere una persona.
- **Dice da dove viene ogni dato, di quando è e cosa non riesce a verificare.**
- **Le decisioni importanti restano a una persona.** Il medico decide priorità e ricetta. L'emergenza va a un servizio umano. L'operatore gestisce taxi attrezzato, casi senza alternative e richieste di «aiuto». Il cittadino sceglie sempre.
- **Dati minimi e separati.** L'ASST tiene i dati sanitari; il Comune vede solo zona, sede, orario ed esigenza funzionale. Si chiede «serve un accesso senza scale?», mai «che disabilità ha?»: il GDPR tratta i dati sanitari come categoria particolare.
- **Niente quartieri etichettati come «pericolosi».** Per la sera c'è solo un vincolo di orario scelto dalla persona.
- **Registro delle decisioni** per ogni percorso: cosa è stato proposto, perché, con quali dati.
- **AI Act.** Un sistema che aiuta ad accedere a servizi pubblici essenziali potrebbe essere classificato «ad alto rischio». Gli obblighi relativi sono spostati a dicembre 2027: progettiamo già con supervisione umana e documentazione. **Da verificare con un legale.**

---

## 9. Scaletta: 6 slide, 9 minuti

| # | Titolo | Messaggio centrale | Prova | Criteri | Tempo |
|---|---|---|---|---|---|
| 1 | **Le stazioni sono accessibili. I viaggi non sempre.** | Milano ha i dati e le infrastrutture, ma sono frammentati. Chi va a una visita paga la catena rotta. | 4 numeri: metro tutta accessibile ma 65 taxi attrezzati su 5.243; 66 giorni di PM10; caldo +22% di emergenze cardiovascolari nei distretti vulnerabili; Quarto Oggiaro | 1 | 1:15 |
| 2 | **Un navigatore cambia strada. Noi cambiamo l'appuntamento.** | Due agenti, due titolari: il Comune sul viaggio, l'ASST sull'appuntamento. La regola in 4 livelli. | Schema 2.1; le due facce dell'ambiente | 2, 3, 4 | 1:30 |
| 3 | **Lucia, Quarto Oggiaro** | Come funziona per una persona. | Demo, messaggi 1-8, **simulazione** | 2, 4, 5 | 2:00 |
| 4 | **Cosa abbiamo già costruito** | I mattoni funzionano in gara. | Cinque agenti; 2/61 → 19/21 in simulazione; un percorso vero con check-in, se disponibile; prototipo 6.1, se fatto | 3 | 1:15 |
| 5 | **Pilota 2027 nel Municipio 8** | Tre funzioni, chi fa cosa, cosa misuriamo, quando ci fermiamo. | Tabella dei partner; indicatori per gruppo; obiettivo zero falsi «verificato» | 3, 2 | 1:30 |
| 6 | **Chi decide e cosa vede il cittadino** | Trasparenza e persone al posto giusto. | Tre stati; dati separati tra ASST e Comune; decisioni umane | 4 | 1:00 |
| | | | | **Totale** | **8:30** + 30 s di margine |

**Apertura (30 secondi):**

> «Nel 2025 Milano ha reso accessibili tutte le sue stazioni della metro. Eppure domani Lucia, in carrozzina, da Quarto Oggiaro, rischia di non arrivare alla sua visita: l'ascensore dove cambia linea è guasto, nel pomeriggio ci saranno 34 gradi, e in tutta Milano ci sono 65 taxi attrezzati. Un navigatore le cambierebbe strada. Noi pensiamo che il servizio sanitario debba fare di più: cambiare l'appuntamento.»

---

## 10. Domande difficili

1. **«Perché non fate semplicemente un Accessible Journey Agent?»**
   Perché per la maggior parte dei viaggi il problema si risolve cambiando strada, e lì app e algoritmi esistono già. Per una visita medica, la soluzione migliore spesso è **cambiare l'orario o la sede**, e questo può farlo solo chi gestisce l'agenda. Per questo l'Agente Percorsi è del Comune e la decisione è dell'ASST.

2. **«Il Comune non gestisce le prenotazioni sanitarie. Come può metterlo in servizio?»**
   Il Comune mette in servizio ciò che è suo: l'Agente Percorsi, costruito sui suoi dati e riusabile per anagrafe, scuole e servizi sociali. In cambio riceve segnalazioni precise sulle barriere vicino ai luoghi di cura, il dato che oggi manca (non esiste un dataset dei marciapiedi).

3. **«Se dite "verificato" e poi c'è una buca?»**
   È il rischio più grave, e lo misuriamo: falsi «verificato», obiettivo zero, e il pilota si ferma se uno mette a rischio una persona. Per questo «verificato» vale solo per ciò che ha una fonte e una data. Il marciapiede, oggi, è «non verificabile» per definizione.

4. **«Spostare una visita per il caldo non è un consiglio clinico?»**
   No. Informiamo dell'allerta e offriamo una scelta; la priorità clinica non cambia e decide la persona. Il dato Politecnico–AREU ci dice dove proporlo, non cosa diagnosticare.

5. **«Non state profilando i quartieri poveri?»**
   Usiamo le zone solo per **mettere più servizio dove ce n'è meno**, e solo con dati aggregati. Nessun quartiere viene etichettato come pericoloso: la sera è un vincolo scelto dalla persona.

---

## 11. Dati: stato della verifica

| Dato | Stato | Cosa fare |
|---|---|---|
| Tutte le stazioni metro accessibili nel 2025; 43 ascensori e 28 montascale a febbraio 2026 | [REPORT], coerente con la nostra ricerca | **Sostituisce il 77,7%** della versione precedente, ormai superato |
| 65 taxi attrezzati su 5.243 licenze; 10 delle 50 licenze riservate assegnate | [REPORT]; un'altra fonte parlava di 13 | Aprire la fonte del Comune e scegliere un solo numero |
| 66 giorni oltre il limite di PM10, viale Marche | **Verificato** (Legambiente, Mal'Aria 2026) | Usabile |
| 18 distretti, 23% della popolazione, +22% rischio cardiovascolare | [REPORT], [DEIB Politecnico](https://www.deib.polimi.it/ita/notizie/dettagli/1362) | Aprire la notizia e citarla con la data |
| Transport poverty a Quarto Oggiaro e nelle altre zone | [REPORT], [Transform Transport](https://transformtransport.org/research/inclusive-mobility/transport-poverty-accessibility-to-public-transport-and-social-vulnerability-in-milan/) | Aprire prima di presentare il Municipio 8 |
| Tram −19%, filobus −17%, bus −15% (2016-2024) | [REPORT], [TRASPOL](https://www.traspol.polimi.it/wp-content/uploads/2024/12/TRASPOL-2024_1-Rapporto-TP-Milano-Superficie-2016-2024.pdf) | Usabile con la fonte |
| 57% donne contro 28% uomini con paura di notte | [REPORT], Comune 2024 | Citare con la precisazione del Comune |
| 116 Spazi Freschi | **Verificato** | Usabile |
| GTFS DS929 sul Portale del Dato | [REPORT], [dataset](https://dati.comune.milano.it/dataset/ds929-orari-del-trasporto-pubblico-locale-nel-comune-di-milano-in-formato-gtfs) | Per il prototipo 6.1 |
| API ATM sullo stato degli impianti | **Non documentata** (report e nostra ricerca) | Dirlo: è una dipendenza da negoziare |
| Circa 10% di mancate presentazioni in Lombardia | Dichiarazione alla stampa | Citare come «dato regionale dichiarato» |
| 9.853 infortunati stradali, PM2.5 a 20 µg/m³ | **Non ritrovati** | Non usarli nella slide 1: i numeri sopra bastano |

Da questo ambiente non si aprono i siti istituzionali: apri le fonti da un computer normale prima della finale.

---

## 12. Prima del pitch

1. **Interviste rapide a 5-10 persone** con mobilità ridotta, anziani o caregiver: *«Negli ultimi dodici mesi, quale ostacolo ti ha fatto arrivare tardi, rinunciare o rimandare una visita medica?»* Due frasi vere sulla slide 1 valgono più di un numero.
2. **Aprire le fonti della sezione 11**, soprattutto taxi, AREU e Transform Transport.
3. **Chiedere agli sviluppatori**: un percorso vero con check-in per la slide 4, e se il prototipo 6.1 è fattibile in 2-3 ore.

---

## Appendice: cosa abbiamo imparato in gara (prove per la slide 4)

| Cosa abbiamo visto in console | Numero | Regola che ne abbiamo tratto |
|---|---|---|
| Il registro rispondeva in 7-9 minuti | ogni passaggio costava 6-9 ore di priorità | Meno passaggi: il medico prescrive al primo turno |
| Lo slot era già passato quando il cittadino decideva | 2 ricevute su 61 conferme | Offrire solo ciò che sarà ancora valido: da 14 a 19 percorsi prenotati su 21 rigiocati |
| Il CUP chiedeva a 25 strutture partner | 550 ricerche, 1 offerta arrivata a un cittadino | Al massimo 6 partner, verificati |
| Testo libero non capito | 11 percorsi su 12 fermi | Capire le persone come parlano |
| Preferenze di giorno e genere dette a parole | 14 e 13 rifiuti nei 39 percorsi falliti esportati | Ascoltare anche ciò che non è un campo |
| Dolore al petto nel primo messaggio | 25 emergenze su 25, una sola escalation ciascuna | Sulla red flag decide una persona |
