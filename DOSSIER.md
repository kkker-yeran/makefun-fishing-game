# Stillwater Ledger — dossier

## The game

A complete, original fishing game in a single `index.html`. You fish from a
lantern-lit dock on Lantern Cove: water with depth zones, a cast line and
bobber, fish shadows below the surface, a hooked fish fighting on the line,
every catch counted and priced in a catch ledger, plus a tackle shop and a
12-species dex that together show what the day was worth.

Open `game/index.html` in any desktop browser. It runs fully offline from
its own static file: no network requests, no external assets, no build step.

## How to play

1. **Cast** — hold Space/mouse to charge (oscillating power meter),
   release to throw. Cast distance picks the depth zone: shallows hold
   minnows and perch; deep water holds pike, salmon, koi and worse.
2. **Wait** — the bobber ripples and nibbles tease you. Striking early is
   refused; only the real dive (with a big `!`) counts.
3. **Hook** — tap inside the bite window. Reaction speed grades the hook:
   PERFECT / Good / Just in time, and a perfect hook starts the reel
   progress ahead.
4. **Reel** — hold/release to keep the tension needle inside the green
   zone while the fish surges. Green fills landing progress; red risks a
   snapped line; slack for 2.4s lets the fish shake free.
5. **Ledger & shop** — catches sell automatically into coins, are listed
   in the catch ledger with weight, rarity and price, and unlock dex
   entries. Coins buy a stronger rod (wider green zone), a faster reel,
   and a lucky charm (rare-fish odds). Bait choice (Worm / Shiny Lure /
   Glow Bait) trades per-cast cost against rarity.

## Controls

- **Hold/release Space or mouse** — charge and cast; tap to hook;
  hold/release to work the reel. An on-screen action button mirrors this.
- **1 / 2 / 3** — bait. **P / Esc** — pause. **M** — mute.
- Buttons for pause, end/next day, help and sound.

## Features

- 12 original species (Puddle Minnow → legendary Moonkoi, plus the Old
  Boot) with depth preference, weight range, fight strength, rarity and
  price; selection is weighted by cast distance, bait, luck and day.
- Full state machine: idle → charging → casting → waiting (nibble teases)
  → bite window → reeling (tension mini-game with surge physics) →
  caught/escaped, with graded hooks and three distinct failure modes.
- Day structure with coin goals; sky cycles dawn → day → dusk → night;
  later days pay more but shrink the bite window and strengthen fish.
- Animated Canvas scene: gradient sky, sun/moon and stars, drifting
  clouds, mountains, pines, layered waves, fish shadows, dock, lantern,
  angler with bending rod, splashes and floating coin text.
- HUD, catch ledger, tackle shop and species dex in DOM beside the canvas;
  WebAudio blips (no audio files); best catch persisted in localStorage.

## Scoring

Fish price scales with species base value, individual weight, and day
multiplier (minnow ~6 coins → Moonkoi ~600+). Day goal starts at 120
coins and rises by 90 per day.

## Technical notes

- `game/index.html`: single file, embedded CSS/JS, Canvas 2D, zero
  dependencies, zero network requests. All art, names and sounds original.
- `main.ts`: Node 22+ submission entry; copies the first screenshot to
  `/output/entry.png` (or `--output <path>`), validating the PNG signature.
- `make_screenshots.py`: regenerates the three 1280×800 screenshots in
  `screenshots/` (waiting for the bite / reeling the bass / Gilded Koi in
  the ledger) with PIL, mirroring the game's states and HUD.
