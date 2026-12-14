# Program guide

<p class="lede">Spectacast Program is the running order of every hall: the lists of talks and live cases, placed on screens and times, prepared and started on air through Director.</p>

## What you need

- An event in [Pass](/docs/pass/), with its days and sessions. The day's hours on the timeline run from the first session to the last.
- To prepare and start items on air: [Director](/docs/director/) in the control room, reachable from Pass over the internet. We set up that link with you.

## Open it

Open **Program** from the app menu at the top left of Pass, or go to [spectacast.com/program](/program). Sign in with your Spectacast account, or with a key that opens only Program: make one in Pass under **Attendees**, **API keys**, with the scope **Program app**, for whoever runs the program. That key opens nothing else of Pass.

## Import the lists

Press **Import Excel…** and pick one or more lists (`.xlsx` or CSV), one row per item. The first row names the columns: who (`speaker` or `surgeon`), what (`title` or `procedure`), `hospital`, `city`, `day`, and if you have them `screen`, a start time, the minutes and a `clip`.

Before anything is saved, Program shows every row with what it tidied (dates written as text, names in capitals, the same city spelt two ways) and lets you correct it there. Importing a list again updates its items without undoing your corrections.

## Plan the day

- Drag an item from **To schedule** onto a screen and a time; drag its bottom edge to change its minutes.
- Click an item to change any of its texts, its type (Zoom, VOD, information card…), the Zoom room it comes from or its clip. Changes save as you type.
- **Timeline** shows a column per screen, **Rows** a row per screen, **Columns** a list per screen. **Fit** shows the whole day.
- A red dashed edge marks an item that overlaps another, runs outside the day's hours, or is a VOD without a clip.
- Ctrl+Z undoes the last change; the arrow keys move the selected item by 5 minutes.

## On air

In an item's window, **Prepare** sends it to the screen's Preview in Director, with its lower third and scene. **Start** presses Transition, or the hall presses it, and Program reads the real start time from Director. **End** closes it. A screen's header shows a red dot while something is on air.

For the control room, **Full screen** in the ⋯ menu shows a tile per screen with what is on air, the minutes left and what is next. Nothing can be changed there.

## After the event

**History** lists every step with who did it and when. **Real program (CSV)** gives the planned and the actual times of every item side by side.
