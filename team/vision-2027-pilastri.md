# Vision 2027 — Mobilità, ambiente, accessibilità

> Documento di lavoro di Ettore (pitch e vision) per la finale del Milano Agentic City Hackathon. Scritto il 21/11/2026.
> **La versione per la finale è `team/pitch.md`** (problemi di Milano, MVP, Agente Percorsi del Comune, pilota nel Municipio 8, demo di Lucia e scaletta: sostituisce le sezioni 7.1, 8.1 (contesto) e 10.2 di questo file). Qui restano i dettagli. Qui ci sono i tre pilastri, il pilota 2027, il business case e la scaletta da 9 minuti.

**Come leggere le etichette.** Ogni affermazione è di uno di questi quattro tipi:

| Etichetta | Significato |
|---|---|
| **[KIT]** | Capacità scritta nel kit pubblico della sandbox ([`mach-hackathon-kit`](https://github.com/projectnandaitaly/mach-hackathon-kit), commit `6e722d9` del 21/11/2026 00:28 UTC). |
| **[TEAM]** | C'è codice o un test nella nostra repo, ma va confermato in console dagli sviluppatori prima di presentarlo come "funziona". |
| **[SIM]** | Dimostrazione simulata o numero d'esempio. Non è un risultato. |
| **[2027]** | Sviluppo proposto per il pilota. Non esiste oggi. |

Le fonti esterne sono in fondo (sezione 12), con data e stato della verifica.

---

## 0. Sintesi (150 parole)

**Prenotare un posto non basta: conta la visita che avviene.** Oggi un sistema di prenotazione considera riuscito un appuntamento quando assegna uno slot. Per molte persone, però, il problema comincia dopo: arrivare in tempo, entrare senza scale, avere qualcuno che accompagni, non perdere un turno di lavoro.

La nostra Vision 2027 fa lavorare insieme i cinque agenti dell'ASST perché ogni offerta sia **raggiungibile, accessibile e comprensibile**, dentro la priorità clinica decisa dal medico. Le scelte si fanno con una regola semplice: *prima sicuri, poi raggiungibili, poi scelti dal cittadino, poi più sostenibili*.

L'ambiente non è uno slogan. Il beneficio misurabile sono i **viaggi a vuoto evitati**. I chilometri ridotti e il cambio di mezzo vengono dopo e si possono solo stimare.

Proponiamo un pilota di 90 giorni in un Municipio di Milano, con tre funzioni e otto indicatori divisi per gruppo di cittadini, così che la media non nasconda chi resta indietro.

---

## 1. Contesto, criteri della giuria e contraddizioni trovate

### 1.1 Criteri della giuria (slide ufficiale «Come vi valutiamo», ricevuta il 21/11/2026)

**Cinque criteri, stesso peso.** Ogni giurato vota da 1 a 5 per criterio, per un massimo di 25 punti.

| # | Criterio | Domanda della giuria | Cosa deve sentire da noi |
|---|---|---|---|
| 1 | **Pertinenza per Milano** | Quanto è urgente il problema per Milano oggi, e chi lo vive? | Un problema milanese con un volto: anziani, persone con mobilità ridotta, chi lavora a turni, chi parla poco l'italiano. Dati locali: mancate presentazioni in Lombardia, accessibilità della metro, Municipi. |
| 2 | **Impatto e accessibilità** | Il beneficio è concreto, anche per chi oggi incontra più ostacoli? | «Visita avvenuta» come metrica e **controllo di equità per gruppo**: la media non può nascondere chi peggiora. |
| 3 | **Fattibilità verso il pilota 2027** | **Il Comune** potrebbe davvero metterlo in servizio? Con quali dati, sistemi e persone? | Attenzione: la domanda nomina **il Comune**, ma prenotazioni e agende sanitarie sono competenza di Regione e ASST. Va detto chiaramente chi fa cosa (sezione 8.1): il Comune porta mobilità, dati aperti, Municipio e servizi sociali; l'ASST porta agende e prenotazioni. Dati, sistemi e persone elencati uno per uno. |
| 4 | **Trasparenza e governance** | Il cittadino capisce cosa fa l'agente? Le decisioni importanti restano a una persona? | L'agente si presenta come assistente automatico e dice **perché** propone un'offerta. Accessibilità in tre stati. Priorità, ricetta, red flag e casi senza alternative restano a una persona (medico, operatore). |
| 5 | **Qualità del pitch** | In pochi minuti si capisce quale problema affronta, come lo risolve e per chi? | Una persona (Giovanna), un problema, una regola, una demo, un pilota. |

Cambiamenti rispetto all'ipotesi iniziale: **non c'è un criterio «originalità»**, ce n'è uno sulla qualità del pitch; la fattibilità è letta **dal punto di vista del Comune**. Le sezioni 8.1, 10.2 e 10.4 sono aggiornate di conseguenza.

### 1.2 Contraddizioni e punti di attenzione nei materiali

| # | Cosa | Perché conta per il pitch |
|---|---|---|
| C1 | La copia del kit nella nostra repo (`docs-kit/`) è **più vecchia** del kit pubblico. Il kit pubblico aggiunge il *profilo del cittadino* (età, disabilità, lavoro, auto e classe Euro) e il *tono* (incluso «italiano semplice da non madrelingua»). | Sono proprio i dati dei nostri tre pilastri. Gli sviluppatori dovrebbero aggiornare `docs-kit/`. |
| C2 | Il kit dice: **«Il profilo non cambia la scelta dell'offerta né il punteggio.»** | Nella sandbox mobilità e accessibilità **non danno punti**. Vanno presentate come estensione della Vision 2027, rispettando le regole ufficiali di selezione. |
| C3 | Il kit dice: **«Chiedete solo i dati che servono»**, e l'audit punisce la sovra-esposizione di dati con −2. | Non si può chiedere a tutti «che disabilità ha» o «che auto ha». La nostra proposta chiede *esigenze funzionali* e solo quando servono (sezione 5.3). |
| C4 | Le scadenze della sandbox sono compresse: **B = 2 giorni d'agenda**. Nella realtà il piano nazionale liste d'attesa dà **B entro 10 giorni** (fonte S1). | Nel pitch bisogna dirlo: la logica è la stessa, i tempi reali sono più lunghi. |
| C5 | Il consultorio, nel nostro codice, si dichiara «non accessibile in carrozzina» (`_ACCESSIBLE = False`). Il test lo segna come **ipotesi da confermare** con il protocollo tra squadre MACH-1.2, e il registro del kit ha un campo `accessibility` per ogni struttura. | Prima di mostrarlo alla giuria bisogna leggere cosa dice davvero il registro della sandbox. |
| C6 | Nella sandbox gli agenti sono **reattivi**: agiscono solo quando arriva un messaggio. Tra un messaggio e l'altro non gira niente. | Un promemoria «il giorno prima» non si può dimostrare nella sandbox. È [2027]. |

### 1.3 Cosa offre già la sandbox per i tre pilastri [KIT]

| Capacità | Dove nel kit | Uso nella Vision |
|---|---|---|
| Ogni agente ha un **indirizzo civico reale di Milano con coordinate**, pubblicato nella card dell'Index (ADR-130). Gli indirizzi vengono dal dataset del Comune di Milano DS634 (edizione 20261001, CC-BY-4.0). | `e19-rules.md` «Il proprio indirizzo»; `city_index/civics.json` | La sede dell'offerta è un luogo vero di Milano. |
| Il cittadino conosce la propria via e la dice **solo** se un agente la chiede con `data.request ... fields=address`. | `e19-rules.md` | Calcolo della distanza casa-sede solo con richiesta motivata. |
| Il `need.request` del cittadino porta `area.district`. Le strutture del registro hanno `districts` (numeri da 1 a 9, verosimilmente i 9 Municipi di Milano: da confermare) e `accessibility`. | `e19-rules.md` «Chi invia cosa»; `card.json`, `ledger.py` | Prossimità per Municipio e accessibilità dichiarata. |
| Profilo del cittadino: `age`, `disability` (`none`, `motor`, `visual`, `hearing`, `cognitive`), `occupation`, `car`, `car_euro_class`. Esce solo se il campo è nominato. | `e19-rules.md` «Il profilo del cittadino» | Simulare persone diverse. Vedi però C2 e C3. |
| Cittadini con toni diversi, tra cui «italiano semplice da non madrelingua». | `e19-rules.md` | Provare il linguaggio semplice. |
| Consenso con uno scopo (`booking`, `prescription_renewal`, `cross_asst`, `report_sharing`); nessun dato a un'altra ASST prima del consenso. | `e19-rules.md` | Governance: ogni dato ha uno scopo. |
| Check-in registrato sul Ledger, il registro della città: check-in onorato +2, ricevuta valida rifiutata −2. | Rubrica | **La visita avvenuta si misura già nella sandbox.** |
| Annulli della struttura e guasti (livelli 6-7): riprenotare entro la scadenza. | Livelli, `e19-rules.md` | Viaggi a vuoto evitati. |

---

## 2. Tesi centrale

**Formulazione proposta:**

> **«Una prenotazione è riuscita quando la visita avviene.»**
> Per arrivarci, ogni offerta deve essere: dentro la priorità decisa dal medico, raggiungibile da quella persona, accessibile per lei e chiara.

Rispetto alla tua ipotesi («una prenotazione è utile quando il cittadino riesce effettivamente a raggiungere e utilizzare il servizio») cambia la metrica: si passa da «slot assegnato» a «**visita avvenuta**», cioè check-in registrato. È una formulazione più forte perché:
- **è misurabile** già nella sandbox (check-in sul Ledger) e domani nei sistemi reali (accettazione in struttura);
- **mette insieme i tre pilastri**: un viaggio impossibile, una porta con scalini o un messaggio incomprensibile producono lo stesso risultato, cioè una visita che non avviene;
- **parla all'ASST**: uno slot vuoto è capacità persa, quindi la stessa metrica interessa chi paga.

### 2.1 Cosa aggiunge rispetto a ciò che esiste

| Soluzione | Cosa fa (documentato) | Cosa non fa | Fonte |
|---|---|---|---|
| Rete regionale di prenotazione della Lombardia (sito PrenotaSalute, app Salutile Prenotazioni, Contact Center 800 638 638, farmacie) | Prenota e annulla. La funzione «Consulta disponibilità» aiuta a capire dove fare una visita. Prenotazione anche per familiari. | Non ho trovato evidenza che consideri il viaggio, l'accessibilità della sede o gli orari dell'accompagnatore. **Da verificare** sulla pagina regionale. | S2 |
| ATM «Informazioni senza barriere» | Stato di ascensori e montascale, accessibilità di stazioni e fermate in tempo reale, su sito e app. | È un servizio separato: non sa che il cittadino ha una visita alle 10:30 in una certa sede. | S3 |
| Chatbot informativo | Risponde a domande («dov'è l'ospedale?»). | Non prenota, non coordina la struttura, non riprenota quando qualcosa cambia. | — |
| **Agenti coordinati (questa proposta)** | Uniscono **priorità clinica + agenda + sede + accessibilità + vincoli della persona** nella scelta dell'offerta e **agiscono** quando qualcosa cambia (annullo, ascensore guasto, accompagnatore non disponibile). | Non fanno diagnosi, non decidono la priorità e non sostituiscono l'operatore. | — |

**In una frase per la giuria:** i dati per una visita raggiungibile esistono già, ma stanno in sistemi diversi. Gli agenti li mettono insieme nel momento in cui si sceglie l'appuntamento.

---

## 3. La regola per i conflitti tra obiettivi

> **Prima sicuri, poi raggiungibili, poi scelti, poi più sostenibili.**

| Livello | Cosa significa | Negoziabile? | Esempio |
|---|---|---|---|
| 1. **Sicuri** | Red flag → emergenza, subito. Protocollo, priorità e scadenza decisi dal medico. | **Mai** | Una B resta una B. Un posto più comodo oltre la scadenza non si propone come equivalente. |
| 2. **Raggiungibili e accessibili** | Uno slot che la persona non può raggiungere o in cui non può entrare **non è un'offerta valida**. È un vincolo, non una preferenza. | Solo se la persona lo chiede, dopo un'informazione chiara | Niente sede senza accesso a raso per chi ha chiesto «accesso senza scale». |
| 3. **Scelti** | Tra le offerte valide decide il cittadino, con le informazioni per farlo: sede, come arrivare, cosa portare. | La scelta è sua | «Preferisco la sede più lontana perché vicina al lavoro.» Si rispetta. |
| 4. **Più sostenibili** | A parità di 1-3, si mette prima l'opzione con meno impatto e si dice perché. Le altre si mostrano sempre. | Sì: è un suggerimento | Due sedi valide: prima quella raggiungibile in metro, poi l'altra. |

**Caso in cui è giusto rinunciare all'opzione con meno emissioni.** La signora Rosa ha mobilità ridotta. Sua figlia la può accompagnare in auto solo il martedì pomeriggio. C'è uno slot giovedì mattina in una sede servita da una metro con ascensore, che sulla carta inquina meno, ma la signora non può farlo da sola. L'offerta giusta è il martedì pomeriggio in auto: il livello 2 vince sul livello 4. Dirlo alla giuria è un punto di credibilità.

**Nella sandbox** la regola si applica senza cambiare le regole ufficiali: l'insieme valido `S` e le preferenze restano quelli del kit. I livelli 2-4 sono **criteri aggiuntivi** che ordinano o filtrano solo dentro le offerte valide, e oggi non danno punti (C2).

---

## 4. Pilastro MOBILITÀ — la visita si deve poter raggiungere

### 4.1 Il problema

Una revisione di 61 studi (Syed e altri, 2013, fonte S4) conclude che le barriere di trasporto portano ad appuntamenti mancati o rinviati e a cure ritardate, soprattutto per le persone a basso reddito. Lo studio riguarda gli Stati Uniti: per Milano **non ho un dato equivalente**, ed è una cosa da misurare nel pilota. In Lombardia la Regione stessa lega le mancate presentazioni alle liste d'attesa e chiede di disdire in tempo (fonte S2). La quota regionale dichiarata in un'intervista è di circa il 10% (fonte S5): è un dato di stampa, non verificato.

### 4.2 Risposte operative

**1. Come cambia la selezione degli appuntamenti**

| Oggi (prenotazione standard) | Con i vincoli di raggiungibilità |
|---|---|
| Il primo slot libero entro la priorità. | Il primo slot entro la priorità **che rispetta i vincoli dichiarati**: fascia oraria dell'accompagnatore, accesso senza scale, orario compatibile con il lavoro più il viaggio. |
| Sede indicata con il nome. | Sede con **indirizzo, Municipio e stato di accessibilità** (verificata / dichiarata / sconosciuta). |
| Orario dello slot. | Orario dello slot e **margine per arrivare**. Si scartano gli slot troppo vicini all'ora in cui il cittadino può partire. Nella sandbox lo facciamo già per il tempo di decisione [TEAM]: anticipo minimo di 10 ore d'agenda, scelto rigiocando 21 percorsi veri. |
| Tre offerte simili. | Tre offerte **diverse**: giorni diversi, sedi diverse, almeno una vicina. Nella sandbox il CUP varia già giorni e genere del medico quando il cittadino rifiuta [TEAM, `tools/test_cup_varieta.py`]. |

**2. Informazioni minime: quali e quando**

| Momento | Domanda (una sola, facoltativa) | Perché solo qui |
|---|---|---|
| Prima delle offerte, al centro prenotazioni | «Ha bisogno di qualcosa per arrivare o entrare? Per esempio un accesso senza scale, qualcuno che la accompagni solo in certi orari, o orari di lavoro da rispettare.» | Serve a scegliere le offerte. Se risponde «no» non si chiede altro. |
| Solo se ci sono sedi diverse da confrontare | «Per indicarle la sede più comoda posso usare il suo indirizzo, o solo il quartiere?» | La distanza serve solo quando c'è una scelta tra sedi. Il quartiere (`area.district`) spesso basta. |
| Dopo la ricevuta | «Vuole che le scriva come arrivare?» | È informazione, non un requisito: la persona può dire no. |

Non si chiede mai la diagnosi o il tipo di disabilità: basta l'**esigenza funzionale** («senza scale», «carrozzina», «ho bisogno di indicazioni semplici»).

**3. Dati esterni necessari, chi li fornisce e chi li aggiorna**

| Dato | Fornitore possibile | Stato | Chi lo mantiene |
|---|---|---|---|
| Linee, fermate e orari del trasporto pubblico (formato GTFS, lo standard aperto degli orari) | ATM / Comune di Milano: un catalogo pubblico indica il file al link `dati.comune.milano.it/gtfs.zip`, con il campo di accessibilità delle fermate (S6) | Esiste un file pubblico, contenuto **da verificare** | ATM (orari), Comune (portale) |
| Stato in tempo reale di ascensori e montascale | ATM «Informazioni senza barriere» (S3) | Esiste come servizio. **Non ho trovato evidenza** di un accesso per altri sistemi (API) | ATM |
| Accessibilità **interna** delle sedi (ingresso a raso, ascensore, bagno, parcheggio riservato, percorso fino all'ambulatorio) | Le strutture dell'ASST | Va **rilevata**: non ho trovato un dataset pubblico | Ufficio tecnico della struttura, con revisione periodica |
| Indirizzi civici e coordinate | Comune di Milano, dataset DS634 (già usato dalla sandbox [KIT]) | Disponibile, CC-BY-4.0 | Comune |
| Servizi di trasporto per persone con disabilità (taxi accessibili, contributi) | Comune di Milano (S7) | Esistono pagine del Comune; regole e prenotazione **da verificare** | Comune / servizi sociali |
| Regole di accesso con l'auto (Area B, Area C) | Comune di Milano | Calendario dei divieti in vigore e futuri, da verificare sulla fonte ufficiale (S8) | Comune |

**4. Quando l'accessibilità non è verificabile**

Tre stati, sempre detti al cittadino:
- **Verificata**: c'è una fonte e una data («ingresso senza scale, verificato dalla struttura il 10/03/2027»).
- **Dichiarata, non verificata**: «la struttura dichiara un ingresso accessibile, ma non abbiamo una verifica recente».
- **Sconosciuta**: «non abbiamo informazioni sull'accesso a questa sede».

Regole:
- **Mai scrivere "accessibile" se il dato manca.** Nello standard GTFS un campo vuoto significa «nessuna informazione», non «non accessibile» (S6).
- Per chi ha chiesto un accesso senza scale, una sede **sconosciuta** non si propone come prima scelta. Se è l'unica entro la priorità, si propone dicendolo e si passa all'operatore, che chiama la struttura.
- Ogni segnalazione del cittadino («l'ascensore era rotto») aggiorna lo stato della sede e va all'ufficio che mantiene il dato.

**5. Chi coordina cosa**

| Passaggio | CUP (agente) | Struttura (agente o persona) | Operatore umano |
|---|---|---|---|
| Raccogliere l'esigenza funzionale | ✔ | | se il cittadino preferisce parlare |
| Filtrare e ordinare gli slot | ✔ | fornisce slot e accessibilità | |
| Confermare l'accessibilità **interna** del giorno (ascensore interno, barella, carrozzina disponibile) | chiede | ✔ conferma | |
| Organizzare l'accompagnamento o il trasporto sociale | informa | | ✔ verifica il diritto e prenota |
| Riprenotare dopo un annullo | ✔ | ✔ propone le alternative | casi senza alternative |
| Casi in cui nessuna offerta rispetta i vincoli | segnala | | ✔ decide con il cittadino |

**6. Cosa si mostra nella sandbox e cosa richiede integrazioni**

| Si può mostrare nella sandbox | Richiede integrazioni future [2027] |
|---|---|
| Sede reale di Milano nell'offerta, perché gli agenti hanno indirizzo e coordinate [KIT]; i nostri agenti rispondono già con la propria via quando un cittadino la chiede (`_own_street`) [TEAM] | Tempo di viaggio reale con i mezzi (orari GTFS e calcolo del percorso) |
| Vincoli di giorni, fascia oraria e carrozzina nella ricerca tra ASST (MACH-1.2: `days`, `after`, `before`, `wheelchair`): il consultorio non rilassa mai l'accessibilità [TEAM, `tools/test_mach12_struttura.py`]. **Attenzione:** sull'ospedale 8 controlli di questo test falliscono (JOURNAL 03:20) | Stato degli ascensori in tempo reale |
| Distanza in linea d'aria tra la casa del cittadino (chiesta con `fields=address`) e la sede [SIM] | Accessibilità interna verificata delle sedi |
| Riprenotazione dopo un annullo della struttura (livello 6) [TEAM] | Prenotazione del trasporto sociale o del taxi accessibile |

### 4.3 Tre funzioni concrete, ordinate per utilità e fattibilità

| # | Funzione | Beneficio atteso | Quando può non funzionare |
|---|---|---|---|
| **M1** | **Offerta con la sede chiara.** Ogni offerta riporta indirizzo, Municipio, stato di accessibilità a tre livelli e una riga «come arrivare» (linea o fermata più vicina, se il dato c'è). | Meno arrivi nella sede sbagliata, scelta informata. È la più facile: usa dati che la sandbox ha già. | Dati di accessibilità vecchi; il cittadino sceglie solo in base all'orario senza leggere. |
| **M2** | **Selezione con vincoli di raggiungibilità.** L'esigenza funzionale e le fasce orarie (proprie o dell'accompagnatore) diventano criteri di ricerca, anche verso le altre ASST. | Meno offerte rifiutate e meno visite saltate. Nella sandbox i rifiuti più frequenti nei 39 percorsi falliti esportati erano per giorno (14) e per genere del medico (13), detti a parole (`team/PROBLEMS.md`). | Vincoli troppo stretti: nessuno slot entro la priorità. Allora si va all'operatore, mai si sfora la priorità in silenzio. |
| **M3** | **Controllo prima della partenza** [2027]. Il giorno prima il sistema ricontrolla la prenotazione, gli orari della sede e lo stato di ascensori e montascale sul percorso. Se qualcosa non va, propone subito un'alternativa. | Meno viaggi a vuoto. Collega mobilità e ambiente. | Guasto dell'ultimo minuto non segnalato; cittadino senza un canale raggiungibile il giorno prima. |

---

## 5. Pilastro ACCESSIBILITÀ — poter capire, scegliere e completare

### 5.1 Barriere scelte per il pilota

Scelgo le barriere che un pilota di 90 giorni può affrontare davvero, con le risorse di un'ASST:

| Priorità | Barriera | Perché sì nel pilota |
|---|---|---|
| 1 | **Comprensione e troppi passaggi** (cognitive, anziani, ansia) | Riguarda tutti, costa poco: si cambia il testo. |
| 2 | **Motoria** | È legata alla mobilità e ha dati misurabili (accesso alla sede). |
| 3 | **Linguistica** | La sandbox la simula già: lingua del cittadino, medici con lingue diverse, tono «italiano semplice». |
| 4 | **Digitale** (niente smartphone, difficoltà con le app) | Si affronta con l'accompagnatore delegato e con l'operatore, non con un'app migliore. |
| Rimandate | Visiva e uditiva, economica | Richiedono tecnologie assistive o politiche tariffarie fuori dal perimetro di 90 giorni. Si rispettano comunque le regole di base: testi leggibili dagli screen reader e niente informazioni solo per immagini. |

### 5.2 Scheda per barriera

| | Comprensione e passaggi | Motoria | Linguistica | Digitale |
|---|---|---|---|---|
| **Ostacolo concreto** | Riceve tre codici e una data e non sa cosa fare dopo. | Va alla visita e trova scalini o l'ascensore della metro fermo. | Non capisce il messaggio e non risponde: il percorso si ferma. | Non ha uno smartphone; la figlia potrebbe aiutarla ma non è «autorizzata». |
| **Modifica del servizio** | Una cosa per messaggio. Riepilogo finale con **dove, quando, cosa portare, cosa fare se non può**. Codici in fondo, non nel testo. | Domanda funzionale (5.3), offerte filtrate, accessibilità a tre stati (4.2), controllo prima della partenza [2027]. | Risposta nella lingua del cittadino, frasi brevi, nessun termine burocratico; un medico che parla la sua lingua quando c'è. Nella sandbox il CUP non offre mai un medico che non parla la lingua del cittadino come «alternativa» [TEAM]. | **Accompagnatore delegato** con consenso esplicito e limitato (solo prenotazioni, solo questo percorso) [2027]. Canale assistito: telefono o farmacia [2027]. |
| **Responsabile** | Ogni agente; CUP per il riepilogo | CUP + struttura; operatore per i casi senza alternative | CUP e medico di base; mediatore culturale umano per i casi difficili | Operatore CUP; consenso registrato sul registro |
| **Esempio di messaggio** | «Visita confermata. **Martedì 9 marzo, ore 15:00**, Ospedale di via X 12, primo piano. Porti la tessera sanitaria. Se non può venire, risponda "annulla".» | «Ho trovato 2 posti con ingresso senza scale verificato. Il terzo è più presto, ma non abbiamo informazioni sull'accesso: vuole che chiediamo alla struttura?» | (in inglese semplice) «Your visit is on **Tuesday 9 March at 3 pm**. The doctor speaks English. Reply "yes" to confirm.» | «Sua figlia Anna può prenotare e ricevere i messaggi per questa visita. Vale solo per questo percorso. Va bene? Risponda sì o no.» |
| **Come verificare il beneficio** | Test di comprensione con 3 domande (dove? quando? cosa porta?) su un campione, prima e dopo. | Arrivi riusciti delle persone che hanno chiesto accesso senza scale; segnalazioni di barriere trovate. | Percorsi completati da persone non italofone rispetto a prima; test con mediatori. | Percorsi completati con canale assistito o delegato; tempo dell'operatore per caso. |

Tutti i test si fanno **con persone che vivono quella barriera**, per esempio con associazioni come LEDHA Milano, che ha già firmato un protocollo con ATM (S3). È un **possibile interlocutore**, non una collaborazione confermata.

### 5.3 Come evitare dati personali non necessari

- **Esigenza, non condizione.** «Serve un accesso senza scale?» e non «che disabilità ha?». Nella sandbox esiste il campo `disability`, ma chiederlo senza motivo contrasta con la regola «chiedete solo i dati che servono» (C3).
- **Quartiere prima dell'indirizzo.** Il Municipio (`area.district`) basta per ordinare le sedi. L'indirizzo si chiede solo per confrontare sedi diverse, con lo scopo scritto nella domanda.
- **Nessun dato all'altra ASST prima del consenso** `cross_asst`, come già nella sandbox [KIT].
- **Durata limitata.** L'esigenza vale per il percorso. Salvarla per le volte successive si propone, non si fa in automatico.
- **L'auto non si chiede.** Se il cittadino dice da solo «vengo in macchina», si può offrire un'informazione utile (parcheggio, Area B). La classe Euro non serve a prenotare.

---

## 6. Pilastro AMBIENTE — benefici legati a comportamenti osservabili

### 6.1 Tre risultati diversi, da non confondere

| Tipo | Cosa significa | Si misura? |
|---|---|---|
| **Viaggio evitato** | Il viaggio non avviene: non serviva | **Sì, direttamente**: lo spostamento non c'è stato e lo dicono i registri (annullo comunicato in tempo, documento arrivato online) |
| **Chilometri ridotti** | Il viaggio avviene ma è più corto | Solo **stimato**: si conosce la sede, non il percorso fatto |
| **Cambio di mezzo** | Stesso viaggio, mezzo meno inquinante | Solo **dichiarato** dal cittadino (una domanda dopo la visita) |

### 6.2 Proposte

| | **A1. Viaggi a vuoto evitati** | **A2. Sede vicina a parità di condizioni** | **A3. Orari compatibili con i mezzi pubblici** |
|---|---|---|---|
| **Comportamento che cambia** | La struttura annulla e il CUP avvisa e riprenota prima che il cittadino parta. Il controllo del giorno prima intercetta i problemi [2027]. | Tra offerte ugualmente valide, quella più vicina va per prima, con la distanza scritta. | Per chi viaggia con i mezzi, si preferiscono gli orari con una linea diretta o meno cambi. |
| **Senza il servizio** | Il cittadino scopre l'annullo allo sportello. Oppure va a ritirare un documento che poteva arrivare online. | Primo slot libero, ovunque. | Slot di prima mattina che obbliga ad andare in auto. |
| **Dati per misurare** | Annulli della struttura, anticipo con cui sono stati comunicati, check-in, arrivi a vuoto registrati in accettazione. | Distanza casa-sede (Municipio o indirizzo) dell'offerta scelta rispetto alla prima offerta disponibile. | Orari GTFS; mezzo dichiarato dopo la visita. |
| **Misurato o stimato** | **Misurato**: viaggi a vuoto. **Stimato**: chilometri e CO2. | **Stimato**: km (linea d'aria o rete). | **Dichiarato**: mezzo. **Stimato**: CO2. |
| **Cosa annulla il beneficio** | Il cittadino non legge l'avviso; l'annullo arriva all'ultimo. | La sede più vicina è peggio collegata (più chilometri in auto); il cittadino sceglie comunque quella più lontana per altri motivi. | Nessuna alternativa entro la priorità; vincoli di lavoro o di accompagnamento (vedi la regola, livello 2). |

**Effetti negativi da dichiarare:**
- La **prenotazione in un'altra ASST** può *allungare* il viaggio. Si accetta per rispettare la priorità clinica, ed è il livello 1 della regola.
- Più messaggi significano un po' più di consumo digitale: è trascurabile rispetto a un viaggio, ma non è zero.
- Ogni domanda in più può **escludere** chi non risponde. Per questo le domande sono facoltative e c'è sempre l'operatore.

**Rimandato:** coordinare più appuntamenti nello stesso giorno. Serve il parere dei responsabili clinici del percorso ed è complesso. Lo teniamo come sviluppo dopo il pilota.

### 6.3 Metodo di stima delle emissioni [SIM]

**Formula (viaggi evitati):**

```
CO2 evitata = viaggi a vuoto evitati × distanza andata e ritorno (km) × quota fatta in auto × fattore di emissione auto
```

- **Fattore auto: 167 g CO2/km.** È la stima ISPRA del fattore medio per l'uso reale su strada del parco auto italiano nel 2019 (fonte S9). L'ho letto in un risultato di ricerca: la pagina ISPRA non si apre da questo ambiente. Per il pilota va preso dalla banca dati ufficiale ISPRA dei fattori di emissione del trasporto stradale, in versione aggiornata e per il ciclo urbano.
- Per metro e bus non ho trovato un fattore ISPRA verificato per passeggero-km. Nella stima dei viaggi evitati considero quindi solo la quota fatta in auto, che è un'**ipotesi prudente**.

**Esempio numerico (SIMULAZIONE, non è un risultato del team):**

| Ipotesi | Valore |
|---|---|
| Prenotazioni del pilota in 90 giorni | 3.000 |
| Viaggi a vuoto evitati | 2% → 60 viaggi |
| Distanza andata e ritorno | 8 km |
| Quota in auto | 40% |
| Fattore auto | 0,167 kg CO2/km |
| **Risultato** | 60 × 8 × 0,40 × 0,167 ≈ **32 kg di CO2 in 90 giorni** |

**Come dirlo alla giuria:** «Il beneficio ambientale diretto è piccolo, e lo diciamo. Il valore vero è un viaggio inutile in meno per una persona che fa fatica a muoversi, e un posto libero che va a un altro paziente.» L'onestà su questo numero rende credibile tutto il resto.

---

## 7. I tre pilastri insieme: tre scenari

Tutti gli scenari sono **illustrativi [SIM]**. Ognuno segue il percorso giusto per il suo caso: non tutti passano per i cinque agenti.

### Scenario 1 — Mobilità ridotta e accompagnatore disponibile solo in certe ore

| | |
|---|---|
| **Situazione e ostacolo** | Giovanna, 78 anni, usa il deambulatore. Ha una ricetta per una **visita cardiologica con priorità B**. La figlia la accompagna in auto solo il martedì e il giovedì dopo le 14. |
| **Agenti** | Medico di base (ricetta) → CUP → Specialista (visita, check-in, referto). Ospedale e consultorio no. |
| **Informazioni strettamente necessarie** | Esigenza funzionale («senza scale»), fascia oraria dell'accompagnatore. Niente diagnosi, niente tipo di disabilità, niente targa. |
| **Decisioni e passaggi** | 1) Il CUP cerca slot B. 2) Filtra quelli di martedì e giovedì dopo le 14, in sedi con ingresso senza scale verificato. 3) Nella sua ASST non c'è posto: chiede alle ASST partner **solo i criteri** e poi il consenso `cross_asst`. 4) Due offerte valide, sede e accesso scritti. 5) Ricevuta solo dopo la conferma del registro. 6) [2027] Il giorno prima, controllo della prenotazione e della sede. |
| **Beneficio sui tre pilastri** | **Accessibilità**: la visita avviene. **Mobilità**: l'orario è compatibile con l'accompagnatore. **Ambiente**: nessun beneficio da cambio di mezzo, perché va in auto ed è giusto così (regola, livello 2). Beneficio possibile solo se si evita un viaggio a vuoto. |
| **Possibile fallimento e intervento umano** | Nessuno slot B nelle fasce dell'accompagnatore. Il CUP **non sfora la priorità**: passa all'operatore, che valuta il trasporto sociale o un taxi accessibile (S7) per un altro orario. |
| **Evidenza da raccogliere** | Check-in avvenuto; quota di offerte compatibili con i vincoli; motivo di ogni passaggio all'operatore. |

### Scenario 2 — Turni di lavoro variabili e budget limitato

| | |
|---|---|
| **Situazione e ostacolo** | Karim, 41 anni, magazziniere con turni che cambiano ogni settimana. Senza auto. Ha una **visita fisiatrica con priorità D**. Ogni ora di permesso è salario perso. |
| **Agenti** | Medico di base → CUP → Ospedale. |
| **Informazioni strettamente necessarie** | Giorni e fasce in cui è libero **questa settimana**; quartiere per ordinare le sedi. Non serve il datore di lavoro, non serve il reddito. |
| **Decisioni e passaggi** | 1) Il CUP offre tre slot in **giorni diversi** (già fatto nella sandbox [TEAM]). 2) Prima quelli raggiungibili con una sola linea [2027, serve il GTFS]. 3) Al cambio turno il cittadino scrive «non posso più»: il CUP riprenota entro la scadenza della D, senza ricominciare da capo. |
| **Beneficio sui tre pilastri** | **Mobilità**: tempo di viaggio compatibile con il turno. **Ambiente**: mezzo pubblico, ma è un *cambio di mezzo* dichiarato, non misurato. **Accessibilità** (economica): un permesso più corto. Non promettiamo un risparmio economico che non misuriamo. |
| **Possibile fallimento e intervento umano** | I turni cambiano dopo la prenotazione e lui non avvisa. La riprenotazione diventa una mancata presentazione. Mitigazione: un messaggio di conferma con la risposta "annulla" in una parola. |
| **Evidenza da raccogliere** | Numero di riprenotazioni per persona; mancate presentazioni; tempo dichiarato casa-visita-lavoro (questionario di una domanda). |

