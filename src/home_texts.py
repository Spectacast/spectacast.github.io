"""Texts of the home page of spectacast.com in the other languages.

English is the source and lives in src/home.html. Each entry here is
the English text exactly as on the page (whitespace does not matter), with its translations.
build.py stops when the page holds a text that is neither here nor in KEEP, so a change to the
English page cannot be published without its translations.
"""

# Text that is the same in every language: names, numbers, punctuation.
KEEP = {
    'spectacast', 'Spectacast', 'Director', 'Meet', 'Mic', 'Translator', 'Pass',
    'Multiview', 'Windows · macOS', 'Android', 'iOS', 'Offline',
    'OBS Studio', 'NDI', 'Spectacast Meet', 'Spectacast Mic', 'Spectacast Translator',
    'Sennheiser EW-DX', 'Dante', 'MIDI', '18', '7', '1', '·', 'Zoom',
    'Spectacast Director', 'Spectacast Pass', '01', '02', '03', '04', '05',
    'EN · DE · ES · IT', '© 2026 Spectacast · spectacast.com', '{{cta}}',
    'Buongiorno a tutti e grazie per essere qui.', 'Good morning everyone, and thank you for being here.',
    'Dr. Elena Ortega', '4',
}

# The page's title in the browser tab and in search results.
TITLE = {
    'en': 'Spectacast · Software for hybrid congresses and events',
    'de': 'Spectacast · Software für hybride Kongresse und Events',
    'es': 'Spectacast · Software para congresos y eventos híbridos',
    'it': 'Spectacast · Software per congressi ed eventi ibridi',
}

# Attributes in <head>: the description, also on the social card. The first entry is the one in use.
HEAD = {
    "Spectacast is software for congresses, events and meetings that happen in a venue and online at the same time: remote speakers on each hall's screen, phones as microphones, live translation and badges at the doors, from one control room.": {
        'de': 'Spectacast ist Software für Kongresse, Events und Tagungen, die gleichzeitig vor Ort und online stattfinden: zugeschaltete Vortragende auf der Leinwand jedes Saals, Telefone als Mikrofone, Live-Übersetzung und Badges an den Eingängen, aus einer einzigen Regie.',
        'es': 'Spectacast es un software para congresos, eventos y reuniones que se celebran de forma presencial y en línea al mismo tiempo: ponentes remotos en la pantalla de cada sala, teléfonos como micrófonos, traducción en directo y acreditaciones en las puertas, desde una sola sala de control.',
        'it': "Spectacast è un software per congressi, eventi e riunioni che si svolgono in presenza e online allo stesso tempo: relatori remoti sullo schermo di ogni sala, telefoni come microfoni, traduzione simultanea e badge agli ingressi, da un'unica regia.",
    },
}

