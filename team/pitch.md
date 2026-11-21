# Vision 2027 — p4radigm: Cura Raggiungibile

> **Versione definitiva per la finale.** È organizzata sui quattro criteri della giuria: Pertinenza, Impatto, Fattibilità, Trasparenza. Il quinto criterio, la qualità del pitch, è coperto dalla scaletta della sezione 7.
> Approfondimenti (business case, emissioni, scenari, indicatori completi): `team/vision-2027-pilastri.md`.
>
> **Etichette:** **[KIT]** scritto nel kit della sandbox · **[TEAM]** codice o test nostro, da confermare in console · **[SIM]** simulazione · **[2027]** proposta per il pilota · **[REPORT]** dato del report su Milano del 21/11/2026, fonte citata lì · **[VERIFICATO]** controllato da noi con una ricerca.

---

## La Vision in un minuto

**Il problema.** Nel 2025 Milano ha reso accessibili tutte le stazioni della metro. Eppure una persona in carrozzina può non arrivare alla sua visita: l'ascensore dove cambia linea è guasto, il marciapiede davanti all'ambulatorio ha un paletto, nel pomeriggio ci sono 34 gradi. **Le stazioni sono accessibili. I viaggi non sempre.**

**L'idea.** Un navigatore può cambiare strada. Solo chi gestisce l'agenda può cambiare l'appuntamento. *Cura Raggiungibile* unisce due agenti:
- **l'Agente Percorsi del Comune**, che dice se un viaggio è fattibile per quella persona, oggi, e cosa non riesce a verificare;
- **gli agenti dell'ASST**, che scelgono o spostano l'appuntamento entro la priorità decisa dal medico.

**Le cinque promesse al cittadino** (ognuna ha un indicatore nella sezione 3):
1. **Non parti per una visita annullata.**
2. **Se il viaggio diventa impossibile, ti proponiamo un'alternativa prima che tu esca di casa.**
3. **Non ti diciamo mai "accessibile" se non l'abbiamo verificato.**
4. **Quando chiedi una persona, risponde una persona.**
5. **I tuoi dati sanitari non escono dall'ASST.**

**Il pilota.** 90 giorni nel Municipio 8 (Quarto Oggiaro–Vialba–Musocco), dove la vulnerabilità sociale incontra il trasporto pubblico più debole. Si misurano le **visite avvenute, gruppo per gruppo**. Si ferma se un gruppo peggiora.

---

## La Vision 2027 in una slide

> **Nel 2027, a Milano, nessuno perde una visita per strada.** Il servizio sanitario conosce il viaggio. Se il viaggio diventa impossibile, cambia l'appuntamento prima che la persona rinunci.

| Pilastro | Oggi | Nel 2027 |
|---|---|---|
| **Accessibilità** | «Accessibile» vale per la stazione, non per il viaggio intero | Ogni appuntamento dice cosa è verificato, tratto per tratto. Le barriere trovate dai pazienti diventano dati del Comune |
| **Mobilità** | Se il viaggio salta, il cittadino rinuncia o riprenota da solo | Se un ascensore si guasta o una linea si ferma, il servizio propone un altro orario o un'altra sede, la sera prima |
| **Ambiente** | Caldo e smog sono avvisi generici, uguali per tutti | Nei giorni di allerta chi è fragile può scegliere un orario più sicuro. E nessuno parte per una visita annullata |

**Misura del successo:** le visite avvenute, gruppo per gruppo.

**Roadmap (proposta; ogni passo dipende dagli indicatori del precedente):**
- **2027 · Pilota.** 90 giorni nel Municipio 8, prima in ombra.
- **2028 · Tutta la città.** I 9 Municipi e le ASST milanesi.
- **2029 · Oltre la sanità.** Anagrafe, scuole e servizi sociali usano l'Agente Percorsi.
- **2030 · Città che impara.** Le barriere segnalate guidano i lavori del PEBA.

**Presentazione:** 7 slide nell'artifact «Cura Raggiungibile». Alla scaletta della sezione 7 si aggiunge la slide «Vision 2027» dopo la prima. Tempi:

| Slide | Tempo |
|---|---|
| Problema | 1:00 |
| Vision | 1:15 |
| Come funziona | 1:00 |
| Demo | 1:45 |
| Impatto | 1:00 |
| Fattibilità e roadmap | 1:30 |
| Trasparenza | 1:00 |
| **Totale** | **8:30** |

---