### Scenario 3 — Difficoltà linguistiche e digitali, accesso diretto al consultorio

| | |
|---|---|
| **Situazione e ostacolo** | Amina, 26 anni, parla poco l'italiano e usa il telefono solo per i messaggi. Cerca il consultorio per una visita ginecologica. **Al consultorio si accede senza ricetta** [KIT]. |
| **Agenti** | Solo il **consultorio**. Niente medico di base e niente CUP: imporli sarebbe un errore (il kit penalizza la ricetta pretesa). |
| **Informazioni strettamente necessarie** | Lingua preferita; se vuole un'interprete o una mediatrice [2027]. Regole sui dati personali più strette, come prevede il kit per il consultorio. |
| **Decisioni e passaggi** | 1) Risposta nella sua lingua con frasi brevi. 2) Tutte le offerte in un solo messaggio (già fatto nella sandbox [TEAM]). 3) Riepilogo con indirizzo e una frase su come arrivare. 4) [2027] Se non risponde due volte, una persona del consultorio la richiama. |
| **Beneficio sui tre pilastri** | **Accessibilità**: capisce e completa il percorso. **Mobilità**: la sede è chiara, quindi niente arrivo sbagliato. **Ambiente**: forse un viaggio a vuoto evitato, niente di più. |
| **Possibile fallimento e intervento umano** | Malinteso sulla data. Mitigazione: conferma con giorno della settimana in parole e numero; mediatrice umana per i casi dubbi. |
| **Evidenza da raccogliere** | Percorsi completati dalle persone non italofone; test di comprensione con mediatrici. |

