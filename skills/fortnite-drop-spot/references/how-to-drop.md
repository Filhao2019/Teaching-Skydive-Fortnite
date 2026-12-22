# How to drop

## The three stages

| Stage | What you do | Camera and keys | Gets you |
| --- | --- | --- | --- |
| Dive, straight down | Fastest fall | Look straight down, hold forward | Height lost fastest, little distance |
| Dive, angled | Fall and travel | Face the marker, look about 45° down, hold forward | Both |
| Glide | Travel far, fall slowly | Glider open, face the marker, hold forward | Most distance |

The glider opens by itself at a set height above the ground **directly below you**, so it opens sooner over hills. Open it early with Jump only when you need the extra distance. If the game lets you close it again, do so once you can reach the target diving.

## Starting numbers

These come from community sources that disagree, and none is official. **Replace them with your own measurements.**

| Value | Assumed |
| --- | --- |
| Bus height above ground | 832 m |
| Bus speed | 73 m/s |
| Dive: fall speed | 32 m/s (about 37 straight down) |
| Dive: forward speed | 14.5 m/s |
| Glide: forward speed | 18.5 m/s |
| Glide: fall speed | 7 m/s |
| Glider opens by itself | about 100 m above ground |

## Distance and time

With those numbers, on flat ground:

| Distance from where you jump | How | Time in the air | Of which diving | Of which gliding |
| --- | --- | --- | --- | --- |
| 0 m | Dive straight or angled | 37 s | 23 s | 14 s |
| 300 m | Dive straight or angled | 37 s | 23 s | 14 s |
| 600 m | Angled dive | 37 s | 23 s | 15 s |
| 900 m | Dive, then glide | 53 s | 19 s | 34 s |
| 1200 m | Dive, then glide | 68 s | 14 s | 54 s |
| 1500 m | Dive, then glide | 83 s | 10 s | 73 s |
| 2000 m | Dive, then glide | 109 s | 3 s | 106 s |

In short: up to about 600 m you lose no time by travelling; beyond that you must glide longer, and every extra 100 m costs about 5 seconds.

## Where to jump

The bus is much faster than you are, so **ride it as close as you can**.

**Rule of thumb**
1. Target within 500 m of the bus line: jump just before the bus draws level with it, then dive at it.
2. Target 500 to 1000 m away: jump a little earlier, dive toward it, then open the glider when the marker stops getting closer fast enough.
3. Farther: jump as the bus draws level, open the glider early and glide.

**Calculated**
1. Find the map scale in advance (once per map version): in an earlier match, stand on the ground, mark a point, read the distance shown in game, and divide it by the distance in screen pixels on the map.
2. Read the pixel positions of the bus line's start and end and of the target, without zooming or moving the map between readings.
3. Run:

```sh
python3 scripts/drop_calc.py --bus-start 100,200 --bus-end 900,700 --target 500,300 --meters-per-pixel 2.5
```

It prints where on the map to jump, how long to dive and glide, and the time to landing. Jump when your position on the map reaches that point. If the game does not allow jumping yet at that point, jump as soon as it does. The calculator assumes flat ground.

## Landing

1. Aim for a particular roof or chest, not the place as a whole.
2. Land on high ground or a roof first, then work downward.
3. Land beside a weapon and pick it up at once.
4. If a player will clearly beat you there, turn away while you still have height.

## Measure your own numbers

During a drop, keep the marker on your target and note the distance shown and the time, once a second if you can.

- **Dive straight down** above the marker: the change in distance per second is your fall speed.
- **Time** from jump to glider, and glider to ground.
- **Forward speed:** open the glider high up and watch how fast the distance to a far marker falls.

Save the results in `fortnite-drop-shortlist.md` and pass them to the calculator (`--dive-fall`, `--glide-speed`, `--glide-fall`, `--deploy-height`, `--bus-height`, `--bus-speed`).
