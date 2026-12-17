# 3x Bigger Than Me: 1 Tiny Robot, 2 Flour Handprints, 1 Lopsided Loaf

![Python](https://img.shields.io/badge/python-3.13-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Entry](https://img.shields.io/badge/entry-1024x1024-orange)

Entry for the make.fun bounty
[One Image: A Friendly Robot Trying to Bake Bread](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef).

One clear comic idea, readable at a glance: a tiny flour-dusted kitchen
robot in oversized oven mitts proudly lifts a hilariously lopsided
sourdough loaf — far bigger than itself — overhead like a trophy, flour
handprints on both cheeks. A small smoking oven and a kitchen timer sit
softly blurred behind; nothing else competes with the robot and its loaf.

## Run

```bash
python3 -P -s main.py
```

Writes the 1024x1024 picture to `/output/entry.png`
(or `$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set).
The shipped picture is `entry.jpg` (JPEG bytes, under 1 MiB);
`main.py` guards its size and header before copying it out.

![The proud little baker](entry.jpg)
