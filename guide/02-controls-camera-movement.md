# Controls, camera and movement

## Controls

Use the player's control profile. The table shows commonly reported PC defaults, **only for when no profile exists**, and they are not confirmed.

| Action | Often the default |
| --- | --- |
| Move | W A S D |
| Jump, open glider | Space |
| Sprint | Left Shift |
| Crouch, slide | Left Ctrl |
| Fire / place a build | Left mouse |
| Aim down sights | Right mouse |
| Reload / rotate | R |
| Use, open, pick up | E |
| Edit | G |
| Map | M |

Weapon slot and building keys vary too much between sources to list. Read them in Settings.

## The camera

You see your character from behind, **over their right shoulder**. This matters:

- The crosshair is the centre of the screen. It, not your character's gun, is what you aim.
- You can see around the **right** side of a wall while most of your body stays hidden. The left side exposes more of you.
- Very close to cover, the screen may show a target your gun cannot reach. Step sideways until the line is clear.

## Turning to something on screen

To put the crosshair on a point you can see:

1. Measure how far it is from the centre in pixels: `dx` (right is positive), `dy` (up is positive).
2. Find your horizontal field of view once: centre a landmark, turn until it touches the screen's edge, and double that angle. Call it `FOV`. Aiming down sights and scopes change it.
3. Let `W` be the screen width and `f = (W / 2) / tan(FOV / 2)`.
4. `yaw = atan(dx / f)` and `pitch = atan(dy / sqrt(f² + dx²))`.
5. Turn each by `degrees x units per degree`.
6. Look again and correct. For a moving target, move about 80% of the way first, then fix the rest.

## Moving

| Move | How | Use it for |
| --- | --- | --- |
| Run | Hold forward | Normal travel |
| Sprint | Sprint while moving | Crossing open ground, escaping |
| Slide | Crouch while sprinting | Speed downhill, a sudden change of height |
| Jump | Jump | Small gaps and steps |
| Mantle | Jump at a ledge and keep holding forward | Climbing onto roofs and ledges |
| Crouch | Crouch | Quieter steps, smaller target, steadier aim |

Rules:

- **Stamina:** sprinting drains it. Keep some back for an escape.
- **Falls:** a long drop hurts and can eliminate you. Slide down slopes or mantle a ledge instead of dropping.
- **In a fight, don't run in a straight line.** Alternate A and D at uneven intervals.
- **Never stand still in the open.**
- **Water** slows you and leaves you exposed. Cross it only with cover nearby.
