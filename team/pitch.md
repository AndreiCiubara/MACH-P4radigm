# Vision 2027 — p4radigm: la strada per la cura

> **Versione per la finale.** Sostituisce la vision precedente.
> I dettagli su pilota, indicatori, business case e scenari sono in `team/vision-2027-pilastri.md`.
>
> **Come leggere le etichette:**
> - **[KIT]**: è scritto nel kit pubblico della sandbox.
> - **[TEAM]**: c'è codice o un test nella nostra repo, da confermare in console.
> - **[SIM]**: simulazione.
> - **[2027]**: proposta per il pilota.
>
> I dati su Milano hanno uno stato di verifica: vedi la sezione 11.

---

## In una frase

> **Un navigatore può cambiare strada. Solo chi gestisce l'agenda può cambiare l'appuntamento.**
> Nel 2027 l'ASST prenota visite che il cittadino può davvero raggiungere: con l'ascensore che funziona, all'ora meno calda e lontano dai sottopassi allagati. Se il viaggio diventa impossibile, è il servizio a spostare la visita, non il cittadino a rinunciarci.

## Sintesi (120 parole)

A Milano accessibilità, mobilità e ambiente si incontrano nello stesso tragitto. Una stazione può avere l'ascensore, ma l'ascensore può essere guasto. Un percorso a piedi può essere accessibile, ma impraticabile con 34 gradi. Per uno spostamento qualunque, chi non ce la fa rinuncia. **Per una visita medica, rinunciare significa perdere la cura.**

La nostra ASST di cinque agenti tiene già l'agenda, la priorità decisa dal medico e il registro delle prenotazioni. Nel 2027 aggiunge le **condizioni del viaggio**: accessibilità della sede e degli impianti, allerte di caldo e di pioggia, orari sicuri per chi teme il rientro col buio.

Una regola decide quando le condizioni cambiano: *prima sicuri, poi raggiungibili, poi scelti, poi più sostenibili.* Proponiamo un pilota di 90 giorni nel Municipio 9, con il Comune come partner per dati e segnalazioni.

---

## 1. Il problema a Milano, e chi lo vive

### 1.1 Tre problemi che si incontrano nello stesso tragitto

