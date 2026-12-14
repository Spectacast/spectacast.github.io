# Informativa privacy

Ultimo aggiornamento {{date}}

Questa informativa spiega quali dati personali tratta Spectacast, perché, e quali sono i tuoi diritti. Riguarda il sito spectacast.com, l'account cliente Spectacast, Spectacast Pass, Spectacast Translator e la verifica della licenza in Spectacast Director, Meet e Mic. Cosa fa l'app per telefono Spectacast Mic con la tua voce è nella sezione 11.

## Chi siamo

**Spectacast** è titolare del trattamento dei dati descritti qui, salvo dove una sezione dice diversamente. Contatto privacy: {{PRIVACY_EMAIL}}.

## In breve

- Gran parte di Spectacast funziona sui computer dei nostri clienti. Il video, l'audio e le riunioni di un evento restano lì e noi non li riceviamo.
- Tre parti inviano dati in internet: **Spectacast Pass**, che ospitiamo noi, **Spectacast Translator**, che invia il parlato a un motore di intelligenza artificiale esterno, e **Spectacast Meet**, che accede al tuo account Zoom attraverso il nostro server.
- Per i dati delle persone presenti a un evento (partecipanti, relatori) **il titolare è l'organizzatore dell'evento e noi agiamo come suo responsabile del trattamento** (art. 28 GDPR).
- Non vendiamo dati personali, non mostriamo pubblicità e non usiamo cookie di tracciamento.

## 1. I nostri clienti: account, fatturazione e assistenza

| Dati | Perché | Base giuridica | Conservati per |
|---|---|---|---|
| Nome, email, organizzazione (se presente), paese, piano attivo | Gestire account e licenza | Contratto (art. 6.1.b) | Finché sei cliente, poi 12 mesi |
| Ordini e pagamenti | Contabilità e fisco | Obbligo di legge (art. 6.1.c) | 10 anni (codice commerciale e codice tributario tedeschi) |
| Email e richieste di assistenza | Risponderti | Contratto, legittimo interesse (art. 6.1.f) | 24 mesi dall'ultimo messaggio |

**Paddle.com** vende Spectacast come nostro rivenditore e Merchant of Record. Paddle raccoglie direttamente i dati di pagamento, l'indirizzo di fatturazione e il numero fiscale ed è titolare di questi dati secondo la propria [informativa](https://www.paddle.com/legal/privacy). Da Paddle riceviamo nome, email, paese, cosa hai acquistato e lo stato del pagamento, mai il numero della carta.

## 2. La verifica della licenza (Director, Meet, ricevitore Mic, Translator)

