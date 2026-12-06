# Changes from upstream

This is the Asciiverse packaging of Hengband by the Hengband development
team (github.com/hengband/hengband, the `upstream` remote). Branch
`asciiverse` starts at upstream's release tag `3.0.2.7-Beta`; the commits
below are ours. Work is on hold (see CLAUDE.md).

## Code

- Player files (`src/main/angband-initializer.cpp`,
  `src/system/h-config.h`): on Unix the folders the game writes to,
  `apex` (scores), `bone`, `data` (the counts file), `save` and `user`
  (settings, keymaps, dumps), are in `$XDG_STATE_HOME/hengband`, else
  `~/.local/state/hengband`, created on start. Nothing goes to
  `~/.angband` and nothing is written into `lib`. Upstream's
  `-d<what>=<path>` options still override each folder.
- Data (`src/main.cpp`): the game reads its `lib` folder from beside the
  running program when there is one (`/proc/self/exe` on Linux,
  `_NSGetExecutablePath()` on macOS, so a symbolic link to the program
  still finds it); else `ANGBAND_PATH` or `./lib/` as before.

## Packaging (new files)

- `asciiverse/build.sh`: the English edition (`--disable-japanese`),
  curses frontend only, no X11, and `--disable-net`: no libcurl, no
  score server, no error reports, nothing contacts the network. Fully
  static in Alpine; on macOS against the system's ncurses.
