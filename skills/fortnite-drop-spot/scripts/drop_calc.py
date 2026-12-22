#!/usr/bin/env python3
"""Where to jump from the Battle Bus to reach a target soonest.

Positions are map pixels. Every speed and height default is an unofficial
estimate: override it with a measured value.
"""
import argparse
import math


def point(text):
    x, y = text.split(",")
    return float(x), float(y)


def flight(distance, a):
    """Return (dive_seconds, glide_seconds) to cover `distance` metres, or None if out of reach."""
    drop = a.bus_height - a.target_height
    # Dive as long as possible: it is the fast way down. Two limits apply.
    by_height = (drop - a.deploy_height) / a.dive_fall
    glide_reach = a.glide_speed * drop / a.glide_fall
    lost_per_dive_second = a.glide_speed * a.dive_fall / a.glide_fall - a.dive_speed
    by_distance = (glide_reach - distance) / lost_per_dive_second
    if by_distance < 0:
        return None
    dive = max(0.0, min(by_height, by_distance))
    return dive, (drop - a.dive_fall * dive) / a.glide_fall


def plan(a):
    (sx, sy), (ex, ey), (tx, ty) = a.bus_start, a.bus_end, a.target
    length = math.hypot(ex - sx, ey - sy)
    if length == 0:
        raise SystemExit("Bus start and end are the same point.")
    ux, uy = (ex - sx) / length, (ey - sy) / length
    best = None
    steps = int(length * a.meters_per_pixel / 2) + 1
    for i in range(steps + 1):
        s = length * i / steps
        x, y = sx + ux * s, sy + uy * s
        distance = math.hypot(tx - x, ty - y) * a.meters_per_pixel
        legs = flight(distance, a)
        if legs is None:
            continue
        arrival = s * a.meters_per_pixel / a.bus_speed + sum(legs)
        if best is None or arrival < best["arrival"]:
            best = {"arrival": arrival, "jump": (x, y), "distance": distance,
                    "dive": legs[0], "glide": legs[1]}
    off_line = abs((tx - sx) * uy - (ty - sy) * ux) * a.meters_per_pixel
    return best, off_line


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--bus-start", type=point, required=True, metavar="X,Y")
    p.add_argument("--bus-end", type=point, required=True, metavar="X,Y")
    p.add_argument("--target", type=point, required=True, metavar="X,Y")
    p.add_argument("--meters-per-pixel", type=float, required=True)
    p.add_argument("--bus-height", type=float, default=832)
    p.add_argument("--target-height", type=float, default=0)
    p.add_argument("--bus-speed", type=float, default=73)
    p.add_argument("--dive-fall", type=float, default=32)
    p.add_argument("--dive-speed", type=float, default=14.5)
    p.add_argument("--glide-speed", type=float, default=18.5)
    p.add_argument("--glide-fall", type=float, default=7)
    p.add_argument("--deploy-height", type=float, default=100)
    a = p.parse_args()

    best, off_line = plan(a)
    print(f"Target is {off_line:.0f} m from the bus line.")
    if best is None:
        raise SystemExit("Out of reach from this route. Pick another spot.")
    print(f"Jump at map position {best['jump'][0]:.0f},{best['jump'][1]:.0f}, "
          f"{best['distance']:.0f} m from the target.")
    print(f"Dive about {best['dive']:.0f} s, then glide about {best['glide']:.0f} s.")
    print(f"Time in the air: {best['dive'] + best['glide']:.0f} s. "
          f"Landing {best['arrival']:.0f} s after the bus leaves the start of the line.")


if __name__ == "__main__":
    main()