# The page's own texts, then the taglines and the trademark line that build.py takes from here.
BODY = {
    'Software for hybrid congresses, events and meetings': {
        'de': 'Software für hybride Kongresse, Events und Tagungen',
        'es': 'Software para congresos, eventos y reuniones híbridos',
        'it': 'Software per congressi, eventi e riunioni ibridi',
    },
    'Run a hybrid congress from one control room.': {
        'de': 'Hybride Kongresse aus einer Regie steuern.',
        'es': 'Dirige tu congreso híbrido desde una sola sala de control.',
        'it': "Dirigi il tuo congresso ibrido da un'unica regia.",
    },
    "Spectacast is software for events that happen in a venue and online at the same time. It brings remote speakers from Zoom onto each hall's screen, turns phones into microphones, translates speakers live and checks badges at the doors.": {
        'de': 'Spectacast ist Software für Veranstaltungen, die gleichzeitig vor Ort und online stattfinden. Sie bringt zugeschaltete Vortragende aus Zoom auf die Leinwand jedes Saals, macht Telefone zu Mikrofonen, übersetzt Vorträge live und prüft Badges an den Eingängen.',
        'es': 'Spectacast es un software para eventos que se celebran de forma presencial y en línea al mismo tiempo. Lleva a los ponentes remotos de Zoom a la pantalla de cada sala, convierte los teléfonos en micrófonos, traduce a los ponentes en directo y comprueba las acreditaciones en las puertas.',
        'it': 'Spectacast è un software per eventi che si svolgono in presenza e online allo stesso tempo. Porta i relatori remoti da Zoom sullo schermo di ogni sala, trasforma i telefoni in microfoni, traduce i relatori in simultanea e controlla i badge agli ingressi.',
    },
    'The halls run on your own Windows PCs or Macs, with OBS Studio and Zoom': {
        'de': 'Die Säle laufen auf Ihren eigenen Windows-PCs oder Macs, mit OBS Studio und Zoom',
        'es': 'Las salas funcionan en tus propios PC con Windows o Mac, con OBS Studio y Zoom',
        'it': 'Le sale funzionano sui tuoi PC Windows o Mac, con OBS Studio e Zoom',
    },
    'What you get': {
        'de': 'Was Sie bekommen',
        'es': 'Qué incluye',
        'it': 'Cosa ti dà',
    },
    'Five things a hybrid event needs. One system.': {
        'de': 'Fünf Dinge, die ein hybrides Event braucht. Ein System.',
        'es': 'Cinco cosas que necesita un evento híbrido. Un solo sistema.',
        'it': 'Cinque cose che servono a un evento ibrido. Un solo sistema.',
    },
    'Remote speakers on screen': {
        'de': 'Zugeschaltete Vortragende auf der Leinwand',
        'es': 'Ponentes remotos en pantalla',
        'it': 'Relatori remoti sullo schermo',
    },
    'Every hall on one screen': {
        'de': 'Alle Säle auf einem Bildschirm',
        'es': 'Todas las salas en una sola pantalla',
        'it': 'Tutte le sale su un solo schermo',
    },
    'Phones as microphones': {
        'de': 'Telefone als Mikrofone',
        'es': 'Teléfonos como micrófonos',
        'it': 'Telefoni come microfoni',
    },
    'Live translation': {
        'de': 'Live-Übersetzung',
        'es': 'Traducción en directo',
        'it': 'Traduzione simultanea',
    },
    'Badges and attendance': {
        'de': 'Badges und Anwesenheit',
        'es': 'Acreditaciones y asistencia',
        'it': 'Badge e presenze',
    },
    'Congress program and timing': {
        'de': 'Kongressprogramm und Zeitplan',
        'es': 'Programa del congreso y horarios',
        'it': 'Programma del congresso e orari',
    },
    "Remote speakers on the hall's screen, like one more camera.": {
        'de': 'Zugeschaltete Vortragende auf der Leinwand des Saals, wie eine weitere Kamera.',
        'es': 'Los ponentes remotos en la pantalla de la sala, como una cámara más.',
        'it': 'I relatori remoti sullo schermo della sala, come una telecamera in più.',
    },
    "Meet joins the Zoom meeting from the hall's PC and gives every remote speaker, and every shared screen, a picture and sound of their own. The hall mixes them like cameras, and sends itself back to the meeting.": {
        'de': 'Meet tritt dem Zoom-Meeting vom Saal-PC aus bei und gibt jeder zugeschalteten Person und jeder Bildschirmfreigabe ein eigenes Bild und einen eigenen Ton. Der Saal mischt sie wie Kameras und schickt sein eigenes Bild zurück ins Meeting.',
        'es': 'Meet entra en la reunión de Zoom desde el PC de sala y da a cada ponente remoto, y a cada pantalla compartida, su propia imagen y su propio sonido. La sala los mezcla como si fueran cámaras y devuelve su programa a la reunión.',
        'it': "Meet entra nella riunione Zoom dal PC di sala e dà a ogni relatore remoto, e a ogni schermo condiviso, un'immagine e un audio propri. La sala li mixa come telecamere e rimanda il proprio programma alla riunione.",
    },
    'Every hall on one screen, and one person to run them.': {
        'de': 'Alle Säle auf einem Bildschirm, und eine Person, die sie steuert.',
        'es': 'Todas las salas en una sola pantalla, y una sola persona para dirigirlas.',
        'it': 'Tutte le sale su un solo schermo, e una sola persona a gestirle.',
    },
    'Director shows the halls side by side: who is speaking, who is waiting, what the audience sees. One touch puts a speaker on air, and rules you set once do what an operator would otherwise do by hand, many times a day.': {
        'de': 'Director zeigt die Säle nebeneinander: wer spricht, wer wartet, was das Publikum sieht. Ein Fingertipp bringt eine Person auf Sendung, und einmal eingerichtete Regeln erledigen, was sonst jemand von Hand tun müsste, viele Male am Tag.',
        'es': 'Director muestra las salas una al lado de otra: quién habla, quién espera, qué ve el público. Un toque pone a un ponente al aire, y las reglas que configuras una vez hacen lo que un operador haría a mano muchas veces al día.',
        'it': 'Director mostra le sale affiancate: chi parla, chi aspetta, cosa vede il pubblico. Un tocco manda in onda un relatore, e le regole che imposti una volta fanno quello che un operatore farebbe a mano, molte volte al giorno.',
    },
    'Any phone becomes a microphone for the hall.': {
        'de': 'Jedes Telefon wird zum Mikrofon für den Saal.',
        'es': 'Cualquier teléfono se convierte en un micrófono para la sala.',
        'it': 'Qualsiasi telefono diventa un microfono per la sala.',
    },
    "Speakers, moderators and people in the audience talk into the phone they already have. The hall's PC receives each phone as one more microphone, over the venue's Wi-Fi, next to the hall's own.": {
        'de': 'Vortragende, Moderation und Publikum sprechen in das Telefon, das sie schon haben. Der Saal-PC empfängt jedes Telefon als ein weiteres Mikrofon, über das WLAN der Location, neben den Mikrofonen des Saals.',
        'es': 'Ponentes, moderadores y público hablan por el teléfono que ya tienen. El PC de sala recibe cada teléfono como un micrófono más, por el wifi del recinto, junto a los de la sala.',
        'it': 'Relatori, moderatori e pubblico parlano nel telefono che hanno già. Il PC di sala riceve ogni telefono come un microfono in più, sul Wi-Fi della sede, accanto a quelli della sala.',
    },
    'The speaker talks in one language. The room hears another.': {
        'de': 'Gesprochen wird in einer Sprache. Der Saal hört eine andere.',
        'es': 'El ponente habla en un idioma. La sala lo oye en otro.',
        'it': "Il relatore parla in una lingua. La sala ne sente un'altra.",
    },
    'Translator listens to a speaker, and an AI voice says it in another language: in the hall, on an interpretation channel of the meeting or in headsets. Every sentence is shown as heard and as said, so you can check it.': {
        'de': 'Translator hört einer sprechenden Person zu, und eine KI-Stimme gibt das Gesagte in einer anderen Sprache wieder: im Saal, auf einem Dolmetschkanal des Meetings oder im Kopfhörer. Jeder Satz wird so gezeigt, wie er gehört und wie er gesagt wurde, damit Sie ihn prüfen können.',
        'es': 'Translator escucha a quien habla, y una voz de IA lo dice en otro idioma: en la sala, en un canal de interpretación de la reunión o en auriculares. Cada frase se muestra tal como se oyó y como se dijo, para que puedas comprobarla.',
        'it': "Translator ascolta chi parla, e una voce IA lo dice in un'altra lingua: in sala, su un canale di interpretariato della riunione o in cuffia. Ogni frase è mostrata come sentita e come detta, così puoi controllarla.",
    },
    'Know who attended what, and hand out the certificates.': {
        'de': 'Wissen, wer woran teilgenommen hat, und die Bescheinigungen ausstellen.',
        'es': 'Saber quién asistió a qué, y entregar los certificados.',
        'it': 'Sapere chi ha seguito cosa, e rilasciare gli attestati.',
    },
    'Every badge carries a QR code. A phone at each door answers in green, amber or red, even when the network is down. Pass counts the minutes in each session and prepares attendance reports and certificates. With Program, which comes with it, the running order of every hall is one timeline.': {
        'de': 'Jedes Badge trägt einen QR-Code. Ein Telefon an jedem Eingang antwortet in Grün, Gelb oder Rot, auch wenn das Netzwerk ausfällt. Pass zählt die Minuten in jeder Sitzung und bereitet Anwesenheitsberichte und Bescheinigungen vor. Mit Program, das dazugehört, ist der Ablauf aller Säle eine Zeitleiste.',
        'es': 'Cada acreditación lleva un código QR. Un teléfono en cada puerta responde en verde, ámbar o rojo, incluso sin red. Pass cuenta los minutos en cada sesión y prepara los informes de asistencia y los certificados. Con Program, que viene incluido, el orden del día de todas las salas es una sola línea de tiempo.',
        'it': "Ogni badge ha un codice QR. Un telefono a ogni ingresso risponde in verde, giallo o rosso, anche senza rete. Pass conta i minuti in ogni sessione e prepara i report delle presenze e gli attestati. Con Program, incluso, la scaletta di tutte le sale è un'unica linea del tempo.",
    },
    "Who it's for": {
        'de': 'Für wen',
        'es': 'Para quién',
        'it': 'Per chi',
    },
    'Built for the people who run the day.': {
        'de': 'Gemacht für die Menschen, die den Tag am Laufen halten.',
        'es': 'Hecho para quienes sacan adelante la jornada.',
        'it': 'Fatto per chi manda avanti la giornata.',
    },
    'Congress organisers': {
        'de': 'Kongressveranstalter',
        'es': 'Organizadores de congresos',
        'it': 'Organizzatori di congressi',
    },
    'Remote faculty on screen, live translation, attendance and certificates, without a large crew.': {
        'de': 'Zugeschaltete Vortragende auf der Leinwand, Live-Übersetzung, Anwesenheit und Bescheinigungen, ohne große Crew.',
        'es': 'Ponentes remotos en pantalla, traducción en directo, asistencia y certificados, sin un gran equipo técnico.',
        'it': 'Relatori remoti sullo schermo, traduzione simultanea, presenze e attestati, senza una grande squadra tecnica.',
    },
    'For congress organisers →': {
        'de': 'Für Kongressveranstalter →',
        'es': 'Para organizadores de congresos →',
        'it': 'Per organizzatori di congressi →',
    },
    'AV and production teams': {
        'de': 'AV- und Produktionsteams',
        'es': 'Audiovisuales y producción',
        'it': 'Service audio-video e produzione',
    },
    'Follow every hall from one desk, with the OBS, NDI and audio equipment you already use.': {
        'de': 'Alle Säle von einem Platz aus verfolgen, mit OBS, NDI und der Audiotechnik, die Sie schon nutzen.',
        'es': 'Sigue todas las salas desde un solo puesto, con OBS, NDI y el equipo de audio que ya usas.',
        'it': "Segui tutte le sale da una sola postazione, con OBS, NDI e l'impianto audio che usi già.",
    },
    'For AV and production teams →': {
        'de': 'Für AV- und Produktionsteams →',
        'es': 'Para audiovisuales y producción →',
        'it': 'Per service audio-video e produzione →',
    },
    'Venues': {
        'de': 'Locations',
        'es': 'Sedes y recintos',
        'it': 'Sedi congressuali',
    },
    'Halls that are ready for hybrid events all year, for every client who books them.': {
        'de': 'Säle, die das ganze Jahr für hybride Veranstaltungen bereit sind, für jeden Kunden, der sie bucht.',
        'es': 'Salas listas todo el año para eventos híbridos, para cada cliente que las reserva.',
        'it': "Sale pronte tutto l'anno per eventi ibridi, per ogni cliente che le prenota.",
    },
    'For venues →': {
        'de': 'Für Locations →',
        'es': 'Para sedes y recintos →',
        'it': 'Per sedi congressuali →',
    },
    'Companies and institutions': {
        'de': 'Unternehmen und Institutionen',
        'es': 'Empresas e instituciones',
        'it': 'Aziende e istituzioni',
    },
    'Town halls, lectures, assemblies and trainings with people in the room and online.': {
        'de': 'Town Halls, Vorlesungen, Versammlungen und Schulungen mit Menschen im Raum und online.',
        'es': 'Reuniones de empresa, clases, asambleas y formaciones con personas en la sala y en línea.',
        'it': 'Convention aziendali, lezioni, assemblee e corsi con persone in sala e online.',
    },
    'For companies and institutions →': {
        'de': 'Für Unternehmen und Institutionen →',
        'es': 'Para empresas e instituciones →',
        'it': 'Per aziende e istituzioni →',
    },
    'How it works': {
        'de': 'So funktioniert es',
        'es': 'Cómo funciona',
        'it': 'Come funziona',
    },
    'From install to on air in three steps.': {
        'de': 'In drei Schritten von der Installation auf Sendung.',
        'es': 'De la instalación al directo en tres pasos.',
        'it': "Dall'installazione alla messa in onda in tre passi.",
    },
    'Install': {
        'de': 'Installieren',
        'es': 'Instala',
        'it': 'Installa',
    },
    'Run Spectacast Setup on a Windows PC in each hall and on one in the control room, or Spectacast for Mac on a Mac. It installs what each computer needs, and one PC is enough to start.': {
        'de': 'Führen Sie Spectacast Setup auf einem Windows-PC in jedem Saal und auf einem in der Regie aus, oder Spectacast für Mac auf einem Mac. Es installiert, was jeder Computer braucht, und für den Anfang genügt ein PC.',
        'es': 'Ejecuta Spectacast Setup en un PC con Windows en cada sala y en uno en la sala de control, o Spectacast para Mac en un Mac. Instala lo que necesita cada ordenador, y para empezar basta un PC.',
        'it': 'Avvia Spectacast Setup su un PC Windows in ogni sala e su uno in regia, oppure Spectacast per Mac su un Mac. Installa quello che serve a ogni computer, e per iniziare basta un PC.',
    },
    'Connect': {
        'de': 'Verbinden',
        'es': 'Conecta',
        'it': 'Collega',
    },
    'Activate each PC with one click in your browser, then connect your halls in Director, starting from the example show. The Ready badge says what is still missing.': {
        'de': 'Aktivieren Sie jeden PC mit einem Klick im Browser und verbinden Sie dann Ihre Säle in Director, ausgehend von der Beispiel-Show. Das Abzeichen „Bereit“ sagt, was noch fehlt.',
        'es': 'Activa cada PC con un clic en el navegador y luego conecta tus salas en Director, a partir del show de ejemplo. La insignia «Listo» dice qué falta todavía.',
        'it': 'Attiva ogni PC con un clic nel browser, poi collega le tue sale in Director, partendo dallo show di esempio. Il badge «Pronto» dice cosa manca ancora.',
    },
    'Run the day': {
        'de': 'Die Show fahren',
        'es': 'Dirige la jornada',
        'it': 'Gestisci la giornata',
    },
    'Follow every hall on one screen. Rules admit speakers, hand over between them and route the sound.': {
        'de': 'Verfolgen Sie alle Säle auf einem Bildschirm. Regeln lassen Vortragende ins Meeting, übergeben von einer Person zur nächsten und leiten den Ton.',
        'es': 'Sigue todas las salas en una sola pantalla. Las reglas admiten a los ponentes, dan paso de un ponente a otro y encaminan el sonido.',
        'it': "Segui tutte le sale su un solo schermo. Le regole ammettono i relatori, gestiscono il passaggio dall'uno all'altro e instradano l'audio.",
    },
    'What you need': {
        'de': 'Was Sie brauchen',
        'es': 'Qué necesitas',
        'it': 'Cosa ti serve',
    },
    'A Windows 10 or 11 PC or a Mac in each hall, and one in the control room': {
        'de': 'Ein PC mit Windows 10 oder 11 oder ein Mac in jedem Saal und einer in der Regie',
        'es': 'Un PC con Windows 10 u 11 o un Mac en cada sala, y uno en la sala de control',
        'it': 'Un PC con Windows 10 o 11 o un Mac in ogni sala, e uno in regia',
    },
    'OBS Studio on each hall computer. It is free, and Setup installs it on Windows.': {
        'de': 'OBS Studio auf jedem Saal-Computer. Es ist kostenlos, und Setup installiert es unter Windows.',
        'es': 'OBS Studio en cada ordenador de sala. Es gratuito, y Setup lo instala en Windows.',
        'it': 'OBS Studio su ogni computer di sala. È gratuito, e su Windows lo installa Setup.',
    },
    'A Zoom account that can host the meetings': {
        'de': 'Ein Zoom-Konto, das die Meetings veranstalten kann',
        'es': 'Una cuenta de Zoom que pueda organizar las reuniones',
        'it': 'Un account Zoom che possa ospitare le riunioni',
    },
    'One network for all the PCs': {
        'de': 'Ein Netzwerk für alle PCs',
        'es': 'Una sola red para todos los PC',
        'it': 'Una sola rete per tutti i PC',
    },
    'Pass needs none of this. It runs in the browser, and the doors are phones, tablets or scanners.': {
        'de': 'Pass braucht nichts davon. Es läuft im Browser, und die Eingänge sind Telefone, Tablets oder Scanner.',
        'es': 'Pass no necesita nada de esto. Funciona en el navegador, y las puertas son teléfonos, tabletas o lectores.',
        'it': 'A Pass non serve niente di tutto questo. Funziona nel browser, e gli ingressi sono telefoni, tablet o lettori.',
    },
    'How it works, in detail →': {
        'de': 'So funktioniert es, im Detail →',
        'es': 'Cómo funciona, en detalle →',
        'it': 'Come funziona, in dettaglio →',
    },
    'A medical congress, eighteen halls, one control room.': {
        'de': 'Ein Medizinkongress, achtzehn Säle, eine Regie.',
        'es': 'Un congreso médico, dieciocho salas, una sola sala de control.',
        'it': "Un congresso medico, diciotto sale, un'unica regia.",
    },
    "Each hall has a PC with OBS and a camera, and its own meeting that connects the auditorium with the operating room, the faculty's hospitals and the remote speakers. Everyone in the meeting appears in the hall as a separate picture, and the hall's program goes back to them. One operator watches all eighteen, and rules handle admitting people, hand-overs between speakers and the audio routing that would otherwise be done by hand, many times a day.": {
        'de': 'Jeder Saal hat einen PC mit OBS und einer Kamera und ein eigenes Meeting, das das Auditorium mit dem Operationssaal, den Kliniken der Faculty und den zugeschalteten Vortragenden verbindet. Jede Person im Meeting erscheint im Saal als eigenes Bild, und das Programm des Saals geht zu ihnen zurück. Eine Person überblickt alle achtzehn, und Regeln übernehmen das Einlassen ins Meeting, die Übergaben zwischen Vortragenden und das Audio-Routing, das sonst viele Male am Tag von Hand erledigt würde.',
        'es': 'Cada sala tiene un PC con OBS y una cámara, y su propia reunión que conecta el auditorio con el quirófano, los hospitales del profesorado y los ponentes remotos. Cada persona de la reunión aparece en la sala como una imagen separada, y el programa de la sala vuelve a ellas. Un solo operador vigila las dieciocho, y las reglas se encargan de admitir a las personas, de los relevos entre ponentes y del encaminamiento de audio que de otro modo se haría a mano muchas veces al día.',
        'it': "Ogni sala ha un PC con OBS e una telecamera, e una propria riunione che collega l'auditorium con la sala operatoria, gli ospedali della faculty e i relatori remoti. Tutti i presenti nella riunione compaiono in sala come immagini separate, e il programma della sala torna a loro. Un solo operatore le segue tutte e diciotto, e le regole gestiscono le ammissioni, i passaggi tra relatori e l'instradamento audio che altrimenti si farebbe a mano, molte volte al giorno.",
    },
    'Plans': {
        'de': 'Pläne',
        'es': 'Planes',
        'it': 'Piani',
    },
    'Pay per hall, for the modules you need.': {
        'de': 'Sie zahlen pro Saal, für die Module, die Sie brauchen.',
        'es': 'Pagas por sala, por los módulos que necesitas.',
        'it': 'Paghi per sala, per i moduli che ti servono.',
    },
    'A yearly subscription if you run events all year, or an event pass for a single congress. Businesses and private persons buy the same plans.': {
        'de': 'Ein Jahresabonnement, wenn Sie das ganze Jahr Veranstaltungen haben, oder ein Event-Pass für einen einzelnen Kongress. Unternehmen und Privatpersonen kaufen dieselben Pläne.',
        'es': 'Una suscripción anual si haces eventos todo el año, o un pase de evento para un solo congreso. Empresas y particulares compran los mismos planes.',
        'it': "Un abbonamento annuale se fai eventi tutto l'anno, o un pass evento per un solo congresso. Aziende e privati comprano gli stessi piani.",
    },
    'Works with': {
        'de': 'Funktioniert mit',
        'es': 'Funciona con',
        'it': 'Funziona con',
    },
    'The tools you already use.': {
        'de': 'Die Werkzeuge, die Sie schon nutzen.',
        'es': 'Las herramientas que ya usas.',
        'it': 'Gli strumenti che usi già.',
    },
    'Your own devices': {
        'de': 'Ihre eigenen Geräte',
        'es': 'Tus propios equipos',
        'it': 'I tuoi apparecchi',
    },
    'Director coordinates, and connectors do the talking. A device of your own is described without code, over HTTP, OSC or plain sockets.': {
        'de': 'Director koordiniert, und die Konnektoren sprechen mit den Geräten. Ein eigenes Gerät beschreiben Sie ohne Code, über HTTP, OSC oder direkte Sockets.',
        'es': 'Director coordina, y los conectores hablan con los equipos. Un equipo tuyo se describe sin código, por HTTP, OSC o sockets directos.',
        'it': 'Director coordina, e i connettori parlano con gli apparecchi. Un tuo apparecchio si descrive senza codice, via HTTP, OSC o socket diretti.',
    },
    'The show in the room keeps running if the internet drops': {
        'de': 'Die Show im Saal läuft weiter, wenn das Internet ausfällt',
        'es': 'El evento en la sala sigue si se cae internet',
        'it': "L'evento in sala continua se cade internet",
    },
    'Software in English, German, Spanish and Italian': {
        'de': 'Software auf Deutsch, Englisch, Spanisch und Italienisch',
        'es': 'Software en español, inglés, alemán e italiano',
        'it': 'Software in italiano, inglese, tedesco e spagnolo',
    },
    'More about Director →': {
        'de': 'Mehr über Director →',
        'es': 'Más sobre Director →',
        'it': 'Scopri Director →',
    },
    'More about Meet →': {
        'de': 'Mehr über Meet →',
        'es': 'Más sobre Meet →',
        'it': 'Scopri Meet →',
    },
    'More about Mic →': {
        'de': 'Mehr über Mic →',
        'es': 'Más sobre Mic →',
        'it': 'Scopri Mic →',
    },
    'More about Translator →': {
        'de': 'Mehr über Translator →',
        'es': 'Más sobre Translator →',
        'it': 'Scopri Translator →',
    },
    'More about Pass →': {
        'de': 'Mehr über Pass →',
        'es': 'Más sobre Pass →',
        'it': 'Scopri Pass →',
    },
    'Connect a device of your own →': {
        'de': 'Ein eigenes Gerät anbinden →',
        'es': 'Conecta un equipo tuyo →',
        'it': 'Collega un tuo apparecchio →',
    },
    'Spectacast Director with four halls side by side: who is in each meeting, the waiting room, Preview and Program': {
        'de': 'Spectacast Director mit vier Sälen nebeneinander: wer in jedem Meeting ist, der Warteraum, Preview und Program',
        'es': 'Spectacast Director con cuatro salas una al lado de otra: quién está en cada reunión, la sala de espera, Preview y Program',
        'it': "Spectacast Director con quattro sale affiancate: chi è in ogni riunione, la sala d'attesa, Preview e Program",
    },
    'In production': {
        'de': 'Im Einsatz',
        'es': 'Caso real',
        'it': 'Sul campo',
    },
    'Pricing': {
        'de': 'Preise',
        'es': 'Precios',
        'it': 'Prezzi',
    },
    'Terms': {
        'de': 'AGB',
        'es': 'Términos',
        'it': 'Termini',
    },
    'Refund Policy': {
        'de': 'Erstattungen',
        'es': 'Reembolsos',
        'it': 'Rimborsi',
    },
    'Privacy': {
        'de': 'Datenschutz',
        'es': 'Privacidad',
        'it': 'Privacy',
    },
    'The control room.': {
        'de': 'Die Regie.',
        'es': 'La sala de control.',
        'it': 'La regia.',
    },
    'The meeting, as separate feeds.': {
        'de': 'Das Meeting, als einzelne Signale.',
        'es': 'La reunión, en señales separadas.',
        'it': 'La riunione, in flussi separati.',
    },
    'Phones as microphones.': {
        'de': 'Telefone als Mikrofone.',
        'es': 'Teléfonos como micrófonos.',
        'it': 'Telefoni come microfoni.',
    },
    'Live translation, as an audio source.': {
        'de': 'Live-Übersetzung, als Audioquelle.',
        'es': 'Traducción en directo, como fuente de audio.',
        'it': 'Traduzione simultanea, come sorgente audio.',
    },
    'Badges, doors and attendance.': {
        'de': 'Badges, Einlass und Anwesenheit.',
        'es': 'Acreditaciones, accesos y asistencia.',
        'it': 'Badge, ingressi e presenze.',
    },
    'halls at the same time': {
        'de': 'Säle gleichzeitig',
        'es': 'salas a la vez',
        'it': 'sale in contemporanea',
    },
    'Zoom meetings, one per hall': {
        'de': 'Zoom-Meetings, eines pro Saal',
        'es': 'reuniones de Zoom, una por sala',
        'it': 'riunioni Zoom, una per sala',
    },
    'systems connected': {
        'de': 'angebundene Systeme',
        'es': 'sistemas conectados',
        'it': 'sistemi collegati',
    },
    'Speakers': {
        'de': 'Zugeschaltete',
        'es': 'Ponentes',
        'it': 'Relatori',
    },
    'Halls': {
        'de': 'Säle',
        'es': 'Salas',
        'it': 'Sale',
    },
    'Mics': {
        'de': 'Mikros',
        'es': 'Micrófonos',
        'it': 'Microfoni',
    },
    'Translation': {
        'de': 'Übersetzung',
        'es': 'Traducción',
        'it': 'Traduzione',
    },
    'Badges': {
        'de': 'Badges',
        'es': 'Acreditaciones',
        'it': 'Badge',
    },
    'operator': {
        'de': 'Operator',
        'es': 'operador',
        'it': 'operatore',
    },
    'Zoom is a trademark of Zoom Communications, Inc. NDI is a registered trademark of Vizrt NDI AB. OBS Studio is a project of the OBS Project.': {
        'de': 'Zoom ist eine Marke von Zoom Communications, Inc. NDI ist eine eingetragene Marke der Vizrt NDI AB. OBS Studio ist ein Projekt des OBS Project.',
        'es': 'Zoom es una marca de Zoom Communications, Inc. NDI es una marca registrada de Vizrt NDI AB. OBS Studio es un proyecto de OBS Project.',
        'it': 'Zoom è un marchio di Zoom Communications, Inc. NDI è un marchio registrato di Vizrt NDI AB. OBS Studio è un progetto di OBS Project.',
    },
}
