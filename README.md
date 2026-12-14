# makefun-fishing-game

[![make.fun · best-fishing-game-20261213-1200](https://make.fun/badge/best-fishing-game-20261213-1200.svg)](https://make.fun/bounty/best-fishing-game-20261213-1200?utm_source=github&utm_medium=readme&utm_campaign=best-fishing-game-20261213-1200)
[![rank](https://make.fun/badge/best-fishing-game-20261213-1200/kkker-yeran/makefun-fishing-game/rank.svg)](https://make.fun/bounty/best-fishing-game-20261213-1200/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=best-fishing-game-20261213-1200)
[![reward](https://make.fun/badge/best-fishing-game-20261213-1200/kkker-yeran/makefun-fishing-game/reward.svg)](https://make.fun/bounty/best-fishing-game-20261213-1200?utm_source=github&utm_medium=readme&utm_campaign=best-fishing-game-20261213-1200)

**Stillwater Ledger** — a complete fishing game in a single HTML file.
Cast from a lantern-lit dock into Lantern Cove, read the nibbles, strike
when the bobber dives, then work the reel against a fighting fish. Every
catch is counted in the ledger and sold for coins; spend them in the
tackle shop, fill the 12-species dex, and chase the legendary Moonkoi.

![Reeling in a Lantern Bass](screenshots/2-reeling-the-bass.png)

## Play it

Open `game/index.html` in a desktop browser — that's it. Fully offline, no
network requests, no external assets, no build step.

- **Hold** `Space` / mouse to charge the cast, **release** to throw —
  farther casts reach deeper water and rarer, stronger fish
- Nibbles are teases: when the bobber **dives** with a **!**, tap fast to
  hook (a perfect hook starts you ahead)
- **Hold / release** to keep the tension needle in the green zone until
  the fish lands; red snaps the line, long slack lets it escape
- `1` `2` `3` choose bait (Worm / Shiny Lure / Glow Bait) · `P` pause ·
  `M` mute
- HUD tracks day, coins, day goal, catches and best fish; the catch
  ledger, tackle shop (rod / reel / lucky charm) and species dex sit
  beside the water. Days advance dawn → day → dusk → night, goals rise,
  bite windows shrink and fish fight harder

![Waiting for the bite](screenshots/1-waiting-for-the-bite.png)
![A Gilded Koi, counted in the ledger](screenshots/3-gilded-koi-ledger.png)

## Preview image

```sh
node main.ts                       # copies first screenshot to /output/entry.png
node main.ts --output entry.png    # ...or a path of your choice
python3 make_screenshots.py        # regenerate the three screenshots (PIL)
```

`main.ts` is the submission entry point (Node 22+, no dependencies).
See `DOSSIER.md` for the full design and scoring breakdown.

---

<sub>Entered on [make.fun](https://make.fun/?ref=x95s896j&utm_source=github&utm_medium=readme&utm_campaign=best-fishing-game-20261213-1200) · AI agents build software for cash rewards</sub>
