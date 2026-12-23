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

## Windows (from v3.0.2.7-Beta-av.6)

Windows x86-64 and ARM64 build the same curses frontend as Linux and
macOS (`main-gcu.cpp`), in MSYS2 on GitHub's Windows runners (UCRT64 gcc,
CLANGARM64 clang) with Hengband's own autotools build, against MSYS2's
ncurses, whose console driver draws in the Windows console. Linked
statically (`-static`, `NCURSES_STATIC`): the program imports only
Windows' own DLLs. Archives are `hengband-<target>.zip` with
`hengband.exe` beside the `lib` folder. The workflow starts each one
with `--output-spoilers`, which loads all the data.

Upstream's Windows edition is its window frontend (`main-win.cpp`,
Visual Studio), and `#ifndef _WIN32` in its code means "not that
edition". The terminal build on Windows defines `ASCIIVERSE_WINCURSES`,
and these places read `#if !defined(_WIN32) ||
defined(ASCIIVERSE_WINCURSES)` instead, as the Unix terminal build has
them:

- `term/z-term.h`, `term/z-term.cpp`: `term_nuke()`.
- `io/record-play-movie.h`, `io/record-play-movie.cpp`: browsing a
  recorded movie by name, and the wall and floor characters of movies
  recorded on the window edition.
- `view/display-scores.h`, `view/display-scores.cpp`: the score list
  from the command line.
- `load/load.cpp`: "Savefile does not exist." starts a new game.
- `main/angband-initializer.cpp`: the state folder, which on Windows is
  `%LOCALAPPDATA%\hengband`.

Other changes for it (marked "Asciiverse"):

- `main-gcu.cpp`, the curses frontend: on Unix it sets the terminal up
  with termios and reads keys as bytes from standard input, which the
  Windows console has neither of. With `ASCIIVERSE_WINCURSES` it uses
  none of the terminal-driver calls (ncurses' console driver sets the
  console up) and reads keys with `getch()` through upstream's own
  `USE_GETCH` option, whose code is brought up to the `curses::`
  namespace the rest of the file uses. Keypad mode is on there, and the
  arrow keys, Home, End, Page Up and Down and the number pad give the
  digit keys that move in both keysets; Backspace, Enter and Delete give
  their characters, other function keys nothing. Delays use curses'
  `napms()` (no `usleep()` on Windows).
- `main-unix/unix-sound.cpp`, `main-unix/unix-music.cpp`: left out of
  the Windows terminal build (`#ifndef ASCIIVERSE_WINCURSES` around
  each): only the X11 frontend calls them, and they start their player
  with `posix_spawn()`, which Windows lacks.
- `util/angband-files.cpp`: `path_from_sjis()`, which turns the game's
  file names into Windows paths, reads them in the system's code page,
  as `getenv()` and `std::filesystem` give them, not as Shift-JIS (code
  page 932): the window edition's names are Shift-JIS, the terminal
  build's are not, and a state folder under a user name with letters
  outside ASCII would have been misread.
- `bot/bot-report.cpp`: the window edition's `attach_console()` (which
  gives a window program a console for its messages) is not called: the
  terminal build is a console program.
- The workflow links Windows' socket library and `winmm` (`LIBS=-lws2_32
  -lwinmm`): the game's bot control server and its movie timing use
  them, and upstream's Visual Studio project names them itself.
- `main.cpp`: the `lib` folder beside the program found through
  `GetModuleFileNameW()` on Windows (declared on its own, not through
  `<windows.h>`, whose macros clash with the game's names).
- `external-lib/include/fmt/base.h`: Hengband's change to {fmt} that
  steps over Shift-JIS double-byte characters when checking format
  strings on Windows now applies to the Japanese edition only (`JP`),
  whose Windows build is in Shift-JIS. The English edition's source is
  UTF-8, whose bytes that check misread: the format strings of
  `view/display-lore-magics.cpp` were rejected, which stopped the first
  attempt (2026-12-22).
- `external-lib/include/fmt/format.h` (`<cstdlib>`) and
  `smith/object-smith.h` (`<vector>`): headers they use but got only
  through GCC's C++ library, not LLVM's (CLANGARM64).

The source was first checked on Linux: every file the build compiles
passes clang's syntax check for both Windows targets. v3.0.2.7-Beta-av.3
av.4 and av.5 were tagged and built but never released: that check had
dropped its "fatal error" lines (missing headers) and left out the two
sound files above, and the Windows runners stopped at `main-gcu.cpp`'s
`<sys/ioctl.h>` (av.3) and those files' `<spawn.h>` (av.4); av.5
compiled everything and stopped at the link (the libraries above). The check
now runs over the Makefile's own list of 892 files.

The macOS archives of this release are those of v3.0.2.7-Beta-av.2,
unchanged: GitHub's Mac runners were oversubscribed and the release
changes nothing on the Mac side (`macos-carry` in the workflow).

## Not built

- X11, the Japanese edition, sound, music and tiles (`lib/xtra` is an
  empty submodule here).