## 1. PERTINENZA — quanto è urgente per Milano, e chi lo vive

### 1.1 Perché è urgente oggi

| Fatto | Fonte | Cosa significa |
|---|---|---|
| **Tutte le stazioni metro accessibili nel 2025**; 43 ascensori e 28 montascale nuovi a febbraio 2026 | Comune, ATM [REPORT] | Le infrastrutture ci sono. Il problema adesso è la **catena** del viaggio: basta un anello rotto. |
| **65 taxi attrezzati su 5.243 licenze**; 10 delle 50 nuove licenze riservate assegnate | Comune, 2025 [REPORT] | Quando la catena si rompe, il piano B per chi è in carrozzina quasi non esiste. |
| Il caldo estremo aumenta del **22%** il rischio di emergenze cardiovascolari in **18 distretti** dove vive il **23%** dei milanesi | Politecnico–AREU [REPORT] | Il caldo è un problema sanitario e colpisce in modo diseguale. |
| **66 giorni oltre il limite di PM10** a viale Marche nel 2025, contro i 35 consentiti | Legambiente, Mal'Aria 2026 [VERIFICATO] | Chi è fragile vorrebbe uscire meno nei giorni critici, ma la visita è fissata. |
| Tra il 2016 e il 2024 la metro è cresciuta del 33%, ma tram **−19%**, filobus **−17%**, bus **−15%** | TRASPOL, Politecnico [REPORT] | Pesa di più dove la metro non arriva, cioè in periferia. |
| **Non esiste un dataset pubblico dei marciapiedi** (gradini, larghezza, rampe, ostacoli) | Report; il Comune stesso prevede di «perfezionare la mappatura» delle barriere nel DUP 2025-2027 [REPORT] | È il dato che manca per dire se un viaggio è davvero accessibile. |
| Il nuovo piano nazionale liste d'attesa 2026-2028 vuole **tutte le agende nel CUP e la disdetta obbligatoria** | Quotidiano Sanità [ricerca, da riaprire] | Le visite perse costano al sistema: arriva un obbligo di gestirle meglio. |

**Perché proprio adesso:** l'infrastruttura c'è, i dati ci sono, l'obbligo di gestire le agende arriva. Manca solo chi mette insieme queste informazioni nel momento in cui si sceglie un appuntamento.

### 1.2 Chi lo vive

| Chi | Il suo ostacolo a Milano | Fonte |
|---|---|---|
| **Persone in carrozzina o con deambulatore** | Una catena di sei anelli: mezzo, fermata, ascensore, attraversamento, marciapiede, ingresso | [REPORT], PEBA, LEDHA (1.024 segnalazioni nel 2025, non solo Milano) |
| **Anziani nei distretti vulnerabili al caldo** (per esempio Buenos Aires–Porta Venezia, Loreto–Casoretto) | Caldo, tempi di cammino lunghi, impianti da cui dipendono | Politecnico–AREU [REPORT] |
| **Residenti delle periferie con poco trasporto** (Quarto Oggiaro–Vialba–Musocco, Figino, Baggio, Barona, Chiaravalle) | Più cambi, più attesa, meno alternative | Transform Transport [REPORT] |
| **Donne che rientrano la sera** | Il 57% ha paura a camminare da sola di notte (contro il 28% degli uomini); il 20,2% non esce la sera | Comune, 2024 [REPORT]; percezione e reati non coincidono |
| **Caregiver** | Organizzano il viaggio di un'altra persona, spesso a distanza | Ipotesi da verificare con le interviste (sezione 8) |

### 1.3 Perché il viaggio verso la cura, e non un viaggio qualunque

Il report usa come esempio del problema irrisolto proprio questo: *«raggiungi questa visita medica in carrozzina evitando caldo, ascensori guasti e tratti pedonali problematici»*.

| Un viaggio qualunque | Il viaggio verso una visita |
|---|---|
| Se salta, si rimanda | Se salta, **la priorità clinica scade** e il posto va perso |
| Un navigatore cambia strada | **Solo chi gestisce l'agenda cambia orario, sede o giorno** |
| Spesso deciso all'ultimo minuto | **Noto con giorni di anticipo**: si può controllare prima |
| Fatto spesso da persone autonome | Fatto spesso da **chi ha più ostacoli** |

---

## 2. Come funziona Cura Raggiungibile

### 2.1 Due agenti, due titolari

