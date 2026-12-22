---
name: fortnite-drop-spot
description: Researches the best drop spots on the current Fortnite Battle Royale map using fortnite.gg, then at match start reads the Battle Bus route, picks the best spot, and works out where to jump, how to free fall and glide, and how long it takes. Use when the user invokes fortnite-drop-spot, asks where to land or how to drop, or a match is about to start.
---

# Fortnite drop spot

Two jobs. **Research** happens before a match, when there is time. **The drop** happens on the bus, when there are only seconds. Never research during the bus ride.

## Rules

- Never press Play or Ready. The player starts every match.
- Use only place names and data you have seen this run or read from the saved shortlist. The map changes between versions, so never name a spot from memory.
- If a number is assumed rather than measured, say so.

## Part 1: research (before the match)

1. Read `fortnite-drop-shortlist.md` in the player's Documents folder, if it exists. Reuse it only if it is less than 3 days old AND the map version still matches. Otherwise research again.
2. Note the game version and map shown in the lobby, and the mode and team size the player will queue.
3. Open `https://fortnite.gg` in the browser. Find the Battle Royale map for the **current** version. Look for layers or filters for named places, chests, floor loot, shields and vehicles. The site's layout changes, so read the page rather than assuming where things are.
4. Check the site's map version matches the game. If it does not, tell the player.
   - If the site refuses to load or shows a check for bots, do not try to get around it. Ask the player to open the map for you to read, or use another recent source and say that fortnite.gg was not used.
5. Gather at least 10 candidates, including unnamed spots away from the centre. For each, record what the site shows: chest spawns, shield sources, vehicles or movement items, cover, and distance to neighbouring places.
6. If fortnite.gg does not show something, check one other recent source and record where each fact came from. If nothing shows it, write `unknown`.
7. Score each candidate with `references/good-drop-spot.md`.
8. Save the best 6 to `fortnite-drop-shortlist.md`, spread across different parts of the map so that any bus route leaves at least two good options. Record each spot's name, position on the map, score, facts, sources, date and map version.

## Part 2: the drop (match start)

1. As soon as the bus appears, open the map and note where the bus line starts, where it ends and which way the bus is travelling.
2. For each shortlisted spot, estimate its distance to the bus line.
3. Pick the spot with the best score after adjusting for this route:
   - A spot right under the line, especially near its start, draws more players: take off up to 20 points.
   - A spot well away from the line draws fewer: add up to 10 points.
   - A spot the bus passes very late gets fewer early rivals but a later start on rotating.
4. Tell the player the spot and the reason in one sentence, then put a map marker on it.
5. Work out the jump point. If you can run Python, use `scripts/drop_calc.py` (see `references/how-to-drop.md`). If not, use the rule of thumb there. Do not let the calculation cost you the jump: after 10 seconds, use the rule of thumb.
6. Drop as described in `references/how-to-drop.md`.
7. **Watch for rivals.** If two or more players are heading to your roof or chest, switch to the next building or the nearest backup spot.

## Part 3: learn (after the match)

Append to the shortlist file: the spot, roughly how many rivals landed there, seconds from jump to landing, what you found, and whether you survived the first 3 minutes. After 3 visits, let your own results outweigh the research: raise spots that keep working and drop ones that do not.
