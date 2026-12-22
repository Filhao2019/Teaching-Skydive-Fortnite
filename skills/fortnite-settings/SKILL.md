---
name: fortnite-settings
description: Reads the player's Fortnite keybinds, mouse sensitivity and control toggles from the in-game Settings screens, measures how far the camera turns per mouse movement, and saves a control profile. Use when the user invokes fortnite-settings, asks to check or learn their Fortnite controls, has changed a setting or keybind, or before any task that depends on knowing which key does what in Fortnite.
---

# Fortnite settings check

Goal: build an accurate control profile for THIS player, so that keys and camera movements come from what is on their screen, not from defaults or memory.

## Rules

- **Read only.** Never change a setting or a keybind. Never click a keybind box (the game would capture your next key as the new bind), and never click Reset, Apply or Save. If the game asks whether to keep changes, choose to discard them and tell the player.
- **Never guess.** If a value is cut off, blurry or off screen, scroll or look again. If you still cannot read it, write `unreadable`.
- **Never start a match.** Do not press Play or Ready for a public, ranked or tournament match at any point.
- Read the settings again on every run. An old profile may be out of date.

## Step 1: Check you can start

1. Find the Fortnite window. If the game is not running, ask the player to open it and stop here.
2. Confirm the game is in the lobby. If a match is in progress, ask the player to finish or leave it first.

## Step 2: Open Settings

Open the lobby menu and choose Settings (the gear). Tab names and order change between updates, so identify each tab by the labels on its page. You need:

- the mouse and keyboard page (sensitivity),
- the keyboard controls page (keybinds),
- the general game page (hold or toggle behaviour, building and editing options).

## Step 3: Read sensitivity and toggles

Open `references/profile-template.md` and fill in the sensitivity and behaviour tables exactly as shown on screen, including units (`%` or `x`). Scroll each page from top to bottom so that nothing below the fold is missed.

## Step 4: Read every keybind

1. On the keyboard controls page, start at the top and scroll to the bottom in small steps, so consecutive views overlap.
2. For each action record the action name, the primary key and the secondary key. Write `unbound` for an empty box.
3. Keep the game's section headings (movement, combat, building, editing and so on). The same key can do different things in different modes.
4. Record mouse buttons and wheel directions as shown (for example "Mouse 4", "Wheel Down").

Then scroll back to the top and check the list once more against the screen.

## Step 5: Measure camera movement

The percentages alone do not say how far YOUR mouse movements turn the camera. Measure it.

This step moves the camera inside the game. Tell the player that, and ask before doing it. It must be done in a private island where the player is alone. If they say no, write `not measured` and skip to Step 6.

Mouse DPI is not needed: it describes the physical mouse, and this measures your own movements.

**Horizontal (hip fire)**
1. Stand still with no weapon aimed. Look level.
2. Pick a thin, fixed, distinctive landmark (the edge of a wall, a pole) and put the crosshair exactly on it.
3. Move the mouse right in equal steps of a known size, adding up the distance, until the same landmark is back under the crosshair. Use smaller steps near the end.
4. That total is one full turn (360 degrees). `units per degree = total / 360`.
5. Repeat to the left. If the two results differ by more than 5%, measure again. If they still differ, record `calibration failed` and tell the player.

**Vertical**
1. Move down until the view stops moving (straight down).
2. Move up in equal steps, adding up the distance, until it stops again (straight up).
3. That is about 180 degrees. `units per degree = total / 180`.

**Aiming, scope, build and edit modes**
Repeat the horizontal measurement in each mode if you can enter it. If you cannot, estimate it from the multiplier (`hip units per degree / multiplier`, with 40% written as 0.4) and mark it `estimated`.

**To turn by an angle:** `mouse movement = degrees x units per degree`.

## Step 6: Close and save

1. Leave Settings with Back or Escape without applying anything.
2. Save the completed template as `fortnite-control-profile.md` in the player's Documents folder, replacing the old one. If you cannot write files, show the whole profile in the chat.

## Step 7: Report

Tell the player, briefly:

- where the profile was saved,
- anything `unbound`, `unreadable`, `estimated` or `not measured`,
- any key bound to two actions in the same mode.

In later Fortnite tasks, use the keys and measurements from this profile. If something in game does not behave as the profile says, run this skill again.
