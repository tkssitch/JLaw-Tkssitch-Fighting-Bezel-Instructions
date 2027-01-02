<h1 align="center">JLAW TKSSITCH</h1>
<h2 align="center">Fighting Bezel Instructions</h2>
<p align="center"><strong>Arcade artwork with a purpose.</strong><br>Know the moves. Discover the secrets. Keep playing.</p>
<p align="center"><b>289 curated fighting-game entries</b> &nbsp; | &nbsp; <b>16 arcade systems</b> &nbsp; | &nbsp; <b>RetroBat-ready</b></p>

## The project

The goal is simple: bring the experience of learning a game from the original arcade cabinet into a modern home arcade. A player should be able to look beside the screen, understand the controls, try a special move, and discover something new without reaching for a phone. The artwork should feel like it belongs to that cabinet, not like a generic cheat sheet pasted over the screen.

The collection is curated and directed by **JLaw Tkssitch**, with AI-assisted research, design, scripting, and validation. It demonstrates an iterative workflow that combines historical arcade references with modern media tooling and human-led design feedback.

## Gallery

Select an image to view the full-size PNG. The dark or transparent center is the protected gameplay opening, not a gameplay screenshot.

| Street Fighter II | Mortal Kombat II |
| :---: | :---: |
| [![Street Fighter II](decorations/fighting_instructions/games/cps1/sf2.png)](decorations/fighting_instructions/games/cps1/sf2.png) | [![Mortal Kombat II](decorations/fighting_instructions/games/fbneo/mk2.png)](decorations/fighting_instructions/games/fbneo/mk2.png) |
| **Tekken 3** | **World Heroes** |
| [![Tekken 3](decorations/fighting_instructions/games/psxarcade/tekken3.png)](decorations/fighting_instructions/games/psxarcade/tekken3.png) | [![World Heroes](decorations/fighting_instructions/games/neogeo/wh1.png)](decorations/fighting_instructions/games/neogeo/wh1.png) |
| **BloodStorm** | **Alien Challenge** |
| [![BloodStorm](decorations/fighting_instructions/games/fbneo/bloodstm.png)](decorations/fighting_instructions/games/fbneo/bloodstm.png) | [![Alien Challenge](decorations/fighting_instructions/games/fbneo/aliencha.png)](decorations/fighting_instructions/games/fbneo/aliencha.png) |

## What's included

This is a strictly curated fight-focused arcade collection: genuine versus and arena fighters and ring combat. Side-scrolling beat-'em-ups, hack-and-slash, solo or cooperative boss-rush and shooter or vehicle hybrids are excluded, even if a game has a secondary versus mode. Actual game mechanics matter more than a generic genre tag.

- **289 PNG and CFG pairs**: 285 custom instruction designs and four existing authentic instruction designs retained where appropriate.
- Exact system and arcade ROM basenames, including selected noteworthy variants.
- Full or compact character move cards depending on roster size and readable space. Supers, finishers and fatalities take priority when space is limited.
- Arcade-style button glyphs, directional and fluid-motion diagrams, and game-specific visual treatments.
- A separate, selectable decoration set. The standard Bezel Project stays intact.
- The [game inventory](Fighting%20Game%20Inventory.csv), [system counts](System%20Counts.txt), validation script and [changelog](CHANGELOG.md).

**Media only.** No ROMs, BIOS, CHDs, emulator binaries, personal configuration, saves or account information are distributed.

## Supported systems

| System | Bezels | System | Bezels |
| --- | ---: | --- | ---: |
| Atomiswave | 9 | CPS1 | 8 |
| CPS2 | 28 | CPS3 | 9 |
| FinalBurn Neo | 98 | Hikaru | 1 |
| MAME | 3 | Sega Model 1 | 1 |
| Sega Model 2 | 6 | Sega Model 3 | 3 |
| Naomi | 16 | Naomi 2 | 2 |
| Neo Geo | 67 | Hyper Neo Geo 64 | 4 |
| PSX Arcade | 25 | Sega ST-V | 9 |
| **Total** | **289** | **Systems** | **16** |

