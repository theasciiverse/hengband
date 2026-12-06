# Hengband

**THE SERPENT OF CHAOS WAITS ON LEVEL 100. OBERON GUARDS THE STAIRS.**

You start in Outpost, a small town at the edge of a very large world, with
a little gold and your kit. Next door is the Yeek cave, and a fierce Yeek
king at its bottom. Beyond it lie the orc caves and the Labyrinth, the
towns of Telmora, Morivant, Angwil and Zul, and twenty dungeons in all:
a Volcano, a Graveyard, a Dragon's Lair, sunken Numenor, R'lyeh, Hell and
Heaven. Northeast of Morivant is the dread dungeon of Angband. Oberon
waits on its 99th level, and only when he falls does a staircase appear
to the last level, where the Serpent of Chaos comes across the dungeon to
slay you for your impudence.

Hengband is a roguelike in the Angband line: turn-based, one life, every
level made new. It is famous for having more of everything:

- **Nearly forty races and almost thirty classes**, from the Samurai,
  Ninja and Berserker to the Blue-Mage who learns monsters' own spells,
  the Imitator, the Mirror-Master and the Weaponsmith
- **Ride your pets**: tame a horse or a dragon and fight from its back
- **Fourteen hundred monsters**, and a Monster Arena in town where you
  bet on which of four will win
- **Quests, bounties and a museum**, poker at the casino, and a home
  that holds twenty pages of loot
- **Two weapons at once**, and skills that grow with every weapon and
  spell you use

## Controls

- **Arrow keys** or the number pad: move, and attack by walking into a
  monster
- **Enter**: the menu of every command, so nothing has to be learned
  by heart
- **g**: pick up; **i**: inventory; **w**: wield; **q**: quaff; **r**: read;
  **m**: cast
- **<** / **>**: stairs; in the wilderness, **<** opens the world map
- **?**: help; **Ctrl-X**: save and quit

## History

Angband grew out of Moria at the start of the 1990s. In 1994
Topi Ylinen, bored with monsters he could beat, made Zangband:
Angband set in Roger Zelazny's Amber, with a magic system inspired by
Master of Magic and new terrors such as Death swords, Cyberdemons and
Great wyrms of power. Robert Ruehlmann and the Zangband DevTeam carried
it on, and Mitsuhiro Itakura translated it into Japanese.

From that Japanese Zangband, Mr.Hoge and many others made Hengband,
first released in June 2000. They added riding, two-weapon fighting, a
great wilderness and its dungeons, and class after class; an English
edition followed in December 2001. Hengband became the root of a family
of its own (PosChengband, FrogComposband and FroxComposband all grow from
it). Today the Hengband development team develops it in the open on
GitHub, rewritten in modern C++, with new betas through the year.

## Credits

- Hengband: Mr.Hoge and the Hengband development team
- Zangband: Topi Ylinen, Robert Ruehlmann and the Zangband DevTeam;
  Japanese Zangband: Mitsuhiro Itakura
- Angband: Ben Harrison and others; Moria: Robert Alan Koeneke and
  James E. Wilson
- Licence: the Moria/Angband notice, free to share, not for profit
  (COPYING)

## This package

The English terminal edition, built for the Asciiverse catalog. The
program reads its data from the `lib` folder beside it and keeps your
saves, scores, settings and character dumps in `$XDG_STATE_HOME/hengband`
(usually `~/.local/state/hengband`). It never goes online. PATCHES.md
lists what Asciiverse changed.

Build: `sh asciiverse/build.sh` (needs autoconf, automake, pkg-config and
the ncurses headers), then `sh asciiverse/stage.sh` puts the program and
its data in `stage/`. A fully static Linux build:
`docker run --rm -v "$PWD":/src -w /src alpine:3.22 sh asciiverse/build.sh`.