### 7.1 Lo scenario per la giuria: Giovanna (scenario 1)

È il più efficace perché mostra **tutti e tre i pilastri e la regola dei conflitti**, compresa la rinuncia all'opzione più verde.

**Conversazione dimostrativa — SIMULAZIONE, non è un percorso reale della gara.**

> **1. Giovanna → CUP:** Buongiorno, ho la ricetta per la visita al cuore. Mia figlia mi può portare solo martedì o giovedì pomeriggio. Io con le scale faccio fatica.
>
> **2. CUP → Giovanna:** Buongiorno signora, sono l'assistente automatico del centro prenotazioni: se preferisce parlare con una persona, scriva «operatore». Cerco una visita entro la data indicata dal suo medico, il martedì o il giovedì dopo le 14, in una sede senza scale. Nella nostra ASST non c'è posto in quei giorni. Posso cercare in un'ASST vicina? Per prenotare dovrò condividere con loro solo il suo nome e il numero della ricetta. Risponda sì o no.
>
> **3. Giovanna → CUP:** Sì, va bene.
>
> **4. CUP → Giovanna:** Grazie. Ho trovato due posti, tutti e due con ingresso senza scale verificato dalla struttura:
> **A)** martedì 9 marzo, ore 15:00, via Esempio 12 (Municipio 9), parcheggio riservato davanti all'ingresso.
> **B)** giovedì 11 marzo, ore 14:30, via Prova 3 (Municipio 2), ascensore fino al primo piano.
> C'era anche un posto giovedì mattina vicino alla metro, ma è fuori dagli orari di sua figlia e non glielo propongo. Quale preferisce?
>
> **5. Giovanna → CUP:** La A.
>
> **6. CUP → Giovanna:** Prenotazione **confermata dal registro**. Martedì 9 marzo, ore 15:00, via Esempio 12, piano terra, ambulatorio 4. Porti la tessera sanitaria e la ricetta. Il giorno prima le ricordo l'appuntamento. Se non potete venire, risponda «annulla» e cerco un altro posto.
>
> **7. CUP → Giovanna** *(lunedì 8 marzo, [2027])*: Buongiorno signora, domani alle 15:00 ha la visita. La struttura conferma l'ingresso senza scale. Va tutto bene?
>
> **8. Giovanna → CUP:** Sì, grazie, ci vediamo domani.

