# Changes from upstream

This is the Asciiverse packaging of Hengband by the Hengband development
team (github.com/hengband/hengband, the `upstream` remote). Branch
`asciiverse` starts at upstream's release tag `3.0.2.7-Beta`; the commits
on it are ours. We ship the English terminal (curses) edition only.

Hengband's licence (`lib/help/jlicense.txt`) asks that a changed copy
keep every copyright notice, say that it was changed and how (this file),
and never send scores to Hengband's score server (this build has no
networking at all).

## Code

- Player files (`src/main/angband-initializer.cpp`,
  `src/system/h-config.h`): on Unix the folders the game writes to,
  `apex` (scores), `bone`, `data` (the counts file), `save` and `user`
  (settings, keymaps, dumps, spoilers), are in `$XDG_STATE_HOME/hengband`,
  else `~/.local/state/hengband`, created on start. Nothing goes to
  `~/.angband` and nothing is written into `lib`. Upstream's
  `-d<what>=<path>` options still override each folder.
- Data (`src/main.cpp`): the game reads its `lib` folder from beside the
  running program when there is one (`/proc/self/exe` on Linux,
  `_NSGetExecutablePath()` on macOS, so a symbolic link to the program
  still finds it); else `ANGBAND_PATH` or `./lib/` as before.

## Content

The Asciiverse catalog carries no sexual content, so these are cut from
the English texts. Whole entries are dropped; where a gap would show, a
short line in the same spirit takes the place of the old one. The
Japanese texts are not changed (the English build does not show them).

- The **Sexy personality** is no longer offered or rolled at birth: its
  sex limit in `src/player/player-personality.cpp` matches no player sex,
  so the birth menu skips it for everyone as it already did for men. Its
  slot (index 8) stays, so the other personalities and saves keep their
  numbers; its English name is now "Unused" and its explanation (in
  `src/birth/birth-explanations-table.cpp`) "Not available". Its help
  section and table rows are gone from `lib/help/raceclas.txt`, and its
  name from the personality list in `lib/help/version.txt`.
- Its item, the **Sexy Swimsuit** (`lib/edit/BaseitemDefinitions.jsonc`,
  id 614), has no allocations, so it is never generated, and is renamed
  "Strange Garment"; the artifact made on it (of Milim the Valkyrie,
  which can therefore not appear either) says "garment" for "swimsuit".
- **Monster names and descriptions** (`lib/edit/MonraceDefinitions.jsonc`):
  Moire, Queen of Rebma keeps only her first sentence; Yibb-Tstll's
  quote is replaced by a line from the Japanese description; the
  Daemonette of Slaanesh loses her bikini; the Courts of Chaos demon's
  quote loses "Nude" and "sexless"; the Keeper of Secrets' "perverted"
  magic is "dark"; Jasra, Brand's Mistress is Jasra, Queen of Kashfa,
  with a new line; "plunder the mistress" is "carry off the king's
  beloved"; Tough Zote loses "SENSUAL".
- **Monster speech** (`lib/edit/MonsterMessages.jsonc`): "wonders aloud
  about your sexual orientation", the "Lowbrow sex industries" line (two
  speakers) and the "Japan is a divine nation" line (two speakers).
- **The spell Succubus's Kiss** (`lib/edit/SpellDefinitions.jsonc`) is
  Demon's Nexus.
- **Name lists, rumours and a book** (`lib/file/`): Lolita (`w_low.txt`);
  Sex Beast, Libido and Great god Porno (`silly.txt`); Chastity Belt,
  of Teleporno and of Hentai (`a_cursed.txt`); of Hentai (`w_cursed.txt`);
  Kiss of Saccubus (`a_med.txt`); five rumours (the two about Flora's
  sexy boots, animals and sex, the vestal virgins, Judge Porn-Starr) from
  `rumors.txt`; the paragraph about Grandpa in `books/book-003_en.txt`.
- **The temple keeper** Mistress the Chastity
  (`src/store/store-owners.cpp`) is Prudence the Modest.
- **The Sterility mutation** (`src/action/mutation-execution.cpp`,
  `src/player-info/mutation-info.cpp`, `src/io/mutations-dump.cpp`)
  stops "the monsters around you from breeding"; "mass impotence" and
  "the strain of forcing abstinence" are gone.
- **Hallucination verbs** (`src/combat/hallucination-attacks-table.*`):
  "emasculates" and "molests" are cut from the English list.

## Packaging (new files)

- `asciiverse/build.sh`: the English edition (`--disable-japanese`),
  curses frontend only, no X11, and `--disable-net`: no libcurl, no
  score server, no error reports, nothing contacts the network. Fully
  static in Alpine (musl, static ncursesw); on macOS against the
  system's ncurses. It exports a `TERM` for configure's curses checks.
- `asciiverse/stage.sh`: the av archive: the program, `lib/{edit,file,
  help,pref}` beside it without the build files, our README, this file,
  `asciiverse/COPYING` and upstream's `THIRD-PARTY-NOTICES.txt`.
- `asciiverse/nfpm.yaml`: .deb, .rpm, .apk and Arch packages: the program
  and its data in `/usr/lib/hengband`, a link `/usr/bin/hengband`, the
  licence and notes in `/usr/share/doc/hengband`. No `.desktop` file.
- `asciiverse/COPYING`: the repository has no licence file; this quotes
  the Moria/Angband notice its sources carry and Hengband's own terms
  for changed copies.
- `asciiverse/README.md`: the README in each archive.
- `asciiverse/record-preview.py`, `asciiverse/hengband.cast`: the catalog
  preview.
- `asciiverse/hengband.toml`, `asciiverse/hengband.md`: the catalog
  manifest and store page, as copies of hub's.
- `.github/workflows/asciiverse-release.yml`: builds all of it on a
  `v*-av.*` tag. Upstream's own workflows run on its `develop` and
  `master` branches and on pull requests, which this repository does not
  have; `cleanup-ccache-caches.yml` is removed and
  `check-rng-evaluation-order.yml` loses its weekly schedule, so nothing
  runs here on a timer.
- `CLAUDE.md`: our notes, then upstream's (`@AGENTS.md`).

## Not built

- Windows (tried 2026-12-22, not built): Hengband's own Windows edition
  is a window frontend (`main-win.cpp`, Visual Studio), not a terminal
  one. The curses frontend was tried in MSYS2 over five CI rounds on
  `windows-2025` (UCRT64 gcc) and `windows-11-arm` (CLANGARM64 clang),
  with Hengband's own autotools build and MSYS2's ncurses: `configure`
  found the curses frontend (`USE_GCU`), and with `_WIN32` the Unix-only
  parts (user ids, `SET_UID`) are left out as intended. The build then
  stopped in the bundled fmt library: its compile-time format checks
  (`consteval`) rejected the format strings of
  `view/display-lore-magics.cpp` on both compilers, and with clang
  `fmt/format.h` also missed `malloc`/`free`. Saves would have gone to
  `%APPDATA%\hengband` (a small change to the state-folder code, not
  committed since the build did not finish). Getting further means
  working through fmt and those strings on MinGW, a port of its own.
- X11, the Japanese edition, sound, music and tiles (`lib/xtra` is an
  empty submodule here).
