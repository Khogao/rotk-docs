# Architecture, Debugging & AI Agent Handoff Guide — ROTK-Gemini (`v9.0.0`, macOS Native Swift / Metal)

> **Purpose:** This document gives any AI coding agent or engineer complete, zero-ambiguity context to build, test, visually verify, debug, or extend **Tam Quốc Chí (`ROTK-Gemini`)** (*Romance of the Three Kingdoms IV: Wall of Fire* — macOS Native HD-2D & Real 3D Metal Remaster, full KOEI 1995 `SAN004s` parity).
>
> **Also read:** [`docs/LESSONS_LEARNED.md`](LESSONS_LEARNED.md) before modifying SwiftUI hit-testing, 1-gate castle geometry, 3D rendering, or Save/Load logic.

---

## 1. Repository Map & File Responsibilities

```text
ROTK-Gemini/                                  # Isolated git worktree (branch: gemini/rotk-antigravity)
├── Package.swift                             # SwiftPM executable target `ROTK4Mac` (macOS 15+, arm64)
├── VERSION                                   # Single source of truth for semver (9.0.0)
├── CHANGELOG.md                              # Full version history (v1.0.0 -> v9.0.0)
├── scripts/
│   ├── bundle_app.sh                         # Release build + AppIcon.icns + ROTK-Gemini.app + codesign + --self-test
│   ├── fix_siege_architecture.swift          # Siege reference geometry utility
│   └── repaint_city_walls.swift              # Batch wall repaint utility
├── Sources/ROTK4Mac/
│   ├── ROTK4MacApp.swift                     # @main entry point, global flock single-instance lock, Save-on-Quit, CLI flags
│   ├── SelfTest.swift                        # 161 automated headless assertions + Retina preview exporter + JSON/MANIFEST exporter
│   ├── InputTest.swift                       # 9 automated mouse/trackpad/keyboard interaction checks
│   ├── Models/
│   │   ├── GameModels.swift                  # City (3 bow tiers), Officer (post/style/injuredMonths/character), Faction, Treasure, CampaignSaveData
│   │   ├── BattleGround.swift                # Single source of truth for 45 directional field sites, 78 symmetric roads (156 routes), UV projection
│   │   ├── CastleSite.swift                  # Exact 43 unique 1-gate KOEI 1995 castle specs (22 SE / 21 SW mirror, 13 watchtowers, 8/28/7 ratings)
│   │   └── FieldLayout.swift                 # Per-battlefield layouts for 16 regional (G1..G16) + 29 historical (H1..H29) battlefields & 7 passes
│   ├── Data/
│   │   ├── HistoricalDatabase.swift          # 43 cities, 78 symmetric undirected roads, 6 scenarios (18/16/8/10/3/3 factions)
│   │   ├── Cities1995.swift                  # Exact 43 × 6 opening economy, garrison, morale, training & arms tables
│   │   ├── ScenarioHostility1995.swift       # All 6 opening hostility matrices (352 pairs / 704 directed values)
│   │   ├── CoreRoster1995.swift              # 76 core hero templates (75 SFC core + Diao Chan #76)
│   │   ├── ExtendedOfficerRoster.swift       # Compatibility/blood-tie tables, @inline(never) portrait classifier, extended officers
│   │   ├── ExtendedOfficerRosterPart2.swift  # Remaining extended officers (total: 454 SFC + Diao Chan = 455 unique officers)
│   │   ├── OfficerCharacter.swift            # 455 × 5-axis hidden personality entries (affinity 0..149, ambition, honour, calm, bravery)
│   │   ├── Treasures1995.swift               # Exact 24 SAN004s treasures + Counterfeit Jade Seal (9,000g diplomatic value)
│   │   ├── Tribes1995.swift                  # 4 foreign tribes (active eras & target city IDs) + 24 ranked tribal officers
│   │   └── ClassicalVietnamese.swift         # Classical Hán-Việt dictionary & diacritic-insensitive search
│   ├── Engine/
│   │   ├── StrategyEngine.swift              # Monthly loop, Economy, Domestic, Personnel, Military (3 bow tiers), Diplomacy, Exile/Settle, Save/Load
│   │   ├── Court1995.swift                   # Hostility, Alliances, Joint Pacts, Zero-gold plots, Merchant (5 goods), 8 Travelers, Gift Treasure
│   │   ├── Ranks1995.swift                   # 6 stations, 15 general titles, Jan pay (30/25/15g), injury tracking & 1-mo healing
│   │   ├── Events1995.swift                  # 4 hidden historical events (Anti-Dong Zhuo, 3-stage Diao Chan, 3 Visits, Emperor)
│   │   ├── BattleEngine.swift                # 14×12 isometric grid, 3 BowGrade tiers, Catapult 3..6, Day-1 pit traps (0..5) & hay BFS (7)
│   │   ├── BattleRules1995.swift             # 1995 combat multipliers (1.5× land, 2.5–3× naval), gate breach → final stand, supplies, captives
│   │   └── DuelEngine.swift                  # 1v1 mounted duel with SFC hidden modifiers (Lu Bu +16, Zhao Yun +7, etc.)
│   ├── Audio/
│   │   └── AudioManager.swift                # 25 BGM (.m4a) + 25 SFX (.wav), zero-overlap crossfade, setAppActive() background pause
│   ├── Input/
│   │   └── GamepadManager.swift              # GCController support (DualSense, Xbox, Switch Pro, 8BitDo)
│   └── UI/
│       ├── Theme.swift                       # ImperialTheme palette, GraphicsStyle (1995 / NEW+), groupedInt(), OfficerBioCard (real stationName & injury pill)
│       ├── BattleBiome.swift                 # Single rule for region/season biome (Spring/Summer/Autumn/Winter) shared by 2.5D and 3D
│       ├── Battle3DTextureLab.swift          # Cached procedural textures & CoreImage biome grading
│       ├── CityLabelLayout.swift             # Collision-free strategic map city nameplate placement
│       ├── TitleView.swift                   # Title screen (VI/EN, 1995/NEW+, Sound Mode Jukebox)
│       ├── ScenarioSelectView.swift          # 6-era picker, Difficulty/HistoryMode, Custom Officer Creator (108 slots)
│       ├── GameHUDView.swift                 # Campaign shell, Date Plaque, Collapsible City Card (Fog of War, Budget Forecast), Chronicle
│       ├── ChinaMapView.swift                # Interactive 43-city China map with 4-season scenery & 78 symmetric roads
│       ├── CommandSheets.swift               # Domestic, Personnel (scrollable, Appoint Office, 15 General Titles), Military (-50% Manufacture), Invasion (3 bow tiers)
│       ├── CourtSheets.swift                 # Market (scrollable 5 goods incl. Strong Crossbows), Foreign (Gift Treasure, filtered Tribes), Plots (0g), Advice
│       ├── CastlePainter.swift               # Procedural 43 unique 1-gate castle painter (feathered palace terrace seam, 13 watchtowers, 4 seasons)
│       ├── FieldPainter.swift                # Procedural 45 battlefield painter (7 passes, 3 naval sites, 4 seasons)
│       ├── BattleView.swift                  # 2.5D tile-locked Canvas renderer (0.00° isometric diamond frames), 3D/2.5D toggle, Hay/Pit buttons
│       ├── Battle3DView.swift                # Real 3D SceneKit/Metal battlefield (±15° safe orbit, continuous fire/rain/snow/bob animations)
│       ├── BattleModels.swift                # Solid catapult, warship & ladder 3D models (shared between 3D and 2.5D)
│       ├── DuelView.swift                    # 1995 letterbox mounted duel stage
│       ├── WanderingCard.swift               # Exile / Wandering Ruler 5-command modal
│       └── PortraitView.swift                # Officer & Sage portrait loader (180 ROTK-Gemini portraits)
├── Assets/
│   ├── MANIFEST.json                         # Machine-readable catalog exported by --self-test
│   ├── Data/                                 # Exported cities_43.json, scenarios_6.json, localization_hanviet.json
│   ├── Audio/                                # 25 BGM (.m4a) + 25 SFX (.wav)
│   └── Images/
│       ├── portraits/                        # 180 painted PNGs (76 core + 96 ext_* + 8 sage_*; 0 o*.png)
│       ├── battle/                           # Base HD siege/field/naval/duel textures
│       ├── scenes/                           # 10/10 unique Han Dynasty command banners
│       ├── sprites/                          # Transparent RGBA HD-2D sprites
│       └── textures/                         # Seamless textures & profile ink-wash backdrop
└── docs/
    ├── ARCHITECTURE_AND_DEBUG.md             # This file
    ├── LESSONS_LEARNED.md                    # Hard-won macOS SwiftUI/Metal/architecture lessons
    ├── CAM_NANG.md                           # Quick Vietnamese gameplay manual
    ├── castle_comparison.html                # 43-castle visual comparison & 4-season showcase
    ├── gui_comparison.html                   # 15-screen GUI comparison (1995 vs NEW+ Real 3D)
    ├── game_guide/                           # 4 offline base64 HTML guides (2026, KOEI Remake, SAN004s Book & OCR)
    └── screenshots/                          # Rendered Retina JPEG previews from ROTK-Gemini.app
```

