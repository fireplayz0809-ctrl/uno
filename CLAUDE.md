# Family Hotel Picker

A vibe coding camp project by Fadi. It helps a family choose a hotel together, so one parent does not do all the work.

## Files
- `src/index.html`: the app (HTML, CSS and plain JavaScript). Edit this one.
- `src/assets/`: the font and pictures. The HTML uses them as `{{asset:name}}`.
- `build.py`: run `python3 build.py` after every change. It writes `family-hotel-picker.html`.
- `family-hotel-picker.html`: the finished app, one file. Do not edit or read it, it is over 1 MB.
- `docs/`: PRD.pdf (detailed), PRD one page.pdf and Project.pdf.

## Rules
- The finished app must stay one HTML file that works offline. No server, accounts or outside libraries.
- Must have: compare 2 or 3 hotels, let everyone vote, show if a price went up.
- Not this time: chat, flight voting, booking, AI inside the app, live prices, price predictions.
- AI ideas are copy and paste only: the app makes a question, people use their own AI app, then paste the answer back. No keys in the file.
- Only the demo trip has made-up hotels. Keep the "Sample" labels there. Real trips must not show made-up hotels or prices.
- Never trust links or prices from AI. The app makes a Google Hotels link, and people type in the real price.
- Escape all typed text with `esc()`. Only allow http and https links.
- Use simple, clear English in the app.

## How it works
- All data is one object, `S`, saved in localStorage under `family-hotel-picker`. `render()` redraws the screen.
- The family link puts the trip after `#vote=`. Voters send back a code that starts with `FHP-`.
- Hotel in front: most votes, then fewest "really don't want", then lowest latest price.
- `question()` writes the AI question and `readAnswer()` reads the pasted answer. Keep their format the same.
- Saved trips, family links, vote codes and AI answers are checked by the `clean...()` functions and the `MAX` limits.
- `signal()` picks the booking advice.
- Look: large landscape pictures, white text, navy, pool blue and sunny yellow. The sky changes with each tab.

## Check after changes
Press "Try a demo trip", then test all four tabs, voting, a new trip with a pasted AI answer, and the layout at 360px wide.

## Ideas for next
Put the app online, test it with a real family, find real hotels (needs a server to keep the key safe).