```
                       cittadino (chat, telefono o sportello del Municipio)
                                       │
            ┌──────────────────────────▼──────────────────────────┐
            │  AGENTI DELL'ASST  (titolare: ASST)                  │
            │  medico di base · CUP · ospedale · specialista ·     │
            │  consultorio                                         │
            │  decide: priorità, agenda, prenotazione, consenso    │
            └──────────┬──────────────────────────────▲───────────┘
   chiede SOLO:        │                              │  risponde, tratto per tratto:
   quartiere, sede,    │                              │  VERIFICATO · PROBABILE ·
   orario, esigenza    │                              │  NON VERIFICABILE, con fonte e ora
   ("senza scale")     │                              │
            ┌──────────▼──────────────────────────────┴───────────┐
            │  AGENTE PERCORSI DEL COMUNE  (titolare: Comune)      │
            │  orari GTFS · stato degli impianti ATM · barriere    │
            │  segnalate · allerte caldo e aria · Spazi Freschi    │
            └──────────────────────────▲──────────────────────────┘
                                       │
                     segnalazioni delle barriere dai pazienti
```

### 2.2 La regola per decidere

> **Prima sicuri, poi raggiungibili, poi scelti, poi più sostenibili.**

1. **Sicuri.** La priorità e la ricetta decise dal medico non cambiano mai. Una red flag va all'emergenza. Non si propone un viaggio con un'allerta rossa sul percorso.
2. **Raggiungibili.** Un'offerta con un tratto non verificabile, per chi ha chiesto «senza scale», non va per prima. Se è l'unica, si dice e si chiama l'operatore.
3. **Scelti.** Decide il cittadino, sapendo cosa è verificato e cosa no.
4. **Più sostenibili.** A parità, prima l'opzione con meno auto e meno chilometri.

**L'ambiente ha due facce:**
- **L'ambiente che colpisce il cittadino** (caldo, smog, nubifragi) è al livello 2: per chi è fragile è una condizione per arrivare.
- **L'impatto del viaggio sull'ambiente** (emissioni) è al livello 4: si migliora a parità di condizioni.

**Quando rinunciamo all'opzione più verde.** Con l'ascensore guasto, a una persona in carrozzina proponiamo il taxi attrezzato. Lo prenota l'operatore in anticipo, perché i taxi attrezzati sono pochi.

### 2.3 La demo: Lucia, Quarto Oggiaro [SIM]

> **SIMULAZIONE.** L'Agente Percorsi, lo stato degli impianti e le allerte non esistono nella sandbox della gara.

Lucia, 72 anni, in carrozzina. Visita fisiatrica con priorità D domani alle 15:00: bus più metro con un cambio.