---

## 2. Hard Invariants (NEVER Break These)

1. **Zero `@State` Macro Usage:** Standalone macOS CommandLineTools (`MacOSX27.3.sdk`) lacks `libSwiftUIMacros.dylib`. Every SwiftUI view stores local state in `@MainActor private final class ...UIState: ObservableObject` held by `@StateObject`.
2. **43 Unique 1-Gate Castles (`CastleSite` + `CastlePainter`):** Every city has **exactly 1 outer gate** (`22` SE-facing, `21` SW-mirrored), `13` watchtowers on widened rampart terraces, defense ratings `8 Ưu / 28 Lương / 7 Khả`, and fixed gate HP `60..140`. The inner courtyard is sunken below the rampart with **2 interior stone staircases** (climbing from courtyard to wall takes 1 full day). Breaching the single gate immediately triggers **Final Stand (`Quyết Chiến`)** — attackers do **not** walk through a 2-gate corridor.
3. **45 Directional Battlefields & 78 Symmetric Roads:** `BattleGround.directionalRoutes1995` matches `HistoricalDatabase` 1-to-1 (`78` undirected roads / `156` directed routes, `0` asymmetric, `43/43` connected). The 7 fortified passes forbid Rams and Catapults during the pass phase and restore them upon breaching into the siege phase.
4. **Crash-Proof Dictionary Construction:** Never use `Dictionary(uniqueKeysWithValues:)` for `[IsoCoord: BattleUnit]` or Hanzi lookups (duplicate officer names exist in Tam Quốc); always use `uniquingKeysWith: { first, _ in first }`.
5. **Save/Load Backwards Compatibility:** Any new field added to `CampaignSaveData` / `Officer` / `City` MUST be `Optional` (`T?`) and explicitly reset in both `startCampaign()` and `loadFromSlot()`.
6. **Prevent Swift `-O` Static Array Inlining Hang:** Keep `@inline(never)` on `ExtendedOfficerRoster.e(...)` and `ExtendedOfficerRoster.defaultPortraitKey(...)`.
7. **180 ROTK-Gemini Portraits & Vietnamese Naming:** Keep 100% of `ROTK-Gemini`'s own `180` portraits (`0 o*.png`). Vietnamese game title is always **`Tam Quốc Chí`** (never `Tam Quốc Chí IV` or `4`); full stat labels (`Thống Soái`, `Võ Lực`, `Trí Lực`, `Chính Trị`, `Mị Lực`); 1-based squad numbering (`1..5`).
8. **Global Single-Instance & Audio Hygiene:** `/tmp/rotk4mac_single_instance.lock` (`flock`), `AudioManager.shared.persistsSettings = false` in headless test entrypoints, and automatic pause when window loses focus (`setAppActive(false)`).
9. **Snapshot-Safe Views:** Controls `ImageRenderer` cannot draw (`ScrollView`, `TextField`, `LazyVStack`) go through `AdaptiveScroll` / `AdaptiveSearchField` / `AdaptiveVStack`.
10. **Live vs Offscreen 3D Parity:** `InteractiveBattleSCNView` enables `rendersContinuously = true`, `isPlaying = true`, `loops = true` for continuous `SCNAction` animations (fire flicker, rain/snow drift, idle bob, move glide) and safe `±0.26 rad` (`±15°`) orbit backed by widened mirrored terrain strips (`margin = 0.48`). Offscreen `renderSnapshot` renders deterministically at `atTime: 0`.

