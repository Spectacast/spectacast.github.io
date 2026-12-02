# How Spectacast works

<p class="lede">One PC in each hall, one in the control room, an ordinary Zoom meeting for each hall and the phones people already carry. This page shows what stands where, what happens during the day and what you need.</p>

{{cta}}

{{venue}}

## In each hall: one PC

The hall PC runs OBS Studio, which mixes the cameras, the slides and the remote speakers into the picture the room sees. Spectacast Meet joins the hall's Zoom meeting from this PC and hands every remote speaker, and every shared screen, to OBS as a picture and sound of their own. The hall's program goes back into the meeting, so the people online see and hear the room.

{{story:feeds}}

## In the control room: every hall on one screen

Spectacast Director runs on the control-room PC and talks to every hall PC over the venue's own network. Each hall is a strip on the dashboard: who is in the meeting and who is talking, the waiting room, Preview and Program. The operator picks a speaker and puts them on air with one touch, and the next hall is right beside it.

{{shot:director-channels|Spectacast Director with four halls side by side: who is in each meeting, the waiting room, Preview and Program}}

## Rules do the routine

Admit the faculty as they arrive, mute the hall when a video plays, put everything back after a PC restarts: rules react to what happens in the meeting, in OBS and on the microphones, and do it the same way every time. Each rule shows when it last ran and why.

{{story:rule|Animation: Dr. Elena Ortega enters Hall A's waiting room, the rule "Auto admit" lights up, and she appears in the meeting}}

## Online: an ordinary Zoom meeting

Remote speakers and the online audience join a Zoom meeting as they always do, with nothing new to install on their side. Each hall has its own meeting. When the meeting has interpretation channels, listeners pick their language there as usual.

## In people's hands: phones as microphones

With the free Spectacast Mic app, a speaker, a moderator or someone in the audience talks into their own phone. The hall PC receives each phone as one more microphone, over the venue's Wi-Fi, and Director shows its level and can mute it from the control room.

{{story:mic}}

## Between languages: live translation

Spectacast Translator listens to a speaker, and an AI voice says it in another language: on the hall's loudspeakers, on an interpretation channel of the meeting, or in headsets. Its control page shows every sentence as heard and as said, so someone who knows both languages can follow along.

{{story:translate}}

## At the doors: badges and attendance

Spectacast Pass runs in the browser. Every badge carries a QR code; a phone, a tablet or a scanner at each door reads it and answers in green, amber or red. Afterwards Pass shows who was in which session, and for how long, and participants download their certificate of attendance when they meet the requirements you set.

{{story:cert}}

## What you need

- A PC with Windows 10 or 11 in each hall, and one in the control room
- OBS Studio on each hall PC. It is free.
- A Zoom account that can host the meetings
- One network for all the PCs
- For Mic: the venue's Wi-Fi, and the free app on each phone
- For Pass: nothing but a browser, and a phone, a tablet or a scanner at each door

## Set it up in three steps

1. **Install.** Run Spectacast Setup on each PC and pick Control room or Hall PC. It installs what that PC needs.
2. **Connect.** Each PC shows a code. Type it into your account to activate the PC, then open the dashboard and connect your halls, starting from the example show.
3. **Run the day.** Follow every hall on one screen. The rules admit speakers, hand over between them and route the sound.

The full order, PC by PC, is in [Getting started](/docs/getting-started/).

## When the internet drops

The halls and the control room talk over the venue's own network, so the show in the room keeps going. The doors keep deciding on their own and send their scans when the network is back. The online meeting and the translation engines do need the internet.

## What Spectacast does not do

Spectacast does not replace Zoom: the people online join a Zoom meeting, and Meet works with Zoom today. It does not replace your cameras, your mixer or OBS Studio either; it connects them and runs them from one place. A meeting where everyone sits at their own computer needs none of this. Installation, on-site crew and show operation are not part of the plans; ask us for a quote.
