# Privacy Policy

Last updated {{date}}

This policy explains what personal data Spectacast handles, why, and what your rights are. It covers the website spectacast.com, the Spectacast customer account, Spectacast Pass, Spectacast Translator, and the licence check in Spectacast Director, Meet and Mic. What the phone app Spectacast Mic does with your voice is in section 11.

## Who we are

**Spectacast** is the controller of the data described here unless a section says otherwise. Privacy contact: {{PRIVACY_EMAIL}}.

## In short

- Most of Spectacast runs on our customers' own computers. The video, audio and meetings of an event stay there, and we do not receive them.
- Three parts send data to the internet: **Spectacast Pass**, which we host, **Spectacast Translator**, which sends speech to an outside AI engine, and **Spectacast Meet**, which signs in to your Zoom account through our server.
- For data about the people at an event (attendees, speakers), **the event organiser is the controller and we act as their processor** (art. 28 GDPR).
- We do not sell personal data, show advertising or use tracking cookies.

## 1. Our customers: account, billing and support

| Data | Why | Legal basis | Kept for |
|---|---|---|---|
| Name, email, organisation (if you have one), country, the plan you have | To run your account and licence | Contract (art. 6.1.b) | While you are a customer, then 12 months |
| Order and payment records | Accounting and tax | Legal obligation (art. 6.1.c) | 10 years (German Commercial and Tax Codes) |
| Emails and support requests | To answer you | Contract, legitimate interest (art. 6.1.f) | 24 months after the last message |