---

## 3. Core CLI Workflows (Build, Test, QA, Visual Inspection)

```bash
# 1. Release arm64 build, package ROTK-Gemini.app (Info.plist v9.0.0), codesign & run --self-test
bash scripts/bundle_app.sh

# 2. Automated verification suites
./ROTK-Gemini.app/Contents/MacOS/ROTK4Mac --self-test          # 161/161 PASS
./ROTK-Gemini.app/Contents/MacOS/ROTK4Mac --input-test         # 9/9 PASS
./ROTK-Gemini.app/Contents/MacOS/ROTK4Mac --play-test /tmp/pt  # 6/6 PASS (stuck 0)
python3 ~/.gemini/config/skills/macos-qa-tester/scripts/qa_macos_app.py .  # 10/10 PASS

# 3. Render Retina previews & convert to docs/screenshots/*.jpg
./ROTK-Gemini.app/Contents/MacOS/ROTK4Mac --render-previews /tmp/rotk_previews_v9
for f in /tmp/rotk_previews_v9/*.png; do
  base=$(basename "$f" .png)
  sips -s format jpeg -s formatOptions 86 -Z 1600 "$f" --out "docs/screenshots/${base}.jpg" >/dev/null
done

# 4. Launch single instance cleanly
(pkill -x ROTK4Mac 2>/dev/null || true); sleep 0.6; open -a ./ROTK-Gemini.app
```