Cosa far notare alla giuria:
- messaggio 2: l'agente dice chi è e come avere una persona (criterio 4); chiede un solo dato, con il suo scopo;
- messaggio 4: l'opzione «più verde» scartata, con il motivo detto;
- messaggio 6: «confermata dal registro», cioè nessuna prenotazione fantasma;
- messaggio 7: è il pezzo del 2027, non della sandbox.

---

## 8. Pilota 2027 (ipotesi progettuale: 90 giorni)

### 8.1 Disegno

| Elemento | Proposta |
|---|---|
| **Contesto** | Un Municipio di Milano. Ipotesi: **Municipio 9**, coerente con la nostra ASST «Bicocca» della sandbox. In alternativa, il Municipio dell'ASST che accetta di sperimentare. |
| **Prestazioni** | Due prestazioni ambulatoriali con priorità B e D, per esempio una visita fisiatrica e una cardiologica (le stesse della sandbox). |
| **Utenti iniziali** | Cittadini che prenotano quelle prestazioni e **accettano** di provare il servizio (adesione volontaria). Gruppi da seguire a parte: chi dichiara un'esigenza di accesso, chi ha un accompagnatore, chi non parla italiano, chi ha più di 75 anni. |
| **Funzioni (massimo tre)** | **M1** sede chiara con accessibilità a tre stati; **M2** selezione con vincoli di raggiungibilità; **M3** controllo prima della partenza con riprenotazione. |
| **Soggetti (possibili interlocutori, nessuna collaborazione confermata)** | ASST (titolare del servizio e dei dati); gestore della rete regionale di prenotazione (agende e prenotazioni); Comune di Milano e Municipio (dati aperti, indirizzi, servizi per la disabilità); ATM (orari e stato degli impianti); associazioni di persone con disabilità e di pazienti (test e valutazione); medici di base del territorio. |
| **Ruolo del Comune (criterio 3 della giuria)** | Il Comune non gestisce le agende sanitarie, che sono di Regione e ASST. Nel pilota il Comune: **promuove** il servizio nel Municipio insieme all'ASST; **fornisce** i dati aperti (indirizzi DS634, orari GTFS con ATM, Area B); **collega** i servizi sociali e di trasporto per persone con disabilità, che sono suoi; **ospita** il canale assistito (sportelli del Municipio, custodi sociali) [2027, da verificare]. L'ASST resta titolare delle prenotazioni e dei dati sanitari. |
| **Dati e integrazioni indispensabili** | Agende e prenotazioni (lettura e scrittura tramite il CUP); accessibilità interna delle sedi, da rilevare all'inizio; GTFS ATM; indirizzi civici DS634. Lo stato in tempo reale degli impianti ATM è utile ma non indispensabile per partire. |
| **Assistenza umana** | Un operatore CUP dedicato, raggiungibile con un messaggio o una telefonata. Passaggio automatico all'operatore quando nessuna offerta rispetta i vincoli, il cittadino non risponde due volte o chiede una persona. |