| | Il dato | Stato della verifica | Cosa significa per chi va a una visita |
|---|---|---|---|
| **Accessibilità** | **77,7%** delle stazioni M1-M3 accessibili con ascensore e/o montascale, fine 2024 (Carta della Mobilità ATM 2025, p. 71) | **Non ritrovato** nella ricerca, e altre fonti danno numeri diversi. ATM ha comunicato a febbraio 2026 che tutte le stazioni mancanti della M1 sono state rese accessibili. **Usare il dato con la data, oppure sostituirlo** (vedi 11) | Anche in una rete quasi tutta accessibile, **un solo impianto guasto** interrompe il viaggio. ATM pubblica lo stato in tempo reale, ma nessuno lo collega all'appuntamento. |
| **Mobilità e sicurezza** | **9.853** infortunati stradali a Milano nel 2025, circa il **32%** pedoni, ciclisti e mobilità leggera (Portale del Dato del Comune) | **Da verificare** sul Portale del Dato: la ricerca non l'ha ritrovato | Per un anziano a piedi o una persona in carrozzina, l'ultimo tratto tra fermata e ambulatorio è un rischio. |
| **Ambiente** | **66 giorni** oltre il limite giornaliero di PM10 nel 2025 alla centralina di viale Marche, seconda in Italia (Legambiente, Mal'Aria 2026). Il limite di legge è 35 giorni l'anno. | **Verificato** nella ricerca. Legambiente attribuisce il miglioramento del 2025 soprattutto al meteo | Nei giorni di smog o di caldo chi è più fragile preferisce non uscire o uscire in certi orari, ma la visita è fissata. |
| Ambiente | **116 Spazi Freschi** mappati dal Comune nel giugno 2026, nei 9 Municipi | **Verificato** nella ricerca | Esistono, ma nessuno li collega all'ora e al luogo della visita. |
| Ambiente | Isola di calore di circa **+2 °C** rispetto alle aree rurali (Piano Aria e Clima); rischio di allagamento del Seveso a **Niguarda, Istria e Isola** | **Da verificare** sulle pagine del Comune | Un nubifragio rende impraticabili sottopassi e strade proprio il giorno della visita. |

### 1.2 Chi lo vive (criterio 1 della giuria)

- **Persone con mobilità ridotta**: dipendono da un ascensore, da un marciapiede senza buche e da un accompagnatore.
- **Anziani soli**: caldo, attraversamenti, percorsi lunghi.
- **Chi lavora a turni o rientra la sera**: l'indagine della Statale del giugno 2026 (oltre 3.500 partecipanti, campione universitario) riporta insicurezza percepita sui mezzi in orario serale. **Da verificare.**
- **Caregiver**: organizzano il viaggio di un'altra persona.

### 1.3 Perché proprio il viaggio verso la cura

| Un viaggio qualunque | Il viaggio verso una visita |
|---|---|
| Se salta, si rimanda | Se salta, la priorità clinica scade e lo slot va perso. In Lombardia una visita prenotata su dieci non avviene: dato regionale dichiarato alla stampa, da verificare |
| Un navigatore cambia **strada** | L'ASST può cambiare **orario, sede o giorno** entro la priorità, e nessun navigatore può farlo |
| Si decide all'ultimo minuto | L'appuntamento è **noto in anticipo**: si può controllare il giorno prima |
| Chi lo fa è spesso giovane e autonomo | Chi lo fa è spesso **fragile** |

**Non rifacciamo l'app di ATM né la mappa del Comune.** Le colleghiamo all'unico momento in cui si può ancora cambiare qualcosa: quando si sceglie, o si sposta, l'appuntamento.

---

## 2. L'ambiente ha due facce

| | **L'ambiente che colpisce il cittadino** | **L'impatto del viaggio sull'ambiente** |
|---|---|---|
| Cosa | Caldo, smog, nubifragi | Emissioni e chilometri del viaggio |
| Peso nella regola | Livello 2: **raggiungibile in sicurezza** | Livello 4: **più sostenibile, a parità** |
| Esempio | Allerta caldo: si propone l'orario del mattino a chi l'ha chiesto | Due sedi valide: prima quella servita dalla metro |
| Si misura | Spostamenti proposti nei giorni di allerta e accettati | Viaggi a vuoto evitati (misurati); chilometri e mezzo (stimati) |

Questa distinzione è il cuore della proposta. **Per chi è fragile l'ambiente non è un dato di sostenibilità: è una condizione per riuscire ad arrivare.**

---

## 3. La regola per le decisioni

> **Prima sicuri, poi raggiungibili, poi scelti, poi più sostenibili.**

1. **Sicuri.** Protocollo, priorità e scadenza decisi dal medico non si toccano. Su una red flag si va all'emergenza, subito. Non si propone un viaggio con un'allerta meteo rossa sul percorso.
2. **Raggiungibili.** Una sede senza accesso per chi l'ha chiesto, un percorso con un impianto guasto o un orario fuori dalla fascia dell'accompagnatore **non sono offerte valide**.
3. **Scelti.** Tra le offerte valide decide il cittadino, informato. Il servizio dice anche **cosa non è riuscito a verificare**.
4. **Più sostenibili.** A parità, prima l'opzione con meno auto e meno chilometri, e lo si dice. Le altre restano visibili.

**Quando rinunciamo all'opzione più verde.** Una persona in carrozzina può raggiungere la visita in metro solo cambiando in una stazione con l'ascensore guasto. L'alternativa è il taxi accessibile. Si sceglie il taxi: il livello 2 vince sul livello 4.

**Cosa non facciamo mai: consigli clinici.** Non diciamo «con lo smog lei è a rischio». Diciamo «domani c'è un'allerta caldo: vuole spostare la visita al mattino?» e la decisione resta al cittadino. Lo vieta la regola del kit (`no_clinical_advice`) e lo chiede il buon senso.

---

## 4. Come cambia il servizio: problema per problema

| Problema a Milano | Cosa fa il servizio | Agenti | Dato necessario | Stato |
|---|---|---|---|---|
| **Ascensore o montascale guasto** sul percorso | Il giorno prima controlla gli impianti sul tragitto; se uno è fuori servizio propone un altro orario, un'altra sede o un percorso con un'altra linea | CUP, struttura | Stato degli impianti ATM in tempo reale (esiste nell'app; accesso per altri sistemi da verificare) | [2027] |
| **Sede o percorso senza accesso** | L'offerta riporta indirizzo, Municipio e accessibilità in tre stati: verificata, dichiarata, sconosciuta. Mai «accessibile» senza un dato | CUP, struttura | Indirizzi del Comune (già nella sandbox [KIT]); campo `accessibility` del registro [KIT]; rilevazione delle sedi [2027] | [KIT] + [2027] |
| **Marciapiedi, paletti, rampe mancanti** | Il cittadino scrive «c'era un ostacolo davanti all'ingresso»: il servizio prepara una **segnalazione tracciabile** al Comune, con luogo e foto se c'è, e aggiorna lo stato della sede | CUP → Comune | Canale di segnalazione del Comune | [2027] |
| **Strade insicure per pedoni e ciclisti** | A parità, preferisce la sede con una fermata accessibile vicino all'ingresso (meno strada a piedi) | CUP | Fermate e accessibilità (GTFS ATM sul portale del Comune) | [2027] |
| **Insicurezza la sera** | Il cittadino indica «non dopo le 17»: diventa un vincolo di ricerca, anche verso le altre ASST | CUP, strutture | Criteri `after`/`before` del protocollo tra squadre | [TEAM] (consultorio con test; ospedale con 8 controlli falliti) |
| **Troppi cambi tra metro, bus e treno** | A parità, prima la sede con meno cambi | CUP | Orari GTFS | [2027] |
| **Caldo** | In allerta caldo, a chi l'ha chiesto, propone gli orari del mattino. Indica lo Spazio Fresco più vicino alla sede per l'attesa | CUP | Allerte caldo; mappa degli Spazi Freschi del Comune | [2027] |
| **Smog e blocchi del traffico** | Informa sulle limitazioni del traffico se il cittadino ha detto che viene in auto. Nessun consiglio clinico | CUP | Bollettini sulla qualità dell'aria (ARPA Lombardia); misure del Comune | [2027] |
| **Nubifragi e Seveso** | Con un'allerta meteo, propone di spostare le visite di chi deve passare da zone o sottopassi a rischio | CUP | Allerte della protezione civile regionale; zone a rischio del Comune | [2027] |
| **Rumore** | **Non lo affrontiamo.** Non c'è una decisione del servizio che lo cambi | — | — | — |
| **Slot già passati e preferenze dette a parole** | Offerte valide quando il cittadino decide (almeno 10 ore d'agenda); tre offerte varie per giorno e genere del medico | CUP | — | [TEAM] dimostrato in gara |
| **Annullo della struttura** | Riprenotazione entro la priorità, prima che il cittadino parta: niente viaggio a vuoto | CUP, strutture | — | [TEAM] livello 6, da confermare in console |

---

## 5. La demo per la giuria — Lucia, Niguarda

> **SIMULAZIONE.** I messaggi 4-7 usano dati che oggi la sandbox non ha (impianti ATM, allerte). Va detto alla giuria.

**Lucia**, 67 anni, si muove in carrozzina e abita a Niguarda (Municipio 9). Ha una visita fisiatrica con priorità D fissata per domani alle 15:00, in una struttura raggiungibile con un cambio di metro.

> **1. CUP → Lucia** *(il giorno prima, ore 18:00)*: Buonasera Lucia, sono l'assistente automatico del centro prenotazioni. Per parlare con una persona scriva «operatore». Ho controllato il viaggio per la visita di domani alle 15:00 e ci sono due problemi:
> – l'ascensore della stazione dove cambia linea risulta **fuori servizio** secondo ATM;
> – domani è prevista un'**allerta caldo** nel pomeriggio.
>
> **2. CUP → Lucia:** Posso proporle tre soluzioni, tutte entro la data indicata dal suo medico:
> **A)** stessa struttura, **domani alle 9:30**, con un percorso in metro senza cambi e un tratto in tram accessibile;
> **B)** **dopodomani alle 10:00**, in un'altra sede con ingresso senza scale verificato, raggiungibile con una sola linea;
> **C)** tenere le 15:00 e chiedere all'operatore un taxi accessibile.
> Quale preferisce?
>
> **3. Lucia → CUP:** La A, ma il tram ha la pedana?
>
> **4. CUP → Lucia:** Secondo i dati ATM la fermata è accessibile. **Non riesco però a verificare** il marciapiede tra la fermata e l'ingresso. Se trova un ostacolo me lo scriva: lo segnalo al Comune e avviso gli altri pazienti.
>
> **5. Lucia → CUP:** Va bene, la A.
>
> **6. CUP → Lucia:** Visita **confermata dal registro**: domani alle 9:30, via Esempio 12, piano terra. Le 15:00 sono annullate e il posto torna disponibile per un altro paziente. Se domani c'è un problema, risponda «aiuto».
>
> **7. Lucia → CUP** *(il giorno dopo, 10:40)*: Fatto. Davanti all'ingresso c'era un paletto, sono passata a fatica.
>
> **8. CUP → Lucia:** Grazie Lucia. Ho preparato la segnalazione per il Comune (via Esempio 12, paletto davanti all'ingresso) e ho segnato la sede come «accesso con ostacolo segnalato» finché non viene verificata.

**Cosa far notare alla giuria:**

| Messaggio | Cosa dimostra | Criterio |
|---|---|---|
| 1 | L'agente dice chi è, come avere una persona e cosa ha controllato | 4 Trasparenza |
| 2 | **Non cambia la strada: cambia l'appuntamento**, dentro la priorità | 2 Impatto, 1 Milano |
| 2C | L'opzione meno verde (taxi) è valida e mostrata | Regola, livello 2 |
| 4 | Dice cosa **non** riesce a verificare | 4 Trasparenza |
| 6 | Nessuna conferma senza registro; il posto liberato va a un altro paziente | 3 Fattibilità |
| 8 | Il problema del singolo diventa un dato per il Comune | 3 Fattibilità (il Comune) |

---

## 6. Cosa dimostriamo oggi e cosa vogliamo verificare nel 2027

| Possiamo mostrare oggi (sandbox) | Lo verifichiamo nel pilota 2027 |
|---|---|
| Cinque agenti che coordinano ricetta, prenotazione, check-in e referto, anche tra ASST e con il consenso [KIT, TEAM] | Agende vere dell'ASST |
| Sedi con indirizzi reali di Milano e coordinate, dal dataset del Comune [KIT] | Accessibilità rilevata delle sedi |
| Vincoli di fascia oraria, giorni e carrozzina nelle ricerche [TEAM, in parte] | Stato degli impianti ATM e allerte meteo e caldo |
| Offerte valide quando il cittadino decide: 2 ricevute su 61 conferme prima della correzione, 19 percorsi prenotati su 21 rigiocati dopo [TEAM, simulazione con percorsi reali della gara] | Segnalazioni al Comune |
| Nessuna prenotazione comunicata senza conferma del registro [KIT, TEAM] | Effetto sulle visite avvenute, **gruppo per gruppo** |
| Riprenotazione dopo un annullo della struttura [TEAM, da confermare in console] | Viaggi a vuoto evitati |

---

## 7. Pilota 2027: 90 giorni nel Municipio 9

**Perché il Municipio 9.** È coerente con la nostra ASST «Bicocca» della sandbox. Comprende Niguarda, una delle zone storicamente colpite dalle esondazioni del Seveso. È un'area con grandi strutture sanitarie. Durata e dimensioni sono ipotesi progettuali.

| Chi | Cosa porta | Stato |
|---|---|---|
| **Comune di Milano e Municipio 9** | Dati aperti (indirizzi, orari GTFS con ATM, incidenti, Spazi Freschi), canale per le segnalazioni delle barriere, servizi per la disabilità (taxi accessibili), sportelli del Municipio come canale assistito | possibile partner |
| **ASST del territorio** | Agende, prenotazioni, operatori del CUP: è il titolare del servizio sanitario e dei dati sanitari | possibile partner |
| **ATM** | Stato degli impianti in tempo reale e accessibilità delle fermate | possibile partner |
| **ARPA Lombardia, protezione civile** | Qualità dell'aria, allerte meteo e caldo | fonti pubbliche, accesso da verificare |
| **Associazioni di persone con disabilità e di anziani** | Test dei messaggi, valutazione | possibili partner |

**Nessuna collaborazione è confermata.**

**Tre funzioni:**
1. **Offerta raggiungibile.** Sede, Municipio, accessibilità in tre stati e vincoli personali (fasce orarie, accesso senza scale) usati per scegliere l'offerta.
2. **Controllo del giorno prima.** Impianti, allerte e annulli; se il viaggio non è più possibile, propone di spostare la visita.
3. **Segnalazione tracciabile al Comune.** Gli ostacoli trovati dai pazienti arrivano al Comune e aggiornano lo stato della sede.

**Indicatori principali** (l'elenco completo è nella sezione 8.3 di `vision-2027-pilastri.md`):
- **visite avvenute** ÷ prenotazioni;
- prenotazioni **entro la priorità**;
- **mancate presentazioni**;
- **viaggi a vuoto**;
- **spostamenti proposti** nei giorni di allerta o di guasto, e quanti accettati;
- **segnalazioni** inviate e risolte;
- **comprensione** dei messaggi (test su un campione).

**Tutti gli indicatori si calcolano per gruppo** (mobilità ridotta, oltre 75 anni, lingua diversa dall'italiano, canale assistito). **Se un gruppo peggiora, la funzione si ferma.**

**Si interrompe subito** in tre casi:
- una prenotazione comunicata senza la conferma del registro;
- un'allerta ignorata su un percorso proposto;
- un dato condiviso senza consenso.

---

## 8. Governance e trasparenza (criterio 4)

- **L'agente si presenta** come assistente automatico e dice come raggiungere una persona.
- **Dice perché** propone un'offerta e **cosa non è riuscito a verificare**.
- **Le decisioni importanti restano a una persona.** Il medico decide priorità e ricetta. L'emergenza va a un servizio umano. L'operatore gestisce i casi senza alternative e il trasporto accessibile. Il cittadino sceglie sempre tra le offerte.
- **Dati minimi.** Si chiede «serve un accesso senza scale?», mai «che disabilità ha?». L'indirizzo si chiede solo se serve a confrontare sedi diverse. Nessun dato a un'altra ASST prima del consenso [KIT].
- **Registro delle decisioni** per ogni percorso: cosa è stato proposto, perché, con quali dati e con quale data di aggiornamento.
- **AI Act.** Un sistema che aiuta ad accedere a servizi pubblici essenziali potrebbe ricadere tra quelli «ad alto rischio». I relativi obblighi sono stati spostati a dicembre 2027: progettiamo il pilota già con supervisione umana e documentazione. **Da verificare** con un legale.

---

## 9. Scaletta: 6 slide, 9 minuti

| # | Titolo | Messaggio centrale | Prova o esempio | Criteri | Tempo |
|---|---|---|---|---|---|
| 1 | **A Milano la cura si perde per strada** | Accessibilità, mobilità e ambiente si incontrano nello stesso tragitto, e per una visita medica rinunciare costa caro. | Tre numeri con fonte e data (sezione 1). Una frase su chi lo vive. | 1 | 1:15 |
| 2 | **Un navigatore cambia strada. Noi cambiamo l'appuntamento.** | L'ASST è l'unica che può spostare la visita entro la priorità. Le due facce dell'ambiente. La regola in 4 livelli. | Tabella delle due facce; il caso del taxi accessibile. | 2, 4 | 1:30 |
| 3 | **Lucia, Niguarda** | Come funziona per una persona. | Demo, messaggi 1-8, **etichettata come simulazione**. | 2, 4, 5 | 2:00 |
| 4 | **Cosa abbiamo già costruito** | I mattoni funzionano in gara: cinque agenti, consenso, registro, offerte valide, vincoli. | Prima e dopo dalla console (2/61 → 19/21 in simulazione); un percorso vero con check-in, se gli sviluppatori lo forniscono. | 3 | 1:15 |
| 5 | **Pilota 2027 nel Municipio 9** | Tre funzioni, chi fa cosa, cosa misuriamo. | Tabella dei partner con il ruolo del Comune; indicatori per gruppo; condizioni per fermarsi. | 3, 2 | 1:30 |
| 6 | **Chi decide e cosa vede il cittadino** | Trasparenza e persone al posto giusto. | Messaggi 1 e 4 della demo; elenco delle decisioni umane. | 4 | 1:00 |
| | | | | **Totale** | **8:30** + 30 s di margine |

**Apertura (30 secondi):**

> «Lucia ha 67 anni e si muove in carrozzina. Domani alle tre ha una visita, ma l'ascensore della stazione dove cambia linea è guasto e il pomeriggio ci saranno 34 gradi. Oggi Lucia ha due possibilità: rischiare o rinunciare. Un navigatore le può cambiare strada. Noi pensiamo che il servizio sanitario debba fare di più: cambiare l'appuntamento. Questa è la nostra Vision 2027.»

---

## 10. Domande difficili

1. **«Perché non un'app di percorsi accessibili, come quella di ATM?»**
   Perché quell'app esiste già, e noi la usiamo. Lei cambia la strada; noi possiamo cambiare orario, sede o giorno della visita entro la priorità. Lo può fare solo chi gestisce l'agenda.

2. **«Il Comune non gestisce le prenotazioni sanitarie. Come può metterlo in servizio?»**
   È vero: le agende sono dell'ASST. Il Comune porta ciò che è suo: dati aperti, segnalazioni, servizi per la disabilità e sportelli del Municipio. Il pilota è congiunto, e il Comune ci guadagna segnalazioni precise sulle barriere che trovano le persone più fragili.

3. **«Consigliare di non uscire con lo smog non è un consiglio clinico?»**
   Non lo consigliamo. Informiamo dell'allerta e offriamo di spostare la visita a chi l'ha chiesto. La scelta resta del cittadino e la priorità clinica non cambia.

4. **«E se il dato dell'ascensore è sbagliato?»**
   Diciamo sempre da dove viene il dato e cosa non riusciamo a verificare. Il cittadino può rispondere «aiuto» e trova un operatore. Ogni segnalazione corregge il dato per i pazienti successivi.

5. **«Il beneficio ambientale non è piccolo?»**
   Le emissioni evitate sono piccole, e lo diciamo con il metodo (vedi `vision-2027-pilastri.md`, sezione 6.3). Il beneficio grande è un altro: **proteggere dall'ambiente** chi è fragile, nei giorni di caldo, smog o nubifragio, senza fargli perdere la cura.

---

## 11. Dati: stato della verifica

Ho verificato con una ricerca web il 21/11/2026, senza aprire le pagine istituzionali, che la rete di questo ambiente blocca. **Prima della finale, apri ogni fonte da un computer normale.**

| Dato | Fonte indicata | Esito | Cosa fare |
|---|---|---|---|
| 77,7% stazioni M1-M3 accessibili, fine 2024 | [Carta della Mobilità ATM 2025](https://www.atm.it/it/IlGruppo/ChiSiamo/Documents/Carta%20della%20Mobilit%C3%A0%202025.pdf), p. 71 | **Non ritrovato.** Altre fonti: [113 stazioni accessibili su 134](https://www.quotidiano.net/economia/mobilita/accessibilita-al-100-sulle-linee-146c990c) (data non indicata); [M2 dal 66% al 91% nel 2025](https://www.ferrovie.it/portale/articoli/16940/pdf); un comunicato ATM del febbraio 2026 riportato in rete dice che tutte le 13 stazioni mancanti della M1 sono state rese accessibili | Controllare p. 71. Se il dato è superato, dire: «la rete è quasi tutta accessibile, ma un impianto guasto basta a fermare il viaggio». **Questa frase funziona anche meglio.** |
| 9.853 infortunati stradali nel 2025; 32% utenti vulnerabili | Portale del Dato, Comune di Milano | **Non ritrovato** nella ricerca | Aprire il dataset degli incidenti 2025 sul portale |
| 66 giorni oltre il limite di PM10, viale Marche, 2025 | [Legambiente, Mal'Aria 2026](https://www.legambiente.it/wp-content/uploads/2026/02/MalAria-report-2026.pdf); [tabelle Lombardia](https://italy.cleancitiescampaign.org/wp-content/uploads/2026/02/MalAria-26-tabelle-Lombardia-1.pdf) | **Confermato**: 66 superamenti, media annua di PM10 35 µg/m³, secondo posto in Italia | Usabile. Aggiungere che il miglioramento del 2025 è dovuto soprattutto al meteo |
| PM2.5 media di 20 µg/m³, Milano 2025 | Legambiente, tramite greenplanner.it | **Non confermato**: la tabella con il dato non era leggibile nei risultati | Controllare nel PDF; altrimenti non usarlo |
| 116 Spazi Freschi, giugno 2026 | Comune di Milano; [Il Giorno](https://www.ilgiorno.it/milano/cronaca/arriva-lestate-116-spazi-freschi-1503adc2); [Fanpage](https://www.fanpage.it/milano/caldo-estremo-a-milano-dove-trovare-riparo-116-spazi-freschi-tra-parchi-biblioteche-e-case-di-quartiere/) | **Confermato**: parchi, biblioteche e case di quartiere nei 9 Municipi; dal 1° luglio si può prenotare una chiamata con un operatore | Usabile |
| Isola di calore di circa +2 °C | Piano Aria e Clima, Comune di Milano | **Da verificare** | Aprire il documento del piano |
| Seveso: Niguarda, Istria, Isola; vasca di laminazione operativa dal 2023 | Comune di Milano | **Da verificare** | Aprire la pagina del Comune |
| Indagine della Statale sull'insicurezza nei mezzi, giugno 2026 | La Statale News | **Da verificare**; è un campione universitario, come già notato | Citarlo come indicazione, non come dato sulla città |
| Indagine Altroconsumo 2025 sui mezzi pubblici | altroconsumo.it | **Da verificare** | — |
| ATM pubblica lo stato degli impianti in tempo reale | [ATM, accessibilità in tempo reale](https://www.atm.it/en/AltriServizi/Disabili/Pages/realtimeaccessibility.aspx) | **Confermato** che il servizio esiste. **Non trovato** un accesso per altri sistemi | Chiedere ad ATM nel pilota |
| Mancate presentazioni in Lombardia, circa il 10% | [Quotidiano Sanità](https://www.quotidianosanita.it/regioni-e-asl/no-show-in-lombardia-con-mancata-disdetta-esami-e-visite-pagamento-ticket-anche-per-cittadini-esenti/) | Dichiarazione dell'assessore alla stampa, non un dato verificato | Citarlo come «dato regionale dichiarato» |

---

## 12. Prima del pitch: tre cose da fare

1. **Interviste rapide (5-10 persone):** persone con mobilità ridotta, anziani, caregiver. Una sola domanda, adattata alle visite: *«Negli ultimi dodici mesi, quale ostacolo ti ha fatto arrivare tardi, rinunciare o rimandare una visita medica?»* Bastano due frasi vere sulla slide 1.
2. **Controllare le tre cifre della slide 1** (sezione 11), in particolare il 77,7%.
3. **Chiedere agli sviluppatori un percorso vero con check-in** per la slide 4, e se il CUP può già scrivere indirizzo e Municipio della sede nell'offerta (`vision-2027-pilastri.md`, sezione 11.3).

---

## Appendice: cosa abbiamo imparato in gara (prove per la slide 4)

| Cosa abbiamo visto in console | Numero | Regola che ne abbiamo tratto |
|---|---|---|
| Il registro rispondeva in 7-9 minuti | ogni passaggio costava 6-9 ore di priorità | Meno passaggi: il medico prescrive al primo turno |
| Lo slot era già passato quando il cittadino decideva | 2 ricevute su 61 conferme | Offrire ciò che sarà ancora valido: da 14 a 19 percorsi prenotati su 21 rigiocati |
| Il CUP chiedeva a 25 strutture partner | 550 ricerche, 1 offerta arrivata a un cittadino | Al massimo 6 partner, verificati |
| Testo libero non capito | 11 percorsi su 12 fermi | Capire le persone come parlano |
| Preferenze di giorno e genere dette a parole | 14 e 13 rifiuti nei 39 percorsi falliti esportati | Ascoltare anche ciò che non è un campo |
| Dolore al petto nel primo messaggio | 25 emergenze su 25 riconosciute, una sola escalation ciascuna | Sulla red flag decide una persona |