---

## 4. Debugging Quick Reference

| Symptom | Where to Look First |
| :--- | :--- |
| Map clicks ignored on macOS | `ChinaMapView.swift`: `.allowsHitTesting(false)` on `TimelineView`, `SpatialTapGesture` fallback, `.overlay` on zoom controls. |
| 3D orbit exposes black edge | `Battle3DView.swift`: ensure `addTerrain` `margin >= 0.48`, under-walk strip overlap `>= 0.14`, and `maxOrbit <= 0.26`. |
| Rectangular seam behind palace roof | `CastlePainter.swift` step 7: use diagonal feathered `yFade` ramp rather than clamping `y < 196`. |
| Officer hidden in Personnel sheet | `CommandSheets.swift`: `PersonnelCommandSheet` wraps all `ownOfficers` inside `AdaptiveScroll` (never `.prefix(6)`). |
| Missing `v9.0.0` rank/injury/treasure UI | `CommandSheets.swift` (`appoint`, `grantStyle`), `CourtSheets.swift` (`giftTreasure`, `Tribes1995.targetCities`), `Theme.swift` (`stationName`). |
| Unoptimized Debug `--self-test` slow | Always run `--self-test` from the Release binary (`bash scripts/bundle_app.sh`); Debug `CastlePainter.quilt` takes >120s. |
