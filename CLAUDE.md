# Hengband (Asciiverse packaging)

Hengband by the Hengband development team, the big Zangband descendant
behind the Composband line, its English terminal (curses) edition,
packaged for the Asciiverse catalog and as system packages. Upstream is
active (github.com/hengband/hengband, branch `develop`, remote
`upstream`, a beta release about monthly): don't change the game beyond
PATCHES.md; list anything we change there.

- Branch `asciiverse` (the default) starts at upstream's release tag
  `3.0.2.7-Beta`; `origin` is github.com/theasciiverse/hengband.
- Release: tag `v<upstream tag>-av.<n>` (first: `v3.0.2.7-Beta-av.1`) and
  push it; `.github/workflows/asciiverse-release.yml` builds Linux (static,
  Alpine) and macOS (both arches) and publishes the archives, SHA256SUMS
  and system packages. For a new upstream release, merge its tag into
  `asciiverse`, then rebuild and re-check the content cuts below.
- Local build: `JOBS=4 systemd-run --user --scope -p MemoryMax=4G sh
  asciiverse/build.sh` (needs autoconf, automake, pkg-config,
  libncurses-dev; about 15 minutes, over a thousand C++ files), then
  `sh asciiverse/stage.sh`. For a quick rebuild after a small change:
  `make -C src -j4 hengband`, then `cp src/hengband hengband && strip
  hengband`.
- Smoke test without a terminal: `XDG_STATE_HOME=$(mktemp -d)
  ./stage/hengband --output-spoilers` loads all data and writes spoiler
  files (also a handy way to sweep the visible English texts).
- Data in `lib/` beside the binary; player files in
  `$XDG_STATE_HOME/hengband`. No networking (`--disable-net`).
- **Content (David, 2026-12-06):** no sexual content in the catalog. The
  English texts were cleaned (PATCHES.md, "Content"); after any upstream
  merge, sweep the English `"en"` strings in `lib/edit`, the non-Japanese
  files in `lib/file` and `lib/help`, and `src` `_()` strings again.
- Licence is the Moria/Angband non-commercial notice plus Hengband's own
  terms for changed copies (asciiverse/COPYING).
- Preview: `sh asciiverse/stage.sh && python3 asciiverse/record-preview.py`
  (needs pyte). Levels are random: keep a take with a fight.
- No Windows: the Windows edition is its own window frontend.

Upstream's own notes for agents follow (in Japanese).

@AGENTS.md