**Paddle.com** sells Spectacast as our reseller and Merchant of Record. Paddle collects your payment details, billing address and tax number directly and is the controller for them under its own [privacy notice](https://www.paddle.com/legal/privacy). We receive from Paddle your name, email, country, what you bought and the payment status, never your card number.

## 2. The licence check (Director, Meet, Mic receiver, Translator)

The installed programs contact our licence server when they start and from time to time. They send the computer's key, the identifier Windows or macOS gives the computer (we store only a hash of it), the computer's name and the program version. Our server sees the computer's IP address. We use this to check that the plan is active and how many halls are in use (contract, art. 6.1.b) and keep the log for 12 months. Once a day they also report totals of use, without any content of the event: minutes on air, Translator minutes per language and badges scanned. When a refund or a payment dispute is opened for your order, we may give Paddle a summary of this log, such as the computers activated and the hours in use, to show whether the plan was used (legitimate interest, art. 6.1.f).

When you sign Spectacast Meet in to Zoom, the sign-in passes through our server. It stores your Zoom name and email, your Zoom user and account numbers, and the authorisation Zoom gives Meet to host your meetings, so that the hall computer can host the meeting on your account (contract, art. 6.1.b). We delete them when you disconnect Meet from Zoom.

## 3. Spectacast Pass: attendee data

Pass is hosted by us for the event organiser. **The organiser is the controller** of attendee data and decides what is collected and why; **we process it on their behalf**, only following their instructions, under a data processing agreement, which we send on request ({{PRIVACY_EMAIL}}).

Data an organiser typically keeps in Pass:

- attendee name, email, organisation, category (for example faculty, delegate, staff) and badge code;
- the times each badge was scanned at each door, and the sessions and time spent in each room computed from them;
- attendance certificates made from those records;
- the names of the organiser's staff who use the admin pages and door scanners.

Where it is kept: on servers of **Hetzner Online GmbH** in the European Union. The door phones keep scans offline until they can send them, then keep only what the scanner screen needs.

How long: the organiser chooses. By default event data is kept for 24 months after the event, which covers continuing medical education (CME) reporting, and is deleted when the organiser deletes the event or 30 days after their plan ends.

Attendees who want to see, correct or delete their data should ask the event organiser. If they write to us, we pass the request on to the organiser.

## 4. Spectacast Translator: speech sent to AI engines

Translator listens to a microphone, a hall feed or a meeting and gives back a live translation. To do that, **the speech is sent live, over an encrypted connection, to the AI engine chosen for that language**:

- **Google** (Gemini API), Google Ireland Limited / Google LLC, or
- **OpenAI** (Realtime API), OpenAI Ireland Ltd / OpenAI, L.L.C.

The engine returns translated audio and a written transcript. Translator shows the transcript on the operator's screen and keeps it in the program's log on the hall computer; it does not send audio or transcripts to us.

While the check for flipped meaning is switched on, Translator also sends the written transcript of the last minute to a text model, which flags the places where the translation says something different from the speaker: a model of Google or, when the customer has set an Anthropic key on the computer, of Anthropic (Anthropic, PBC). The check can be switched off for each lane.

When you use our translation minutes, the program uses **our** engine account: the engine processes the speech as our sub-processor, and **we act as processor for the event organiser**, who is the controller of the speakers' voices. When the customer uses **its own** engine keys, the customer contracts with the engine directly and we receive nothing.

What the engines do with it: under their API terms as published on 17 November 2026, neither Google nor OpenAI uses this API data to train its general models. Both keep it for a limited time to detect abuse, then delete it: OpenAI up to 30 days, Google up to 55 days. We keep the optional request logging of our Google project switched off. Their servers may be outside the EU (including the United States); transfers rely on the EU-US Data Privacy Framework and the European Commission's Standard Contractual Clauses.

Speech can contain personal data, including health information in medical talks (art. 9 GDPR). The organiser must tell speakers that their speech is translated by an outside AI engine, and must not translate speech it has no right to process. The organiser can switch Translator off for any speaker.

## 5. The website spectacast.com

Our server records each visit's IP address, page, date and browser in its access log, to keep the site secure and working (legitimate interest, art. 6.1.f), and deletes the log after 14 days. The site sets no cookies and uses no analytics or advertising. Your account and the Pass admin pages store a sign-in cookie in your browser, which is needed for them to work.

## 6. Who else receives data

- **Paddle.com** (Merchant of Record): orders, payments, invoices, taxes.
- **Hetzner Online GmbH**, Germany: hosting of Pass, the licence server and this website.
- **Google** and **OpenAI**: speech to translate, as described above.
- **Brevo** (Sendinblue SAS), France: sends the emails of your account and the badges that Pass emails to attendees.
- **Porkbun, LLC**, United States: forwards email sent to our spectacast.com addresses to our mailbox.
- Our accountant and lawyers, and public authorities where the law requires it.

Each provider works under a contract that protects the data. A current list of sub-processors is available on request.

## 7. Security

Data travels encrypted (HTTPS). Pass data is on servers in the EU with access limited to the people who run the service, protected by keys, and backed up every night. Phone mics are paired and encrypted end to end with the computer they talk to.

## 8. Your rights

Under the GDPR you can ask us to access, correct or delete your data, to restrict or object to its use, and to receive it in a portable format. Where we rely on consent you can withdraw it at any time. Write to {{PRIVACY_EMAIL}}: we answer within one month. You can also complain to a data protection supervisory authority, in particular the one where you live or work.

For data in Pass or in a translated session, the event organiser is the controller: write to them first.

## 9. Children

Spectacast is a tool for running events. It is not directed at children, and only an adult can buy a plan.

## 10. Changes

If this policy changes we publish the new version here with a new date, and tell customers by email when the change matters.

## 11. The phone app Spectacast Mic

Spectacast Mic turns a phone into a microphone for a computer running Spectacast Mic on the same network.

**In short: your voice goes straight from your phone to the computer you choose, over your local network, and to no server.** There is no account, no advertising and no tracking. We never receive your voice or any data about you.

### What the app sends to the computer

Only while you are on a channel, and only to that channel's computer:

- **Your voice**, live, while your microphone is on. The app does not record it. The computer plays it into a microphone that its programs (Zoom, Teams, OBS and others) can use; what they do with it is under their own terms and the computer operator's control.
- **The name you choose** in the settings (until you choose one, your phone's model name). The computer shows it to its operator and to the other phones on the channel.
- **A random number** made when the app is installed, so that the computer recognises your phone after pairing.
- **How the connection is doing**, so the operator can see why a voice breaks up: the Wi-Fi signal strength, band, channel and speed, how often the phone moves to another access point, packet loss and delay, and whether the screen is off or battery saver is on.

The computer also sees your phone's address on the network, as any device you connect to does.

### What the app does not collect

Your location, contacts, files, photos, the name of your Wi-Fi network, or how you use the app. The app contains no analytics, crash reporting or advertising code.

### Encryption

The first time you join a computer, you pair with a code it shows. From then on everything between your phone and that computer is encrypted (X25519 key exchange, XChaCha20-Poly1305), with keys only your phone and the computer hold. A computer's operator can switch pairing off for a channel; your voice to that computer then travels unencrypted on the local network.

### Scanning the pairing code

On an iPhone or iPad, the app reads the QR code with the camera itself, after asking you for it, and the picture never leaves the phone.

On Android, if you scan the QR code instead of typing the code, the scanning is done by Google Play services, without the app getting access to your camera. Google may collect diagnostic data about the scan, as described in Google's [ML Kit data disclosure](https://developers.google.com/ml-kit/android-data-disclosure) and [privacy policy](https://policies.google.com/privacy). Typing the code avoids it.

### What stays on your phone

Your settings, your name, the last address you typed and the pairing keys.

On Android, they are sealed with a key in Android's secure storage and not backed up to the cloud. Uninstalling the app deletes them.

On an iPhone or iPad, the pairing keys are in the keychain for this device only: they are in no backup and on no other device. The settings, the name and the address are part of the phone's backup, as any app's settings are. Deleting the app deletes the settings; iOS may keep the keys, which are of no use without the computer that holds the other half.

### On the computer

The computer is run by whoever set up the channel, for example your organisation or the event, not by us. It keeps your phone's name, its number and the pairing key so you need not pair again, and a log of connection quality that starts over each time Spectacast Mic starts. It does not save your voice. The computer's operator can remove your phone from its paired phones.

### Your rights

Since we hold no data about you from the app, there is nothing for us to give you or delete; your data on a computer is with its operator. For questions, write to {{PRIVACY_EMAIL}}.