Check the inventory for exact file names and game revisions. Other platforms or front ends may use a different overlay configuration format; direct compatibility has not been established for them.

## Install in RetroBat

1. On GitHub, select **Code > Download ZIP** to download the entire collection. Extract the ZIP. Alternatively, clone the repository using Git.
2. Back up any existing `decorations/fighting_instructions` folder in your RetroBat installation.
3. Copy the repository's `decorations` folder into the **root of your existing RetroBat installation**. Your original Bezel Project folder is not overwritten.
4. Open RetroBat and select **Main Menu > Game Settings > Decorations > FIGHTING_INSTRUCTIONS**. Use the option only where desired; for other games return to The Bezel Project or your preferred decorations.
5. Launch a supported game and check that the bezel fits the screen, the monitor area is visible and the instructions match the expected revision.

The installed folder layout is:

```text
RetroBat/
  decorations/
    fighting_instructions/
      games/
        cps1/
          sf2.png
          sf2.cfg
        fbneo/
          mk2.png
          mk2.cfg
        psxarcade/
          tekken3.png
          tekken3.cfg
        ... other systems ...
```

To remove the optional set, select another decoration and remove only the `fighting_instructions` folder after backing it up.

## Design and engineering process

1. **Research the game.** Confirm arcade revisions, controls, characters and commands using arcade manuals, genuine instruction cards, MAME command data, and version-specific sources. Do not assume that a console or different revision has identical controls.
2. **Design for the cabinet.** Match game art, fonts, colors and visual language. Preserve the original cabinet character and usable screen area; create varied instruction layouts rather than identical boxes. Use authentic visuals when available and appropriate.
3. **Fit the instructions to the space.** Use complete character moves where readable; prioritize finishers and supers for dense rosters. Tekken uses LP/RP/LK/RK; motion notation preserves the difference between smooth stick motions and distinct direction inputs.
4. **Review and refine.** Compare batches visually, reject generic-looking regressions, check readability and game-specific fit, and incorporate feedback before repeating a layout. Do not sacrifice legibility to force more commands into a small area.
5. **Validate the files.** Keep the matched PNG/CFG pair and system/ROM basename. Check transparency, geometry, file integrity and source consistency before updating a design. Save revisions and document changes so updates can be reproduced.

### Quality and limits

The current 289-pair release has been checked against a file-integrity inventory. The images and CFGs are static assets; this is not a claim that every move, game revision, emulator, or cabinet display has been gameplay-tested. Spot-tested corrections and known limitations should be recorded in future commits. Feedback on real cabinets is welcome.

To validate the download locally with Python 3:

```shell
python validate_pack.py
```

This compares the installed pack inventory and PNG SHA-256 values, checks PNG signatures and ensures every artwork file has its matching CFG. It does not verify gameplay or the correctness of individual move commands.

## Updates and corrections

This project is intended to be maintained, not frozen as a single ZIP. Download the latest version or use Git pull to receive changes. Follow the [changelog](CHANGELOG.md).

For a correction, include the system, exact ROM basename, arcade revision, the instruction or visual problem, a screenshot if available, and a reliable source for the correction. When contributing a new design, preserve the transparent opening and geometry, keep matching PNG/CFG pairs, update the inventory hash, and run the validator before committing.

## Credits and rights

Project direction and curation: **JLaw Tkssitch**. AI-assisted design, research, automation and quality review were used throughout the project.

Original arcade cabinet graphics, game characters, logos, fonts and instructions may be protected by third-party rights; they remain the property of their respective rights holders. We acknowledge [The Bezel Project](https://github.com/thebezelproject), arcade publishers and original artists, as well as preservation communities and manual archivists. This is an independent fan project, not an official product or affiliation. No rights over third-party artwork are asserted or granted. Redistribution of such assets requires appropriate permission; report attribution or rights concerns with the affected file and source.

**JLaw Tkssitch | Arcade preservation, design and practical automation.**