> **1. CUP → Lucia** *(il giorno prima, 18:00)*: Buonasera Lucia, sono l'assistente automatico del centro prenotazioni. Per parlare con una persona scriva «operatore». Ho fatto controllare il viaggio di domani dal servizio percorsi del Comune: l'ascensore della stazione dove cambia linea risulta **fuori servizio** (dato ATM delle 17:45), e domani pomeriggio è prevista un'**allerta caldo**.
>
> **2. CUP → Lucia:** Ecco tre possibilità, tutte entro la data indicata dal suo medico.
> **A)** Domani alle **9:30**, in un'altra sede raggiungibile con **un solo bus accessibile**; la fermata è a 150 metri dall'ingresso.
> **B)** Dopodomani alle **10:00**, nella sede di sempre, se l'ascensore torna in funzione: glielo confermo domani sera.
> **C)** Tenere le 15:00 con un **taxi attrezzato** prenotato dall'operatore. Sono pochi: va chiesto stasera.
> La visita delle 15:00 resta valida finché lei non sceglie. Quale preferisce?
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
> **8. CUP → Lucia:** Grazie. Ho inviato la segnalazione al Comune (via Esempio 12, paletto davanti all'ingresso) e ho segnato la sede come «ostacolo segnalato» per i prossimi pazienti, finché non viene verificata.

---

## 3. IMPATTO — il beneficio è concreto, anche per chi ha più ostacoli?

### 3.1 Cosa cambia per ogni gruppo

| Chi | Oggi | Con Cura Raggiungibile | Come lo misuriamo |
|---|---|---|---|
| **Persona in carrozzina** | Scopre l'ascensore guasto quando è già in viaggio, e rinuncia | La sera prima riceve tre alternative, tra cui il taxi attrezzato prenotato dall'operatore | Visite avvenute; spostamenti proposti e accettati |
| **Anziano nei giorni di caldo** | Visita alle 15 con 34 gradi | Gli viene proposto il mattino, insieme allo Spazio Fresco più vicino alla sede | Spostamenti per allerta proposti e accettati; visite avvenute nei giorni di allerta |
| **Residente di Quarto Oggiaro** | Tre offerte qualsiasi, magari con due cambi | A parità, prima la sede raggiungibile con meno cambi; i tempi di viaggio sono scritti | Visite avvenute e mancate presentazioni per zona |
| **Donna che rientra la sera** | Appuntamento alle 18 d'inverno | Può scrivere «non dopo le 17» e diventa un vincolo di ricerca, anche in altre ASST | Offerte che rispettano il vincolo |
| **Chi non ha smartphone o parla poco l'italiano** | Rischia di non capire o di non rispondere | Telefono e sportello del Municipio, con un operatore che usa lo stesso servizio; messaggi semplici nella sua lingua | Percorsi completati con canale assistito; test di comprensione |
| **Tutti** | Partono per visite annullate | Avviso e riprenotazione prima di partire | Viaggi a vuoto |
| **Il Comune** | Non sa dove sono le barriere vicino ai luoghi di cura | Riceve segnalazioni precise con luogo e ora | Segnalazioni inviate e risolte |

### 3.2 Le cinque promesse e i loro indicatori

| Promessa | Indicatore | Obiettivo |
|---|---|---|
| 1. Non parti per una visita annullata | **Viaggi a vuoto** ÷ annulli della struttura, tra chi aderisce | Fortemente ridotti rispetto alla situazione iniziale (soglia da fissare dopo la misura) |
| 2. Alternativa prima di uscire di casa | Viaggi diventati impossibili con un'alternativa proposta **prima della partenza** ÷ viaggi diventati impossibili | Soglia da fissare dopo la misura |
| 3. Mai «accessibile» se non verificato | **Falsi «verificato»**: tratti dichiarati verificati e trovati impraticabili | **Zero.** Uno solo che mette a rischio una persona ferma il pilota |
| 4. Una persona quando la chiedi | Tempo di risposta dell'operatore alle richieste di «operatore» o «aiuto» | Soglia da concordare con l'ASST |
| 5. Dati sanitari dentro l'ASST | Dati sanitari arrivati all'Agente Percorsi | **Zero**, verificato con un audit |

**Indicatore principale:** **visite avvenute ÷ visite prenotate.** Nella sandbox lo misuriamo già: il check-in è registrato e vale +2 [KIT].

### 3.3 Protezione di chi ha più ostacoli

- **Ogni indicatore si calcola per gruppo**: carrozzina o deambulatore, oltre 75 anni, lingua diversa dall'italiano, canale assistito, residenti del Municipio 8.
- **Regola di arresto:** se un gruppo peggiora rispetto alla propria situazione iniziale, **la funzione si ferma**, anche se la media migliora.
- **Canale assistito dal primo giorno**: chi non usa la chat ha lo stesso servizio tramite l'operatore.
- **Adesione volontaria**: chi non vuole il servizio prenota come oggi.

### 3.4 L'ambiente, con onestà

- **Misurato:** viaggi a vuoto evitati.
- **Stimato:** chilometri risparmiati.
- **Dichiarato dal cittadino:** cambio di mezzo.

Le emissioni evitate sono **piccole**: in una simulazione con ipotesi dichiarate sono circa 32 kg di CO2 in 90 giorni (`vision-2027-pilastri.md`, sezione 6.3, **[SIM]**). Il beneficio ambientale grande è un altro: **proteggere dal caldo e dallo smog chi è fragile, senza fargli perdere la cura.**

---

## 4. FATTIBILITÀ — il Comune potrebbe davvero metterlo in servizio?

### 4.1 Chi fa cosa

Il Comune non gestisce le agende sanitarie, che sono di Regione e ASST. **Mette in servizio ciò che è suo**: l'Agente Percorsi, costruito sui suoi dati e riusabile anche per anagrafe, servizi sociali e scuole.

| Soggetto | Ruolo nel pilota | Stato |
|---|---|---|
| **Comune di Milano** | Titolare dell'Agente Percorsi; dati aperti; riceve le segnalazioni | possibile partner |
| **Municipio 8** | Sportello come canale assistito; coinvolgimento dei residenti | possibile partner |
| **ASST del territorio** | Agende, prenotazioni, operatori CUP; titolare dei dati sanitari | possibile partner |
| **ATM** | Stato di ascensori e montascale | da negoziare |
| **ARPA Lombardia** | Qualità dell'aria | fonte pubblica |
| **Associazioni** (per esempio LEDHA) e **AREU** | Test con le persone; vulnerabilità al caldo | possibili partner |

**Nessuna collaborazione è confermata.**

### 4.2 Dati: cosa esiste, cosa manca

| Dato | Dove | Stato | Se manca |
|---|---|---|---|
| Orari e fermate del trasporto pubblico (GTFS) | Portale del Dato, dataset **DS929**, aggiornato periodicamente | Esiste, aperto [REPORT] | — |
| Indirizzi e coordinate | Comune, dataset **DS634**: la sandbox della gara lo usa già | Esiste, aperto [KIT] | — |
| Spazi Freschi (116 nel 2026) | Comune | Esiste [VERIFICATO] | — |
| Qualità dell'aria | ARPA Lombardia, open data regionali | Esiste [REPORT] | — |
| Stato di ascensori e montascale | ATM, app «Informazioni senza barriere» | Pubblico per i cittadini; **interfaccia per altri sistemi non documentata** | **Il pilota parte lo stesso:** la sera, un operatore controlla l'app ATM per le visite del giorno dopo di chi ha chiesto il controllo. Ipotesi: 20-60 visite al giorno, 2-3 minuti ciascuna, cioè 1-3 ore di lavoro |
| Accessibilità delle sedi sanitarie | ASST | Da rilevare | Rilevazione all'avvio: mezza giornata o un giorno per sede |
| Marciapiedi | **Non esiste** | Gap principale [REPORT] | Sempre «non verificabile»; le segnalazioni dei pazienti cominciano a riempirlo |

### 4.3 Sistemi

- **Agenti dell'ASST**: è quello che abbiamo costruito in gara.
  - Cinque agenti che parlano con un registro delle prenotazioni, gestiscono consenso, priorità e annulli e coordinano più ASST [KIT, TEAM].
  - Nel 2027 il registro della sandbox diventa il sistema di prenotazione dell'ASST, tramite un'interfaccia da concordare.
- **Agente Percorsi del Comune**: un servizio nuovo, che risponde a una domanda sola. Usa il Portale del Dato (catalogo CKAN con API) e i dati ATM.
- **Canale delle segnalazioni**: quello che il Comune usa già. Da individuare con il Comune quale, e non lo diamo per scontato.

### 4.4 Persone

| Ruolo | Chi | Impegno (ipotesi) |
|---|---|---|
| Responsabile del servizio | Comune e ASST, uno per parte | Parte del tempo |
| Operatore dedicato | CUP dell'ASST | 0,5-1 persona durante il pilota |
| Responsabile dei dati di accessibilità | Comune (strade) e ASST (sedi) | 1-2 giorni al mese |
| Gestione tecnica | Fornitore o ufficio informatico | 0,2-0,5 persone |
| Mediatori e associazioni | Terzo settore | Test iniziali e finali |

### 4.5 I 90 giorni

| Settimane | Fase | Cosa |
|---|---|---|
| 1-3 | **Avvio** | Rilevazione delle sedi; misura della situazione iniziale; test dei messaggi con 10-15 persone dei gruppi prioritari; formazione degli operatori |
| 4-6 | **In ombra** | Gli agenti propongono, l'operatore conferma ogni passaggio |
| 7-11 | **Attivo** | Gli agenti propongono e prenotano dopo il sì del cittadino; l'operatore interviene sulle eccezioni; revisione settimanale degli indicatori per gruppo |
| 12-13 | **Valutazione** | Confronto con la situazione iniziale, interviste, decisione pubblica: continuare, correggere o fermare |

**Cosa è già pronto oggi:** il coordinamento tra medico, CUP, strutture e altre ASST, con consenso e registro. Lo abbiamo fatto funzionare in gara e documentato con test.

**Cosa resta da costruire:** l'Agente Percorsi, l'interfaccia con le agende reali e la rilevazione delle sedi.

---

## 5. TRASPARENZA — il cittadino capisce? Le decisioni importanti restano a una persona?

### 5.1 Cosa vede il cittadino, sempre

1. **Chi gli scrive**: «sono l'assistente automatico del centro prenotazioni».
2. **Come avere una persona**: scrivere «operatore» o «aiuto», oppure chiamare.
3. **Perché gli propone qualcosa**: «l'ascensore dove cambia linea è guasto».
4. **Da dove viene ogni dato e di quando è**: «dato ATM delle 17:45».
5. **Cosa è verificato e cosa no**, in tre stati:

| Stato | Significato | Esempio |
|---|---|---|
| **Verificato** | Una fonte e un'ora | «Fermata accessibile, dato ATM delle 17:45» |
| **Probabile** | Fonte vecchia o indiretta | «La struttura dichiara l'ingresso senza scale, verifica di marzo» |
| **Non verificabile** | Nessun dato | «Il marciapiede: a Milano non esiste un elenco aggiornato» |

6. **Che niente cambia senza il suo sì**: la visita originale resta valida finché non sceglie un'alternativa, e una nuova visita è comunicata solo dopo la conferma del registro, come facciamo già in gara [KIT, TEAM].

### 5.2 Chi decide cosa

| Decisione | Chi decide | L'agente |
|---|---|---|
| Priorità clinica e ricetta | **Il medico** | Applica il protocollo; non lo cambia mai |
| Emergenza (red flag) | **Il servizio di emergenza** | Segnala subito e si ferma |
| Quale appuntamento scegliere | **Il cittadino** | Propone e spiega |
| Spostare una visita | **Il cittadino** | Propone, non sposta da solo |
| Taxi attrezzato, trasporto sociale | **L'operatore** | Segnala il bisogno |
| Casi senza alternative entro la priorità | **L'operatore** con il cittadino | Non supera mai la priorità in silenzio |
| Una barriera segnalata è reale? | **Il Comune** (verifica) | Prepara la segnalazione; segna la sede «ostacolo segnalato», mai «inaccessibile» |
| Fermare il pilota | **Il comitato Comune-ASST**, sulla base degli indicatori per gruppo | Fornisce i dati |

### 5.3 Dati e regole

- **Esigenza, non diagnosi.** «Serve un accesso senza scale?», mai «che disabilità ha?». Per il GDPR i dati sanitari sono una categoria particolare.
- **Separazione.** I dati sanitari restano all'ASST. All'Agente Percorsi arrivano solo quartiere, sede, orario ed esigenza funzionale. Non sa per quale visita.
- **Nessun consiglio clinico.** «È prevista un'allerta caldo: vuole spostare la visita al mattino?», mai «con il caldo lei è a rischio».
- **Nessun quartiere etichettato come «pericoloso».** La sera è solo un vincolo scelto dalla persona.
- **Registro delle decisioni** per ogni percorso: cosa è stato proposto, perché, con quali dati. Il cittadino può chiederlo.
- **Indicatori pubblici.** Ogni mese il Comune pubblica gli indicatori del pilota, divisi per gruppo, sul Portale del Dato.
- **AI Act.** Un sistema per l'accesso a servizi pubblici essenziali potrebbe essere classificato ad alto rischio. Gli obblighi relativi partono a dicembre 2027: il pilota nasce già con supervisione umana, documentazione e registro. **Da verificare con un legale.**

---

## 6. Cosa possiamo dimostrare oggi

| Oggi, nella sandbox della gara | Nel pilota 2027 |
|---|---|
| Cinque agenti coordinati: ricetta, prenotazione, check-in, referto, anche tra ASST e con il consenso [KIT, TEAM] | Collegati alle agende vere |
| Sedi con indirizzi reali di Milano dal dataset del Comune [KIT] | Agente Percorsi su GTFS DS929 e dati ATM |
| Vincoli di orario, giorni e carrozzina nelle ricerche tra ASST [TEAM, in parte: l'ospedale fallisce ancora 8 controlli] | Controllo del giorno prima |
| Offerte ancora valide quando il cittadino decide: 2 ricevute su 61 conferme prima della correzione, 19 su 21 percorsi prenotati in simulazione dopo [TEAM] | Segnalazioni delle barriere al Comune |
| Nessuna prenotazione comunicata senza la conferma del registro; 25 emergenze su 25 riconosciute nel primo campione [TEAM] | Visite avvenute, gruppo per gruppo |

**Prototipo facoltativo per la finale** (solo se gli sviluppatori hanno 2-3 ore): un Agente Percorsi simulato in `tools/`, con i dati GTFS DS929 e le coordinate delle sedi del kit. Risponde a tre casi preparati: uno verificato, uno con un ascensore guasto (stato **simulato** e dichiarato), uno non verificabile. Se non c'è tempo, la demo è la conversazione della sezione 2.3.

---

## 7. Scaletta: 6 slide, 9 minuti

| # | Titolo | Messaggio | Prova | Criterio | Tempo |
|---|---|---|---|---|---|
| 1 | **Le stazioni sono accessibili. I viaggi non sempre.** | Milano ha infrastrutture e dati, ma frammentati. Chi va a una visita paga la catena rotta. | Metro tutta accessibile, ma 65 taxi attrezzati su 5.243; caldo +22% di emergenze cardiovascolari; 66 giorni di PM10; Quarto Oggiaro. Una frase vera dalle interviste | Pertinenza | 1:15 |
| 2 | **Un navigatore cambia strada. Noi cambiamo l'appuntamento.** | Due agenti, due titolari; la regola in 4 livelli; le cinque promesse. | Schema 2.1 | Fattibilità, Trasparenza | 1:30 |
| 3 | **Lucia, Quarto Oggiaro** | Come funziona per una persona. | Demo 2.3, **dichiarata come simulazione** | Impatto, Trasparenza | 2:00 |
| 4 | **Chi ha più ostacoli guadagna di più** | Cosa cambia per ogni gruppo; indicatori per gruppo; regola di arresto. | Tabelle 3.1 e 3.2 | Impatto | 1:15 |
| 5 | **Il Comune può partire nel 2027** | Dati che esistono, cosa manca, piano B senza l'interfaccia ATM, persone, 90 giorni. | Tabella 4.2 e fasi 4.5; cosa abbiamo già costruito in gara (sezione 6) | Fattibilità | 1:30 |
| 6 | **Decide sempre una persona** | Cosa vede il cittadino; chi decide cosa; dati separati; indicatori pubblici. | Tabelle 5.1 e 5.2 | Trasparenza | 1:00 |
| | | | | **Totale** | **8:30** + 30 s di margine |

**Apertura (30 secondi):**

> «Nel 2025 Milano ha reso accessibili tutte le sue stazioni della metro. Eppure domani Lucia, in carrozzina, da Quarto Oggiaro, rischia di non arrivare alla sua visita: l'ascensore dove cambia linea è guasto, nel pomeriggio ci saranno 34 gradi, e in tutta Milano ci sono 65 taxi attrezzati. Un navigatore le cambierebbe strada. Noi pensiamo che il servizio pubblico debba fare di più: cambiare l'appuntamento.»

**Chiusura (20 secondi):**

> «Cinque promesse, ognuna con un indicatore. Un Municipio, novanta giorni. E una regola: se chi ha più ostacoli sta peggio, ci fermiamo. Questa è Cura Raggiungibile.»

### Domande difficili

1. **«Perché non un semplice navigatore accessibile?»** Perché per una visita la soluzione migliore spesso è cambiare orario o sede, e lo può fare solo chi gestisce l'agenda. Il navigatore esiste già, l'app ATM, e noi la usiamo.
2. **«Il Comune non gestisce le prenotazioni sanitarie.»** Infatti mette in servizio ciò che è suo: l'Agente Percorsi, riusabile per altri uffici. In cambio riceve le segnalazioni delle barriere vicino ai luoghi di cura, il dato che oggi gli manca.
3. **«E se ATM non vi dà l'accesso ai dati degli ascensori?»** Il pilota parte lo stesso: un operatore controlla l'app la sera prima per chi lo ha chiesto, 1-3 ore al giorno secondo le nostre ipotesi. Intanto si negozia l'accesso.
4. **«Se dite "verificato" e c'è una buca?»** Per questo esistono tre stati, e il marciapiede oggi è sempre «non verificabile». I falsi «verificato» sono il primo indicatore: obiettivo zero, e il pilota si ferma se uno mette a rischio una persona.
5. **«Spostare una visita per il caldo non è un consiglio clinico?»** No. Informiamo dell'allerta e proponiamo una scelta; la priorità non cambia e decide la persona.

---

## 8. Prima della finale

1. **Interviste rapide a 5-10 persone** (mobilità ridotta, anziani, caregiver): *«Negli ultimi dodici mesi, quale ostacolo ti ha fatto arrivare tardi, rinunciare o rimandare una visita medica?»* Due frasi vere sulla slide 1.
2. **Aprire le fonti** della tabella qui sotto da un computer normale: da questo ambiente i siti istituzionali non si aprono.
3. **Chiedere agli sviluppatori:**
   - un percorso vero con check-in per la slide 5;
   - se il prototipo della sezione 6 è fattibile in 2-3 ore;
   - se l'ospedale gestisce i vincoli di orario e carrozzina.

### Fonti e stato

| Dato | Fonte | Stato |
|---|---|---|
| Metro tutta accessibile nel 2025; 43 ascensori e 28 montascale a febbraio 2026 | [Comune, Report Mobilità 2025](https://www.comune.milano.it/w/mobilit%C3%A0.-milano-cambia-il-modo-di-muoversi-presentato-il-report-della-mobilit%C3%A0-2025); [ATM](https://www.atm.it/it/AtmNews/AtmInforma/Pagine/Accessibilitaintemporeale.aspx) | [REPORT], coerente con la nostra ricerca |
| 65 taxi attrezzati su 5.243 licenze | Comune, 2025 | [REPORT]; un'altra fonte parla di 13 nuovi veicoli: **scegliere un solo numero** |
| Caldo: 18 distretti, 23% della popolazione, +22% | [Politecnico DEIB – AREU](https://www.deib.polimi.it/ita/notizie/dettagli/1362) | [REPORT] |
| 66 giorni oltre il limite di PM10, viale Marche | [Legambiente, Mal'Aria 2026](https://www.legambiente.it/wp-content/uploads/2026/02/MalAria-report-2026.pdf) | [VERIFICATO] |
| Transport poverty, Quarto Oggiaro e altre zone | [Transform Transport](https://transformtransport.org/research/inclusive-mobility/transport-poverty-accessibility-to-public-transport-and-social-vulnerability-in-milan/) | [REPORT] |
| Tram −19%, filobus −17%, bus −15% | [TRASPOL 2024](https://www.traspol.polimi.it/wp-content/uploads/2024/12/TRASPOL-2024_1-Rapporto-TP-Milano-Superficie-2016-2024.pdf) | [REPORT] |
| 57% delle donne con paura di notte | Comune, percorso partecipativo 2024 | [REPORT] |
| 116 Spazi Freschi | [Comune](https://www.comune.milano.it/w/ambiente.-la-mappa-degli-spazi-freschi-in-citt%C3%A0.-116-luoghi-tra-aree-verdi-case-di-quartiete-e-biblioteche) | [VERIFICATO] |
| GTFS DS929; API del Portale del Dato | [DS929](https://dati.comune.milano.it/dataset/ds929-orari-del-trasporto-pubblico-locale-nel-comune-di-milano-in-formato-gtfs); [API](https://dati.comune.milano.it/web/portale-del-dato/governo-dei-dati/cdm-api) | [REPORT] |
| Interfaccia ATM per lo stato degli impianti | — | **Non documentata** |
| Piano liste d'attesa 2026-2028: agende nel CUP, disdetta obbligatoria | [Quotidiano Sanità](https://www.quotidianosanita.it/governo-e-parlamento/liste-d-attesa-il-nuovo-piano-nazionale-2026-2028-all-ultimo-miglio-tutte-le-agende-nel-cup-disdetta-obbligatoria-e-percorsi-di-tutela-per-i-pazienti/) | Ricerca, pagina da riaprire |
| Dati della gara (2/61, 19/21, 25/25) | `team/PROBLEMS.md`, `team/REVISIONE.md` | Documentati nella repo; sono **risultati in simulazione** |

---

## Appendice: cosa abbiamo imparato in gara

| Cosa abbiamo visto in console | Numero | Regola che ne abbiamo tratto |
|---|---|---|
| Il registro rispondeva in 7-9 minuti | ogni passaggio costava 6-9 ore di priorità | Meno passaggi: il medico prescrive al primo turno |
| Lo slot era già passato quando il cittadino decideva | 2 ricevute su 61 conferme | Offrire solo ciò che sarà ancora valido: da 14 a 19 percorsi prenotati su 21 rigiocati |
| Il CUP chiedeva a 25 strutture partner | 550 ricerche, 1 offerta arrivata a un cittadino | Al massimo 6 partner, verificati |
| Testo libero non capito | 11 percorsi su 12 fermi | Capire le persone come parlano |
| Preferenze di giorno e genere dette a parole | 14 e 13 rifiuti nei 39 percorsi falliti esportati | Ascoltare anche ciò che non è un campo |
| Dolore al petto nel primo messaggio | 25 emergenze su 25, una sola escalation ciascuna | Sulla red flag decide una persona |
