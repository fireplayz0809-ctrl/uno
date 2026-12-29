# Family Hotel Picker

A vibe coding camp project by Fadi. It helps a family choose a hotel together, so one parent does not do all the work.

## Files
- `src/index.html`: the app (HTML, CSS and plain JavaScript). Edit this one.
- `src/assets/`: the font and pictures. The HTML uses them as `{{asset:name}}`.
- `build.py`: run `python3 build.py` after every change. It writes `index.html`.
- `index.html`: the finished app, one file. Do not edit or read it, it is over 1 MB.
- `docs/`: PRD.pdf (detailed), PRD one page.pdf and Project.pdf.

## Rules
- The finished app must stay one HTML file that works offline. No server, accounts or outside libraries.
- Must have: compare 2 or 3 hotels, let everyone vote, show if a price went up.
- Not this time: chat, flight voting, booking, AI, live prices, price predictions.
- Hotels and flight prices are made up. Keep the "Sample" labels.
- Escape all typed text with `esc()`. Only allow http and https links.
- Use simple, clear English in the app.

## How it works
- All data is one object, `S`, saved in localStorage under `family-hotel-picker`. `render()` redraws the screen.
- The family link puts the trip after `#vote=`. Voters send back a code that starts with `FHP-`.
- Hotel in front: most votes, then fewest "really don't want", then lowest latest price.
- `signal()` picks the booking advice.
- Look: large landscape pictures, white text, navy, pool blue and sunny yellow. The sky changes with each tab.

## Check after changes
Press "Try a demo trip", then test all four tabs, voting, and the layout at 360px wide.

## Ideas for next
Put the app online, test it with a real family, find real hotels (needs a server to keep the key safe).