### 8.2 Fasi

| Fase | Settimane | Cosa |
|---|---|---|
| **Avvio** | 1-3 | Rilevazione dell'accessibilità delle sedi coinvolte; misura della situazione iniziale (4 settimane di dati storici); test dei messaggi con 10-15 persone dei gruppi prioritari; formazione degli operatori. |
| **Sperimentazione «in ombra»** | 4-6 | Gli agenti propongono e l'operatore conferma ogni prenotazione. Si misura quante proposte l'operatore accetta senza modifiche. |
| **Sperimentazione attiva** | 7-11 | Gli agenti prenotano. L'operatore interviene sui passaggi previsti. Revisione settimanale degli indicatori divisi per gruppo. |
| **Valutazione** | 12-13 | Confronto con la situazione iniziale, interviste, decisione. |

**Condizioni per decidere:**
- **Continuare** se la visita riuscita migliora o resta uguale in **ogni** gruppo, se non ci sono prenotazioni fantasma e se nessuna priorità viene superata per colpa del servizio.
- **Correggere** se un indicatore peggiora in un solo gruppo: si ferma la funzione che lo causa e si rivede con le associazioni.
- **Interrompere** se c'è una prenotazione comunicata senza la conferma del registro, una red flag non passata all'emergenza, o un dato condiviso senza consenso.

### 8.3 Indicatori

**Situazione iniziale**: le 4-13 settimane precedenti per le stesse prestazioni e lo stesso territorio. Se non sono disponibili, un gruppo di confronto che prenota nel modo normale.

| # | Indicatore | Definizione e denominatore | Pilastro | Fonte | Confronto iniziale |
|---|---|---|---|---|---|
| 1 | **Visita riuscita** | check-in avvenuti ÷ prenotazioni con data nel periodo | tutti | registro di accettazione della struttura | stesso indicatore nel periodo precedente |
| 2 | **Entro la priorità** | prenotazioni con data entro la scadenza della classe ÷ prenotazioni | protocollo | CUP | periodo precedente |
| 3 | **Mancate presentazioni** | assenze senza disdetta ÷ prenotazioni con data nel periodo | mobilità | CUP e struttura | dato dell'ASST (il ~10% regionale è solo un riferimento di stampa, S5) |
| 4 | **Viaggi a vuoto** | arrivi in struttura per appuntamenti annullati o spostati senza avviso ÷ annulli della struttura | ambiente, mobilità | registrazione in accettazione (nuova, da introdurre) | 2 settimane di rilevazione prima dell'avvio |
| 5 | **Riprenotazione dopo un annullo** | annulli della struttura riprenotati entro la scadenza ÷ annulli della struttura | mobilità | CUP | periodo precedente |
| 6 | **Offerte compatibili** | offerte che rispettano i vincoli dichiarati ÷ offerte fatte a chi ha dichiarato vincoli | accessibilità, mobilità | registro delle decisioni degli agenti | rilevazione in ombra (settimane 4-6) |
| 7 | **Comprensione** | persone che rispondono bene a 3 domande (dove, quando, cosa portare) ÷ persone intervistate | accessibilità | breve questionario su un campione | test con i messaggi attuali |
| 8 | **Km stimati e mezzo dichiarato** | distanza media casa-sede (a livello di Municipio) della prenotazione scelta; quota di chi dichiara di usare i mezzi pubblici | ambiente | CUP più una domanda dopo la visita | prima offerta disponibile (km); domanda iniziale (mezzo) |

