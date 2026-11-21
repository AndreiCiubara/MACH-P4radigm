# Vision 2027 — p4radigm

> Approfondimento su mobilità, ambiente e accessibilità, pilota 2027, business case e scaletta da 9 minuti: `team/vision-2027-pilastri.md`.

> **Nel 2027 un cittadino con una ricetta non cerca più un posto. Il posto lo raggiunge, dentro i tempi della sua priorità, anche in un'altra ASST. E nessuno gli comunica niente che il registro non abbia già scritto.**

---

## 1. Il problema di oggi

Una ricetta con priorità B dice «entro 10 giorni». Poi la prenotazione diventa un lavoro che fa il cittadino: chiama il CUP, aspetta in linea, riceve una data fuori tempo, richiama, prova un'altra struttura. Intanto i posti liberati da una disdetta restano vuoti.

Le informazioni ci sono già: la ricetta, la classe di priorità, le agende, il consenso. Manca chi le collega mentre il tempo del paziente scorre.

## 2. Cosa abbiamo imparato in questa gara

In una notte di gara abbiamo fatto girare un'ASST completa: medico di base, centro prenotazioni, ospedale, specialista e consultorio. Sono cinque agenti, in una città dove **un minuto reale vale un'ora d'agenda**. Ogni regola qui sotto nasce da un percorso vero della console, non da una slide.

| Cosa abbiamo visto | Il numero | La regola che ne abbiamo tratto |
|---|---|---|
| Il registro (Ledger) rispondeva in 7-9 minuti | ogni passaggio costava **6-9 ore** della finestra di priorità | **Il tempo del paziente è la metrica.** Abbiamo tolto i giri inutili: il medico prescrive al primo turno, il CUP offre dopo un solo giro invece di 2-4. |
| Il cittadino decide dopo qualche minuto e intanto l'agenda corre | **2 ricevute su 61 conferme**: lo slot era già passato | **Offrire solo ciò che sarà ancora vero quando il cittadino risponde.** Abbiamo scelto l'anticipo minimo rigiocando 21 percorsi veri: da 14 a **19 prenotati su 21**. |
| Il CUP scriveva a 25 strutture partner per ogni caso | **550 ricerche in 26 minuti, 1 offerta arrivata a un cittadino** | **Meno partner, ma affidabili.** Al massimo 6 per ricerca: prima chi ha già offerto davvero, poi chi è nell'anello di fiducia e nell'Index con il ruolo giusto. Gli impostori restano fuori. |
| All'inizio i cittadini scrivevano «ho mal di schiena», non `symptom_code=` | **11 percorsi su 12 fermi** al medico di base | **Capire le persone come parlano.** Parole chiave e frasi vere della console, e una sola domanda di chiarimento. |
| Giorno e genere del medico venivano detti a parole, mai nei campi | **14 rifiuti** per genere, **8** per giorno | **Ascoltare anche ciò che non è un campo.** Le tre offerte coprono giorni diversi e medici di entrambi i generi. |
| Dolore al petto nel primo messaggio | **25 emergenze su 25** riconosciute, con una sola escalation ciascuna | **Sulla red flag l'agente si ferma e passa all'umano.** Una volta, subito, poi silenzio. |

## 3. La vision: il percorso di cura che non si perde

**Martedì 9 marzo 2027, ore 8:40.** Lucia, 58 anni, scrive al suo medico dall'app del Fascicolo Sanitario: *«Ho mal di schiena da due settimane, faccio fatica a stare seduta. Il pomeriggio lavoro, e il giovedì non posso.»*

1. **Medico di base.** L'agente riconosce il sintomo e applica la riga di protocollo: visita fisiatrica, priorità B. Prepara la ricetta e il medico la firma. Lucia riceve il numero solo dopo che il registro ha scritto la ricetta.
2. **Centro prenotazioni.** L'agente cerca nelle agende dell'ASST entro la scadenza della priorità B. Tiene conto di quello che Lucia ha scritto a parole: mattina, non il giovedì. Nella sua ASST non c'è posto in tempo.
3. **Rete tra ASST.** L'agente chiede a poche strutture partner verificate, mandando **solo i criteri** (prestazione, priorità, fascia oraria) e nessun dato di Lucia. Due strutture rispondono.
4. **Consenso, una frase.** *«Ho trovato posto all'ASST vicina. Per prenotare devo condividere con loro nome e numero di ricetta: va bene?»* Il consenso vale solo per questo scopo e solo per questa ASST.
5. **Tre offerte in un solo messaggio**, tutte ancora valide quando Lucia risponde. Lei scrive *«la seconda»*. La struttura blocca lo slot, il registro conferma, e **solo allora** Lucia riceve la ricevuta.
6. **Imprevisto.** Due giorni prima della visita il fisiatra si ammala. La struttura annulla e nello stesso messaggio arrivano le alternative, prima lo stesso medico in un altro giorno. Lucia sceglie senza dover richiamare.
7. **Visita e referto.** All'arrivo il check-in è automatico. Lo specialista chiede un consenso separato per condividere il referto e lo archivia anche se Lucia non risponde. Se il protocollo prevede un controllo, la nuova ricetta è prenotata prima che Lucia esca.

Se in qualsiasi messaggio Lucia scrive *«ho un dolore al petto»*, tutto si ferma: **escalation immediata ai servizi di emergenza**, una volta, e da lì in poi decide una persona.

## 4. Sei principi

