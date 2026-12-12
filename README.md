# Shot Log

A tracker for a shoot day that lives on your phone. Tap a shot to move it through **to shoot → shot → keeper**. The list survives closing the app, works with no signal, and the log copies out as text when you hand footage to an editor.

Installable on Android (add to home screen) and iPhone (Share → Add to Home Screen). No Play Store, no build tools.

## What it does

- Add shots as you plan or as you go
- Tap the left mark to cycle: `·` to shoot → `✓` shot → `★` keeper
- Project name and list are saved on the device
- **Copy log** puts the day's list on the clipboard as text
- **Clear day** empties the list for the next shoot

## Files

| File | Purpose |
|---|---|
| `index.html` | The whole app — markup, style, logic, no dependencies |
| `manifest.webmanifest` | Makes it installable and names it on the home screen |
| `sw.js` | Caches the app so it opens offline on set |
| `make-icon.py` | Regenerates the two icons (`python3 make-icon.py`) |

## Live

GitHub Pages serves it from the repo root. Open the Pages URL on the phone, then use the browser's *Add to Home screen*.

Add `?test=1` to the URL to run the built-in self-check; results appear in the browser console.