I programmi installati contattano il nostro server licenze all'avvio e periodicamente. Inviano la chiave del computer, l'identificativo che Windows o macOS assegna al computer (ne conserviamo solo l'hash), il nome del computer e la versione del programma. Il server vede l'indirizzo IP del computer. Usiamo questi dati per verificare che il piano sia attivo e quante sale sono in uso (contratto, art. 6.1.b) e conserviamo il registro per 12 mesi. Una volta al giorno inviano anche i totali d'uso, senza alcun contenuto dell'evento: minuti in onda, minuti di Translator per lingua e badge letti. Quando viene aperta una richiesta di rimborso o una contestazione di pagamento sul tuo ordine, possiamo fornire a Paddle un riepilogo di questo registro, ad esempio i computer attivati e le ore di utilizzo, per mostrare se il piano è stato usato (legittimo interesse, art. 6.1.f).

Quando accedi a Zoom da Spectacast Meet, l'accesso passa dal nostro server. Il server conserva il tuo nome e la tua email di Zoom, i tuoi numeri di utente e di account Zoom e l'autorizzazione che Zoom dà a Meet per ospitare le tue riunioni, in modo che il computer di sala possa ospitare la riunione sul tuo account (contratto, art. 6.1.b). Li cancelliamo quando scolleghi Meet da Zoom.

## 3. Spectacast Pass: dati dei partecipanti

Pass è ospitato da noi per l'organizzatore dell'evento. **L'organizzatore è titolare** dei dati dei partecipanti e decide cosa raccogliere e perché; **noi li trattiamo per suo conto**, solo secondo le sue istruzioni, con un accordo sul trattamento dei dati, che inviamo su richiesta ({{PRIVACY_EMAIL}}).

Dati che un organizzatore tiene di solito in Pass:

- nome, email, organizzazione, categoria (per esempio faculty, iscritto, staff) e codice badge del partecipante;
- gli orari di ogni lettura del badge a ogni ingresso, e le sessioni e il tempo passato in ogni sala calcolati da questi;
- gli attestati di presenza ricavati da questi dati;
- i nomi del personale dell'organizzatore che usa le pagine di amministrazione e i lettori agli ingressi.

Dove sono conservati: su server di **Hetzner Online GmbH** nell'Unione Europea. I telefoni agli ingressi tengono le letture offline finché possono inviarle, poi conservano solo quanto serve allo schermo del lettore.

Per quanto tempo: lo decide l'organizzatore. Di norma i dati di un evento sono conservati 24 mesi dopo l'evento, il che copre la rendicontazione ECM, e sono cancellati quando l'organizzatore cancella l'evento o 30 giorni dopo la fine del suo piano.

I partecipanti che vogliono vedere, correggere o cancellare i propri dati devono rivolgersi all'organizzatore dell'evento. Se scrivono a noi, inoltriamo la richiesta all'organizzatore.

## 4. Spectacast Translator: parlato inviato a motori di intelligenza artificiale

Translator ascolta un microfono, un flusso di sala o una riunione e restituisce una traduzione simultanea. Per farlo **il parlato è inviato in diretta, su connessione cifrata, al motore di intelligenza artificiale scelto per quella lingua**:

- **Google** (Gemini API), Google Ireland Limited / Google LLC, oppure
- **OpenAI** (Realtime API), OpenAI Ireland Ltd / OpenAI, L.L.C.

Il motore restituisce l'audio tradotto e una trascrizione scritta. Translator mostra la trascrizione sullo schermo dell'operatore e la tiene nel log del programma sul computer di sala; non invia a noi né l'audio né le trascrizioni.

Finché il controllo del senso capovolto è attivo, Translator invia anche la trascrizione scritta dell'ultimo minuto a un modello di testo, che segnala i punti in cui la traduzione dice altro rispetto al relatore: un modello di Google oppure, se il cliente ha impostato una chiave Anthropic sul computer, di Anthropic (Anthropic, PBC). Il controllo si può disattivare per ogni corsia.

Quando usi i nostri minuti di traduzione, il programma usa il **nostro** account del motore: il motore tratta il parlato come nostro sub-responsabile e **noi agiamo come responsabile per l'organizzatore dell'evento**, titolare della voce dei relatori. Quando il cliente usa **le proprie** chiavi del motore, il cliente ha un contratto diretto con il motore e noi non riceviamo nulla.

Cosa fanno i motori con questi dati: secondo i termini delle loro API pubblicati al 17 novembre 2026, né Google né OpenAI usano questi dati per addestrare i propri modelli generali. Entrambi li conservano per un periodo limitato per individuare abusi, poi li cancellano: OpenAI fino a 30 giorni, Google fino a 55 giorni. Teniamo disattivata la registrazione facoltativa delle richieste nel nostro progetto Google. I loro server possono trovarsi fuori dall'UE (anche negli Stati Uniti); i trasferimenti si basano sull'EU-US Data Privacy Framework e sulle Clausole Contrattuali Standard della Commissione Europea.

Il parlato può contenere dati personali, anche dati sanitari nelle relazioni mediche (art. 9 GDPR). L'organizzatore deve informare i relatori che il loro parlato è tradotto da un motore di intelligenza artificiale esterno e non deve tradurre parlato che non ha il diritto di trattare. L'organizzatore può spegnere Translator per qualsiasi relatore.

## 5. Il sito spectacast.com

Il nostro server registra per ogni visita l'indirizzo IP, la pagina, la data e il browser nel proprio log di accesso, per mantenere il sito sicuro e funzionante (legittimo interesse, art. 6.1.f), e cancella il log dopo 14 giorni. Il sito non imposta cookie e non usa strumenti di analisi o pubblicità. Il tuo account e le pagine di amministrazione di Pass salvano nel browser un cookie di accesso, necessario al loro funzionamento.

## 6. Chi altro riceve i dati

- **Paddle.com** (Merchant of Record): ordini, pagamenti, fatture, imposte.
- **Hetzner Online GmbH**, Germania: hosting di Pass, del server licenze e di questo sito.
- **Google** e **OpenAI**: il parlato da tradurre, come descritto sopra.
- **Brevo** (Sendinblue SAS), Francia: invia le email del tuo account e i badge che Pass invia per email ai partecipanti.
- **Porkbun, LLC**, Stati Uniti: inoltra le email inviate ai nostri indirizzi spectacast.com alla nostra casella di posta.
- Il nostro commercialista e i nostri legali, e le autorità pubbliche quando la legge lo richiede.

Ogni fornitore opera con un contratto che protegge i dati. L'elenco aggiornato dei sub-responsabili è disponibile su richiesta.

## 7. Sicurezza

I dati viaggiano cifrati (HTTPS). I dati di Pass sono su server nell'UE con accesso limitato alle persone che gestiscono il servizio, protetto da chiavi, e con copia di sicurezza ogni notte. I microfoni su telefono sono abbinati e cifrati da un capo all'altro con il computer con cui parlano.

## 8. I tuoi diritti

Secondo il GDPR puoi chiederci di accedere ai tuoi dati, correggerli o cancellarli, limitarne o opporti al loro uso, e riceverli in un formato portabile. Dove ci basiamo sul consenso puoi revocarlo in qualsiasi momento. Scrivi a {{PRIVACY_EMAIL}}: rispondiamo entro un mese. Puoi anche presentare reclamo a un'autorità di controllo per la protezione dei dati, in particolare quella del luogo in cui vivi o lavori.

Per i dati in Pass o in una sessione tradotta il titolare è l'organizzatore dell'evento: scrivi prima a lui.

## 9. Minori

Spectacast è uno strumento per organizzare eventi. Non si rivolge ai minori, e solo un maggiorenne può acquistare un piano.

## 10. Modifiche

Se questa informativa cambia pubblichiamo la nuova versione qui con una nuova data e, quando la modifica è rilevante, avvisiamo i clienti via email.

## 11. L'app per telefono Spectacast Mic

Spectacast Mic trasforma un telefono in un microfono per un computer su cui gira Spectacast Mic, nella stessa rete.

**In breve: la tua voce va direttamente dal telefono al computer che scegli, attraverso la rete locale, e a nessun server.** Nessun account, nessuna pubblicità, nessun tracciamento. Non riceviamo mai la tua voce né alcun dato su di te.

### Cosa l'app invia al computer

Solo mentre sei su un canale, e solo al computer di quel canale:

- **La tua voce**, in diretta, mentre il microfono è attivo. L'app non la registra. Il computer la riproduce su un microfono che i suoi programmi (Zoom, Teams, OBS e altri) possono usare; cosa ne fanno dipende dalle loro condizioni e da chi gestisce il computer.
- **Il nome che scegli** nelle impostazioni (finché non ne scegli uno, il modello del telefono). Il computer lo mostra a chi lo gestisce e agli altri telefoni sul canale.
- **Un numero casuale** creato all'installazione, con cui il computer riconosce il telefono dopo l'abbinamento.
- **Lo stato della connessione**, perché chi gestisce il computer veda perché una voce si interrompe: intensità, banda, canale e velocità del Wi-Fi, quante volte il telefono passa a un altro access point, pacchetti persi e ritardo, e se lo schermo è spento o il risparmio energetico è attivo.

Il computer vede anche l'indirizzo del telefono nella rete, come ogni dispositivo a cui ti colleghi.

### Cosa l'app non raccoglie

La tua posizione, i contatti, i file, le foto, il nome della rete Wi-Fi, o come usi l'app. L'app non contiene codice di statistiche, segnalazione di arresti anomali o pubblicità.

### Cifratura

La prima volta che entri su un computer, abbini il telefono con un codice che il computer mostra. Da allora tutto ciò che passa tra il telefono e quel computer è cifrato (scambio di chiavi X25519, XChaCha20-Poly1305), con chiavi che hanno solo il telefono e il computer. Chi gestisce un computer può disattivare l'abbinamento per un canale; la voce verso quel computer viaggia allora non cifrata nella rete locale.

### La scansione del codice di abbinamento

Su iPhone e iPad l'app legge il codice QR con la fotocamera stessa, dopo avertelo chiesto, e l'immagine non lascia mai il telefono.

Su Android, se inquadri il codice QR invece di digitare il codice, la scansione la fanno i servizi Google Play, senza che l'app abbia accesso alla fotocamera. Google può raccogliere dati diagnostici sulla scansione, come descritto nell'[informativa sui dati di ML Kit](https://developers.google.com/ml-kit/android-data-disclosure) e nelle [norme sulla privacy](https://policies.google.com/privacy?hl=it) di Google. Digitando il codice lo eviti.

### Cosa resta sul telefono

Le impostazioni, il tuo nome, l'ultimo indirizzo digitato e le chiavi di abbinamento.

Su Android sono protette con una chiave nell'archivio sicuro di Android e non vengono salvate nel cloud. Disinstallare l'app le cancella.

Su iPhone e iPad le chiavi di abbinamento sono nel portachiavi solo di questo dispositivo: non finiscono in nessun backup né su altri dispositivi. Le impostazioni, il nome e l'indirizzo fanno parte del backup del telefono, come le impostazioni di ogni app. Eliminare l'app cancella le impostazioni; iOS può conservare le chiavi, inutili senza il computer che ne ha l'altra metà.

### Sul computer

Il computer è gestito da chi ha creato il canale, per esempio la tua organizzazione o l'evento, non da noi. Conserva il nome del telefono, il suo numero e la chiave di abbinamento, così non devi abbinarlo di nuovo, e un registro della qualità della connessione che riparte a ogni avvio di Spectacast Mic. Non salva la tua voce. Chi gestisce il computer può togliere il telefono da quelli abbinati.

### I tuoi diritti

Poiché non abbiamo dati su di te provenienti dall'app, non c'è nulla da consegnarti o cancellare; i tuoi dati su un computer sono presso chi lo gestisce. Per domande scrivi a {{PRIVACY_EMAIL}}.