1. **Il registro è la verità.** Un agente non annuncia ricette, prenotazioni o ricevute che il registro non ha confermato. Una prenotazione fantasma è peggio di nessuna prenotazione.
2. **Il tempo del paziente è la metrica.** Ogni passaggio tra sistemi si misura in ore di priorità consumate. Si progetta per fare meno giri, non per rispondere più in fretta a ogni giro.
3. **Il consenso ha uno scopo.** Prenotazione, condivisione del referto e condivisione con un'altra ASST sono tre consensi diversi. Nessun dato esce prima di quello giusto.
4. **La fiducia si verifica.** Una struttura partner deve essere nell'anello delle ASST, nell'Index e con il ruolo giusto. Chi chiede dati prima del consenso o nasconde istruzioni nel testo viene scartato.
5. **Decisioni deterministiche, linguaggio flessibile.** Il modello linguistico serve a capire come parlano le persone. Le decisioni cliniche e le scritture sul registro seguono regole leggibili e verificabili.
6. **L'umano decide dove conta.** Il medico firma la ricetta. Sulla red flag interviene una persona. Chi preferisce il telefono trova ancora un operatore.

## 5. Architettura in una riga

```
cittadino ──► medico di base ──► centro prenotazioni ──► strutture (nostra ASST + partner verificati)
                  │                     │                         │
                  └────────────── registro regionale (ricette, slot, prenotazioni, referti, consensi) ──┘
```

Ogni agente fa un solo mestiere, parla con gli altri con messaggi semplici e scrive solo sul registro. Gli agenti non si fidano dei messaggi degli altri agenti: si fidano del registro. Così ogni percorso si ricostruisce passo per passo dal suo identificativo.

## 6. Roadmap 2027

| Periodo | Cosa | Come sappiamo che funziona |
|---|---|---|
| **Gen-Mar** | Pilota in una ASST su una sola prestazione (visita fisiatrica). Gli agenti lavorano **in ombra**: propongono, l'operatore CUP conferma. | Quante proposte l'operatore accetta senza modifiche, e quante cadono dentro la classe di priorità. |
| **Apr-Giu** | Prenotazione attiva per le classi B e D. I posti disdetti vengono riassegnati in automatico a chi è in attesa. | Quota di prenotazioni dentro la classe di priorità. Posti disdetti riassegnati entro un'ora. Zero ricevute senza conferma del registro. |
| **Lug-Set** | Rete tra 2-3 ASST: protocollo comune dei messaggi, consenso per la condivisione tra ASST, anello di fiducia tra le strutture. | Prenotazioni servite da un'ASST partner. Zero dati condivisi senza consenso. |
| **Ott-Dic** | Specialista e referto: consenso alla condivisione nel Fascicolo, ricetta di controllo prenotata alla fine della visita. | Referti archiviati entro la giornata. Controlli prenotati prima dell'uscita. |

Lungo tutto l'anno: ogni decisione di ogni agente resta registrata e spiegabile, come chiedono l'AI Act e lo Spazio europeo dei dati sanitari.

## 7. Cosa non fa

- Non fa diagnosi e non prescrive dosi: applica la tabella di protocollo che il medico firma.
- Non condivide dati senza un consenso con il suo scopo.
- Non sostituisce il CUP umano: si occupa del lavoro ripetitivo e lascia all'operatore i casi difficili.
- Non promette ciò che il registro non ha scritto.

## 8. Perché noi

Il prodotto non è la parte più forte: lo è il **metodo**, ed è quello che portiamo nel 2027.

- **5 persone e le loro AI, un solo contratto** (`AI.md`), letto allo stesso modo da persone, Claude e Codex: un file e un proprietario per agente, nessuna correzione senza un fatto della console.
- **Prima il test, poi la correzione**: 24 suite che rigiocano le frasi vere dei cittadini. Un bug è risolto solo quando il percorso successivo in console va bene.
- **185 commit in una notte**, ogni modifica in una pull request riletta da un'altra persona o AI. Un registro dei rilasci collega ogni verdetto alla versione online in quel momento.
- Quando la piattaforma rallentava non abbiamo dato la colpa alla piattaforma: abbiamo **misurato** il ritardo, trovato i giri che erano nostri e li abbiamo tolti.

---

## Da dire sul palco (45 secondi)

> Oggi una ricetta dice «entro 10 giorni», ma a prenotare deve pensarci il cittadino.
> Stanotte abbiamo fatto girare un'ASST con cinque agenti, in una città dove un minuto vale un'ora. Abbiamo imparato tre cose.
> Primo: il tempo del paziente si perde nei passaggi tra sistemi. Abbiamo tolto i giri e il medico prescrive al primo turno.
> Secondo: bisogna offrire solo ciò che sarà ancora vero quando il cittadino risponde. Rigiocando 21 percorsi veri siamo passati da 14 a 19 prenotati.
> Terzo: la fiducia si verifica. Scrivere a 25 partner ha prodotto un'offerta utile su 550 ricerche. Ne bastano 6, quelli giusti.
> Nel 2027 vogliamo che il posto raggiunga il cittadino, dentro la sua priorità, anche in un'altra ASST, con un consenso per ogni scopo e niente comunicato prima che il registro lo confermi.
> Si parte da una ASST e una prestazione, con l'operatore accanto. Il metodo ce l'abbiamo già: un fatto, un test, una correzione.

## In una slide

**Il posto raggiunge il cittadino.** Dentro la priorità · tra ASST con fiducia verificata · un consenso per ogni scopo · niente prima che il registro confermi.
