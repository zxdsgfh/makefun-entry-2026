[![make.fun · best-open-world-game-20261224-0000](https://make.fun/badge/best-open-world-game-20261224-0000.svg)](https://make.fun/bounty/best-open-world-game-20261224-0000?utm_source=github&utm_medium=readme&utm_campaign=best-open-world-game-20261224-0000)
[![rank](https://make.fun/badge/best-open-world-game-20261224-0000/zxdsgfh/makefun-entry-2026/rank.svg)](https://make.fun/bounty/best-open-world-game-20261224-0000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=best-open-world-game-20261224-0000)
[![reward](https://make.fun/badge/best-open-world-game-20261224-0000/zxdsgfh/makefun-entry-2026/reward.svg)](https://make.fun/bounty/best-open-world-game-20261224-0000?utm_source=github&utm_medium=readme&utm_campaign=best-open-world-game-20261224-0000)

# Silt-Walker: The Amber Tide

An original open-world micro-epic in a single HTML file. Cross a copper
desert under a coming eclipse, follow the glowing Amber Route between six
landmarks, and reignite the Lume-Pylons before the light goes out for good.

Built for the make.fun bounty "Make the best open world game"
(`best-open-world-game-20261224-0000`). Design brainstormed with Gemini
(prompt and reply kept beside this file); all code written for this entry.
No assets, no libraries, no network requests — everything is drawn and
synthesised in vanilla canvas/WebAudio.

## Play

Open `game/index.html` in a desktop browser, or serve it:

```sh
node serve.ts        # http://localhost:8080
```

## Controls

- **WASD / arrows / hold mouse** — walk the flats
- **Shift** — sprint (stamina)
- **E** — talk to NPCs, perform quest rites at landmarks
- **F** — mount / dismount the sand-skiff (fast, drifts, leaves a wake)
- **M** — map of the Amber Flats
- **Esc** — pause

## The world

A 4800×3200 desert with biome tints, dunes, cacti, crystal fields, rust-fog,
ember rain, and a five-minute day/night cycle with carved lamplight and stars.
Six landmarks — the Copper Needle, the Leviathan's Ribs, the Neon Sinkhole,
the Monolith Path, the Great Wind-Fan, and the Prism Dome — are linked by the
Amber Route of glowing stones, shown on the minimap, compass, and full map.

## The quest: The Final Ignition

1. **Awaken** — speak with the Automaton at the Copper Needle; receive the Spark Core.
2. **Scavenge** — find the Conductive Veil beneath the Leviathan's Ribs.
3. **Refuel** — charge the Core in the Neon Sinkhole.
4. **Repair** — seat the Core in the relay atop the Monolith Path; the bridge of light opens.
5. **Ignite** — light the final beam at the Prism Dome and end the eclipse.

Along the way: 24 collectible ember shards, six named NPC wanderers with
their own lines, landmark discovery banners, and an end screen tallying
rites, shards, discoveries, and time.

## Screenshots

`shots.json` lists staged renders (`?shot=start|play|night|map|end&seed=7`)
so screenshots are real frames of the game's own code. Capture at 1280×720
into `screenshots/` as `1-start.jpg`, `2-play.jpg`, `3-night.jpg`, `4-map.jpg`
(each under 256 KiB) before submitting.

## Hand-in

`main.ts` (Node 22) copies `game/` and `screenshots/` to `/output` and writes
`/output/dossier.json` with the vendored `vendor/makefun-game.ts`, unchanged
from the kit.

## License

MIT — see `LICENSE`.
