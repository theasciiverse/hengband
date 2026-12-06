# Hengband (Asciiverse packaging): ON HOLD for content

Branch `asciiverse` starts at upstream's release tag `3.0.2.7-Beta`
(remote `upstream`, github.com/hengband/hengband, branch `develop`).
Job 10 of rover's 2026-11-16 list, re-issued as job 8 on 2026-12-06.

**Stopped on 2026-12-06 by the content check** (no sex content in the
catalog, asciiverse/CLAUDE.md): Hengband's English texts have it, so it
is kept out of hub and no GitHub repo, tag or release was made. Found:

- `lib/help/raceclas.txt` and the birth screen: the "Sexy" personality
  (female characters only), with its own item, the "Sexy Swimsuit"
  (`lib/edit/BaseitemDefinitions.jsonc`)
- `lib/edit/MonraceDefinitions.jsonc`: Moire, Queen of Rebma ("her sweet
  bare breasts, whose nipples were also bare green"); the Daemonette of
  Slaanesh ("a rather indecent skimpy leather bikini"); Yibb-Tstll
  ("pendulous breasts"); Jasra, "Brand's Mistress"
- `lib/edit/MonsterMessages.jsonc`: "wonders aloud about your sexual
  orientation"; "Lowbrow sex industries are always created first in
  Osaka..."
- `lib/edit/SpellDefinitions.jsonc`: "Succubus's Kiss"
- `lib/file/books/book-003_en.txt`: "...some whore he picked up in town"
- `lib/file/w_low.txt`: "Lolita" among the random weapon names;
  `lib/file/silly.txt`: "Sex Beast", "Libido";
  `lib/file/rumors.txt`: "No animal is interested in sex if it is
  mortally scared", "Flora's sexy boots..."

FroxComposband (already in the catalog) carries several of the same
lines (Sexy personality and swimsuit, the two monster lines, Lolita,
Sex Beast), inherited from Hengband.

If David decides on a content cleanup instead (cut whole entries, see
the memory note on content cleanups), carry on from here:

## Where it stands

- Our changes so far, one commit each (PATCHES.md):
  1. player files in `$XDG_STATE_HOME/hengband` (else
     `~/.local/state/hengband`): `apex` (scores), `bone`, `data` (the
     counts file), `save`, `user` (settings, dumps); no `~/.angband`
     (`src/main/angband-initializer.cpp`, `src/system/h-config.h`)
  2. the `lib` folder is found beside the running program
     (`/proc/self/exe`, `_NSGetExecutablePath`) (`src/main.cpp`)
  3. `asciiverse/build.sh`: English, curses only, `--disable-net`
     (no libcurl, no score server, no error reports), static in Alpine
- Next: stage.sh, nfpm.yaml and release.yml from theasciiverse/
  froxcomposband (no Windows: Hengband's Windows edition is its own
  Win32 window frontend; the curses one is POSIX only), drop upstream's
  two scheduled workflows (`check-rng-evaluation-order.yml`,
  `cleanup-ccache-caches.yml`), README, COPYING (the Moria/Angband
  notice plus Hengband's own terms for changed copies in
  `lib/help/jlicense.txt`: keep every notice, state the changes, never
  send scores to its server), preview, catalog drafts.
- Tags would be `v3.0.2.7-Beta-av.N`; repo theasciiverse/hengband,
  created private.

Upstream's own notes for agents follow (in Japanese).

@AGENTS.md