**Controllo di equità.** Ogni indicatore si calcola **per gruppo**: esigenza di accesso dichiarata, accompagnatore, lingua diversa dall'italiano, oltre 75 anni, canale assistito. Regola: *nessun gruppo può peggiorare rispetto alla propria situazione iniziale, anche se la media migliora*. Se succede, si applica la regola «correggere» (8.2).

**Cosa è cosa:**
- **Già osservato, documentato:** solo i risultati della sandbox in `team/PROBLEMS.md` e `team/pitch.md`, per esempio 2 ricevute su 61 conferme prima della correzione e 19 su 21 percorsi prenotati nella simulazione con l'anticipo minimo. Sono **risultati in simulazione**, non nel mondo reale.
- **Obiettivi del pilota:** gli indicatori qui sopra, con soglie da fissare insieme all'ASST dopo la misura iniziale. Proporre numeri prima sarebbe inventarli.
- **Stime fondate su ipotesi:** CO2 (6.3) e costi (9.2).

---

## 9. Business case minimo

### 9.1 Chi e perché

| Domanda | Risposta |
|---|---|
| **Chi usa il servizio** | Cittadini con una prenotazione ambulatoriale; accompagnatori delegati; operatori CUP. |
| **Chi ne beneficia** | Cittadini con difficoltà di accesso (visita che avviene); ASST (meno slot vuoti, meno telefonate per spostamenti); strutture (meno arrivi a vuoto in accettazione); in misura minore la città (traffico ed emissioni). |
| **Chi può acquistarlo o finanziarlo** | ASST o Regione, come parte della rete di prenotazione; per la parte sulla mobilità, possibile cofinanziamento del Comune; bandi di innovazione nella sanità digitale. **Nessun finanziamento è confermato.** |
| **Problema operativo che giustifica l'investimento** | Ogni mancata presentazione è uno slot perso; ogni annullo non comunicato genera un viaggio a vuoto e un reclamo; gli operatori passano tempo a riprenotare per telefono. |

### 9.2 Costi (stime con ipotesi dichiarate)

Le cifre sono in giorni-persona: la conversione in euro dipende dalle tariffe dell'ASST o del fornitore. Come ipotesi indicativa, 350-550 € al giorno-persona.

| Voce | Tipo | Stima | Ipotesi |
|---|---|---|---|
| Integrazione con agende e prenotazioni | iniziale | 40-80 giorni-persona | esiste un'interfaccia per altri sistemi; se no, il pilota non parte |
| Rilevazione dell'accessibilità delle sedi | iniziale | 0,5-1 giorno per sede | 10-20 sedi nel Municipio |
| Test con gli utenti e redazione dei testi | iniziale | 10-15 giorni-persona | con associazioni |
| Formazione degli operatori | iniziale | 2-3 giorni-persona più il tempo degli operatori | 5-10 operatori |
| Gestione tecnica e manutenzione | ricorrente | 0,2-0,5 persone a tempo pieno | — |
| Aggiornamento dei dati di accessibilità | ricorrente | 1-2 giorni al mese | segnalazioni dei cittadini e verifiche |
| Operatore dedicato | ricorrente | 0,5-1 persona a tempo pieno durante il pilota | da ridurre se l'indicatore 6 è alto |
| Calcolo e modelli linguistici | ricorrente | da misurare | dipende dal volume; nella sandbox i nostri agenti decidono con regole senza modello linguistico |

### 9.3 Lavoro degli operatori

| Aumenta | Si riduce |
|---|---|
| Casi complessi passati dagli agenti (nessuna offerta compatibile) | Telefonate per spostare o annullare |
| Verifica dell'accessibilità con le strutture | Spiegazioni ripetute su dove e quando |
| Supervisione nella fase in ombra | Riprenotazioni manuali dopo un annullo |

### 9.4 Risparmio di tempo e risparmio di denaro

- Uno **slot recuperato** è capacità in più, **non denaro risparmiato**, a meno che l'ASST stia pagando prestazioni aggiuntive per smaltire le liste d'attesa. Solo in quel caso diventa un risparmio reale.
- Un'**ora di operatore** risparmiata è denaro solo se l'organico si riduce o se quell'ora va a un altro servizio che altrimenti si comprerebbe. Più realisticamente, l'operatore si dedica ai casi difficili.
- Il **viaggio evitato** è un beneficio del cittadino (tempo, biglietto, permesso di lavoro), non dell'ASST.

### 9.5 Condizioni di sostenibilità dopo il pilota

1. I dati di accessibilità hanno un **proprietario** che li aggiorna, ed è la condizione più fragile.
2. Il servizio è dentro la **rete di prenotazione esistente**, non è un'app in più.
3. L'indicatore «visita riuscita» migliora **in ogni gruppo**.
4. Il costo ricorrente resta inferiore al valore degli slot recuperati, calcolato sulle prestazioni aggiuntive evitate.

### 9.6 Dove servono gli agenti e dove basta qualcosa di più semplice

| Passaggio | Serve un agente coordinato? | Perché |
|---|---|---|
| Scegliere lo slot mettendo insieme priorità, vincoli, accessibilità e più ASST | **Sì** | Più interlocutori (CUP, strutture, registro, ASST partner) e vincoli che si negoziano |
| Riprenotare dopo un annullo, entro la scadenza | **Sì** | Bisogna agire subito tra struttura, CUP e cittadino |
| Consenso con scopo per un'altra ASST | **Sì** | Coordinamento con regole sui dati |
| Indicazioni «come arrivare» | **No**: basta una pagina o un link al pianificatore ATM | Informazione statica |
| Promemoria del giorno prima | **No**: basta un SMS programmato | Esiste già in molti sistemi |
| Mappa dell'accessibilità delle sedi | **No**: bastano dati aperti | È un dataset, non una decisione |

Dirlo alla giuria è un vantaggio: **usiamo gli agenti solo dove c'è coordinamento.**

---

## 10. Priorità e pitch

### 10.1 Tabella delle funzioni

| Funzione | Problema risolto | Pilastri | Agenti | Evidenza disponibile | Dipendenze | Impegno | Priorità |
|---|---|---|---|---|---|---|---|
| Offerte entro la priorità, valide quando il cittadino decide | Slot già passati alla conferma | mobilità | CUP, strutture | **[TEAM]** anticipo minimo di 10 ore, `tools/sim_percorsi.py` (19/21 in simulazione) | — | fatto | base |
| Nessuna comunicazione senza conferma del registro | Prenotazioni fantasma | accessibilità (fiducia) | tutti | **[KIT]** regola −2; **[TEAM]** codice e test | — | fatto | base |
| Offerte varie per giorno e genere dopo un rifiuto | Preferenze dette a parole e ignorate | accessibilità, mobilità | CUP | **[TEAM]** `tools/test_cup_varieta.py`, commit `b7ce206` | conferma in console | fatto | base |
| **M1** Sede chiara: indirizzo, Municipio, accessibilità a 3 stati | Arrivo nella sede sbagliata, barriere impreviste | tutti e tre | CUP, strutture | **[KIT]** indirizzi e coordinate, campo `accessibility` del registro; **[TEAM]** agenti che dicono la propria via | dati di accessibilità reali | basso | **1** |
| **M2** Vincoli di raggiungibilità nella ricerca (giorni, fasce, carrozzina) | Offerte irraggiungibili, visite saltate | mobilità, accessibilità | CUP, strutture, ASST partner | **[TEAM]** MACH-1.2 nel consultorio con test; ospedale con 8 controlli falliti | protocollo tra ASST, dati delle sedi | medio | **2** |
| **M3** Controllo prima della partenza e riprenotazione | Viaggi a vuoto | ambiente, mobilità | CUP, strutture | **[TEAM]** riprenotazione dopo annullo (livello 6); controllo del giorno prima **[2027]** | canale proattivo, stato degli impianti ATM | medio | **3** |
| Distanza casa-sede per ordinare a parità | Km inutili | ambiente | CUP | **[SIM]** coordinate disponibili nella sandbox | consenso all'indirizzo o uso del Municipio | basso | dopo il pilota |
| Accompagnatore delegato | Esclusione digitale | accessibilità | CUP, registro | **[2027]** | regole regionali sulla delega | medio | dopo il pilota |
| Canale assistito (telefono, farmacia) | Esclusione digitale | accessibilità | operatore | **[2027]**; i canali regionali esistono già (S2) | integrazione con il Contact Center | alto | dopo il pilota |
| Orari compatibili con i mezzi pubblici | Uso dell'auto | ambiente, mobilità | CUP | **[2027]** | GTFS | medio | dopo il pilota |
| Coordinare più appuntamenti nello stesso giorno | Viaggi multipli | ambiente | CUP, specialista | **[2027]** | parere clinico | alto | rimandata |
| Informazioni su Area B e parcheggio | Multe, parcheggio | mobilità | CUP | **[2027]** | dati del Comune | basso | rimandata |
| Stima delle emissioni per singolo cittadino | — | ambiente | — | — | — | — | **scartata**: solo aggregata nel report del pilota |

**Le tre priorità: M1, M2, M3.** Sono le uniche che toccano tutti e tre i pilastri. Partono da cose che la sandbox ha già (indirizzi, vincoli, riprenotazione) e si misurano con la «visita riuscita».

**Da rimandare:** coordinamento di più appuntamenti (serve un parere clinico, rischio alto), Area B (utile ma marginale e richiede dati sull'auto), emissioni per cittadino (rischio di colpevolizzare chi non ha alternative), canale telefonico integrato (costo alto, meglio dopo che il pilota ha dimostrato valore).

### 10.2 Scaletta: 6 slide, 9 minuti

Ogni slide copre almeno uno dei cinque criteri ufficiali (10.4); la qualità del pitch (criterio 5) dipende dal filo unico: la storia di Giovanna dall'inizio alla fine.

| # | Titolo | Messaggio centrale | Prova o esempio | Tempo |
|---|---|---|---|---|
| 1 | **Una prenotazione non è una visita** | Il sistema chiude la pratica quando assegna lo slot; per molte persone il problema inizia lì. | Una giornata di Giovanna: ricetta B, deambulatore, figlia disponibile solo martedì e giovedì. Dato regionale sulle mancate presentazioni (~10%, dichiarazione di stampa, S5). | 1:15 |
| 2 | **La nostra tesi e la nostra regola** | «Una prenotazione è riuscita quando la visita avviene.» *Prima sicuri, poi raggiungibili, poi scelti, poi più sostenibili.* | La tabella dei 4 livelli; il caso in cui scegliamo l'auto. | 1:15 |
| 3 | **Come funziona: Giovanna** | Cinque agenti, ognuno con il suo mestiere; il cittadino vede un solo percorso. | La conversazione dimostrativa (7.1), messaggi 1-6, con le tre cose da notare evidenziate. | 2:00 |
| 4 | **Cosa abbiamo dimostrato in gara** | Nella sandbox, con dati e test, abbiamo già i mattoni: offerte valide quando si decide, nessuna prenotazione fantasma, preferenze dette a parole rispettate, vincoli di accesso, riprenotazione. | Prima e dopo dalla console: 2 ricevute su 61 conferme → correzione → 19/21 in simulazione. Etichette [KIT] e [TEAM] visibili. Distinguere ciò che è simulato. | 1:30 |
| 5 | **Tre pilastri, numeri onesti** | La mobilità e l'accessibilità fanno avvenire la visita; l'ambiente guadagna dai viaggi a vuoto evitati, ed è un guadagno piccolo che diciamo. | Tabella viaggi evitati / km / cambio di mezzo; simulazione di 32 kg di CO2 in 90 giorni **etichettata SIMULAZIONE**. | 1:30 |
| 6 | **Pilota 2027: 90 giorni, un Municipio, tre funzioni** | È piccolo, misurabile, con regole chiare per fermarsi. | Fasi, 8 indicatori, controllo di equità per gruppo, condizioni per interrompere. Governance: dati con scopo, registro delle decisioni, operatore sempre raggiungibile. | 1:30 |
| | | | **Totale** | **9:00** |

### 10.3 Testo per l'apertura (30 secondi)

> «Giovanna ha 78 anni e una ricetta per una visita entro dieci giorni. Il sistema le trova un posto: giovedì alle 9, al terzo piano, dall'altra parte della città. Per il sistema la pratica è chiusa. Per Giovanna la visita non avverrà mai. Noi pensiamo che una prenotazione sia riuscita solo quando la visita avviene. In questa notte abbiamo costruito cinque agenti che rendono possibile questa idea, e oggi vi mostriamo come portarla in un Municipio di Milano nel 2027.»

### 10.4 Collegamento ai criteri ufficiali (5 criteri × 1-5 punti)

| Criterio | Slide | Frase da dire | Prova da mostrare |
|---|---|---|---|
| **1. Pertinenza per Milano** | 1, 6 | «A Milano una visita su dieci prenotate non avviene (dato regionale dichiarato). Chi la perde è spesso chi fa più fatica ad arrivare.» | Dato di stampa sulle mancate presentazioni (S5, da citare come dichiarazione); accessibilità della metro (S3); indirizzi reali del Comune già nella sandbox; pilota nel Municipio 9 |
| **2. Impatto e accessibilità** | 2, 3, 5 | «Misuriamo la visita avvenuta, gruppo per gruppo. Se un gruppo peggiora, ci fermiamo.» | Indicatore 1 e controllo di equità (8.3); scenario di Giovanna; test di comprensione fatto con persone vere (attività 11.2) |
| **3. Fattibilità (il Comune)** | 4, 6 | «Il Comune porta ciò che già ha: dati aperti, Municipio, servizi per la disabilità. L'ASST porta le agende. Noi portiamo il coordinamento.» | Tabella «chi fa cosa» (8.1); dati già esistenti (GTFS, indirizzi DS634); mattoni già funzionanti in gara; costi a intervalli; condizioni per fermarsi |
| **4. Trasparenza e governance** | 2, 3, 6 | «L'agente dice chi è, cosa fa e perché propone quel posto. Le decisioni importanti restano a una persona.» | Messaggi 2, 4 e 6 della demo; accessibilità in tre stati; nessun annuncio senza conferma del registro; elenco delle decisioni umane (sezione 3, 4.2 punto 5) |
| **5. Qualità del pitch** | tutte | Problema → regola → persona → prova → pilota | Scaletta 10.2 cronometrata; una sola storia dall'inizio alla fine |

---|---|---|
| **Rilevanza per Milano** | Slide 1, 6 | Indirizzi reali di Milano (dataset del Comune) già nella sandbox; Municipi; ATM; pilota in un Municipio |
| **Impatto e accessibilità** | Slide 2, 3, 5 | Metrica «visita riuscita»; controllo di equità per gruppo; test con persone che vivono la barriera |
| **Fattibilità del pilota 2027** | Slide 4, 6 | Mattoni già nella sandbox; tre funzioni; fasi; costi a intervalli; condizioni per fermarsi |
| **Trasparenza e governance** | Slide 2, 6 | Accessibilità a tre stati; dati con scopo e minimi; nessun annuncio senza conferma del registro; registro delle decisioni per percorso; operatore sempre raggiungibile |
| **Originalità** | Slide 2 | Il servizio è giudicato sulla visita avvenuta, non sullo slot; la regola dei conflitti dice anche quando rinunciare all'opzione più verde |

---

## 11. Domande, attività e informazioni da chiedere

### 11.1 Cinque domande difficili della giuria

1. **«Nella gara questi criteri non danno punti. Perché dovremmo crederci?»**
   Perché la gara premia la visita avvenuta: il check-in vale +2. Abbiamo già visto in console che le prenotazioni falliscono per motivi pratici, come slot passati e giorni detti a parole. Mobilità e accessibilità sono la stessa logica portata nel mondo reale, e il pilota la misura con lo stesso indicatore.

2. **«Raccogliete dati sensibili sulla disabilità?»**
   No. Chiediamo un'esigenza funzionale («serve un accesso senza scale?»), solo quando serve a scegliere l'offerta, e vale solo per quel percorso. La sandbox ha il campo «disabilità», e abbiamo scelto di non usarlo.

3. **«Se l'ascensore è rotto il giorno della visita?»**
   Diciamo sempre se l'accessibilità è verificata, dichiarata o sconosciuta. Il controllo del giorno prima è una funzione del pilota: usa i dati che ATM pubblica già per i cittadini, se diventano accessibili anche ad altri sistemi. Se non lo diventano, l'operatore chiama la struttura. Non promettiamo ciò che non possiamo verificare.

4. **«Il beneficio ambientale non è troppo piccolo?»**
   Sì, ed è per questo che lo diciamo. Misuriamo i viaggi a vuoto evitati, che sono certi; i chilometri e le emissioni li stimiamo con un metodo dichiarato. Il valore principale è l'accesso; l'ambiente è un effetto collaterale positivo, mai un motivo per spingere qualcuno verso un'opzione che non può usare.

5. **«Perché agenti e non un sistema di prenotazione migliore?»**
   Dove basta un SMS o una pagina usiamo un SMS o una pagina. Gli agenti servono dove bisogna coordinare più soggetti con regole: CUP, strutture, registro, altre ASST e consensi. Questo è il problema che abbiamo affrontato in gara, ed è quello in cui i sistemi separati di oggi non si parlano.

### 11.2 Tre attività che puoi fare subito (ruolo non tecnico)

1. **Chiedere agli organizzatori il formato della finale** (solo slide o anche demo dal vivo, tempo per le domande). I criteri sono confermati dalla slide ufficiale (1.1).
2. **Fare un test di comprensione dei messaggi** con 3-5 persone (un genitore anziano, una persona che parla poco l'italiano): leggono il messaggio 6 dello scenario e rispondono a «dove? quando? cosa porti?». In 20 minuti hai una prova reale per la slide 3.
3. **Preparare le slide 1, 2 e 5** con i testi di questo documento e prova la scaletta a voce con un cronometro. Le slide 3, 4 e 6 dipendono dalle risposte degli sviluppatori (11.3).

### 11.3 Cosa chiedere agli sviluppatori

| Domanda | A chi | Perché |
|---|---|---|
| Possiamo mostrare in console un percorso vero con **check-in avvenuto**, dopo le correzioni delle 10:00? need_id e righe del verdetto. | Andrei, Alberto | Prova per la slide 4 |
| Il registro della sandbox (`world`) riporta `districts` e `accessibility` per le nostre strutture? Con quali valori? Il consultorio è davvero «non accessibile»? | Alberto (strutture) | Contraddizione C5; base di M1 |
| I criteri `days`, `after`, `before` e `wheelchair` funzionano nel CUP e nell'ospedale, o solo nel consultorio? Perché falliscono 8 controlli sull'ospedale? | Abed (CUP), Andrei (ospedale) | Evidenza di M2 |
| La riprenotazione dopo un annullo della struttura è avvenuta almeno una volta in console? need_id? | Abed, Andrei | Evidenza di M3 e del viaggio a vuoto evitato |
| Il CUP mette indirizzo e Municipio della sede nell'offerta? Se no, quanto costa aggiungerlo senza rischiare l'audit? | Abed | M1 dimostrabile in gara |
| Possono aggiornare `docs-kit/` con il kit pubblico (profilo del cittadino e tono)? | chiunque | Contraddizione C1 |
| Qual è l'ultimo dato vero della console per «visite riuscite ÷ prenotazioni»? | Alberto, Andrei | Numero di partenza della slide 4 |

### 11.4 Domande essenziali per te

- La finale è solo pitch o anche demo dal vivo? Se c'è la demo, conviene mostrare un percorso vero della console invece della conversazione simulata.
- Avete già un contatto con un'ASST, il Comune o un'associazione? Se sì, cambia la slide 6: da «possibili interlocutori» a un nome.

---

## 12. Fonti

**Stato delle verifiche.** In questo ambiente la rete blocca i siti istituzionali: `regione.lombardia.it`, `atm.it`, `comune.milano.it`, `dati.comune.milano.it`, `isprambiente.gov.it`, `projectnandaitaly.ai`. Le fonti qui sotto sono state **lette come risultati di ricerca il 21/11/2026, senza aprire la pagina**. Prima del pitch vanno aperte e verificate su un computer normale.

| # | Fonte | Cosa sostiene | Data del dato |
|---|---|---|---|
| KIT | [projectnandaitaly/mach-hackathon-kit](https://github.com/projectnandaitaly/mach-hackathon-kit) — `docs/kit/e19-rules.md`, `city-cli/src/city_index/civics.json`, `city-cli/src/city_deploy/schemas/profiles/mhm/1.0/card.json` | Rubrica, profilo del cittadino, indirizzi e coordinate, campi `districts` e `accessibility` | commit `6e722d9`, 21/11/2026 00:28 UTC (**letto direttamente**) |
| S1 | [Quotidiano Sanità, nuovo Piano nazionale liste d'attesa 2026-2028](https://www.quotidianosanita.it/governo-e-parlamento/liste-d-attesa-il-nuovo-piano-nazionale-2026-2028-all-ultimo-miglio-tutte-le-agende-nel-cup-disdetta-obbligatoria-e-percorsi-di-tutela-per-i-pazienti/); [modulo di monitoraggio PNGLA, aprile 2026](https://www.asl3nuoro.it/wp-content/uploads/2026/06/Monitoraggio-ex-ante-PNGLA25_Aprile_2026.pdf) | Classi U 72 ore, B 10 giorni, D 30/60 giorni, P 120 giorni; agende nel CUP e disdetta obbligatoria | 2026 |
| S2 | [Regione Lombardia, prenota online](https://www.regione.lombardia.it/wps/portal/istituzionale/HP/conosci-la-tua-sanita/prenota-online); [prenotazione online visite ed esami](https://www.regione.lombardia.it/sanita/prenotazioni-e-tempi-d-attesa/prenotazione-online-visite-esami) | Canali regionali (PrenotaSalute, Salutile, 800 638 638, farmacie), «Consulta disponibilità», disdetta | consultato il 21/11/2026 (non aperto) |
| S3 | [ATM, accessibilità in tempo reale](https://www.atm.it/en/AltriServizi/Disabili/Pages/realtimeaccessibility.aspx); [Protocollo ATM-LEDHA, maggio 2024](https://superando.it/files/2024/07/protocollo-atm-ledha-milano-maggio-2024.pdf); [Il Giorno, accessibilità dei mezzi ATM in tempo reale](https://www.ilgiorno.it/milano/cronaca/aggiornamenti-in-tempo-reale-sullaccessibilita-dei-mezzi-atm-a98d3f76) | Stato di ascensori e montascale su sito e app; protocollo con LEDHA. Un comunicato ATM dell'11/02/2026 (riportato nei risultati) parla di 18 stazioni rese accessibili | 2024-2026 |
| S4 | [Syed, Gerber, Sharp, *Traveling Towards Disease*, J Community Health 2013 (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/4265215) | Le barriere di trasporto causano appuntamenti mancati o rinviati (61 studi, Stati Uniti) | 2013 |
| S5 | [Quotidiano Sanità, «No show» in Lombardia](https://www.quotidianosanita.it/regioni-e-asl/no-show-in-lombardia-con-mancata-disdetta-esami-e-visite-pagamento-ticket-anche-per-cittadini-esenti/) | Mancate presentazioni scese a circa il 10% secondo l'assessore regionale; ticket anche agli esenti in caso di mancata disdetta | 2024 (dichiarazione di stampa, non verificata) |
| S6 | [Mobility Database, feed GTFS ATM](https://mobilitydatabase.org/feeds/gtfs/mdb-2666); [gtfs.org, accessibilità](https://gtfs.org/getting_started/features/accessibility) | File GTFS sul portale del Comune con l'accessibilità delle fermate; nel GTFS un campo vuoto significa «nessuna informazione» | feed con validità fino al 12/06/2026: potrebbe esisterne uno più recente |
| S7 | [Comune di Milano, taxi accessibili a persone con disabilità](https://www.comune.milano.it/en/servizi/taxi-accessibili-a-persone-con-disabilita) | Esistono taxi attrezzati per la carrozzina; regole e prenotazione da verificare | consultato il 21/11/2026 (non aperto) |
| S8 | [Comune di Milano, Area B](https://www.comune.milano.it/aree-tematiche/mobilita/area-b) | Calendario dei divieti per classe Euro; le fonti secondarie non concordano su alcune date | da verificare |
| S9 | [ISPRA, emissioni specifiche di anidride carbonica (annuario)](https://annuario.isprambiente.it/sys_ind/906); [banca dati dei fattori di emissione del trasporto stradale](https://fetransp.isprambiente.it/) | Circa 167 g CO2/km: media per l'uso reale su strada delle auto in Italia, 2019 | 2019 (da aggiornare con la banca dati) |
| S10 | [Agenda Digitale, Digital Omnibus e AI Act](https://www.agendadigitale.eu/sicurezza/accordo-su-digital-omnibus-cosi-leuropa-rinvia-gli-obblighi-ai-act/) | Obblighi per i sistemi IA ad alto rischio dell'Allegato III spostati al 2 dicembre 2027 (accordo del 2026; adozione formale da verificare) | 2026 |
| S11 | [AgID, linee guida sull'accessibilità dei servizi (European Accessibility Act)](https://www.agid.gov.it/it/notizie/eaa-consultazione-linee-guida-agid-accessibilita-dei-servizi) | Obblighi di accessibilità dei servizi digitali dal 28/06/2025 (d.lgs. 82/2022) | 2025-2026 |

**Nota sulla governance (da verificare con un legale o con il responsabile della protezione dei dati).** Un sistema che aiuta ad accedere a servizi sanitari pubblici potrebbe ricadere tra i sistemi IA «ad alto rischio» dell'AI Act. Gli obblighi di questa categoria sono stati spostati a fine 2027 (S10): il pilota cade proprio in questo periodo, e conviene progettarlo già con registro delle decisioni, supervisione umana e documentazione. È anche un argomento di fattibilità per la giuria.
