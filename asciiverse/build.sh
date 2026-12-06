#!/bin/sh
# Builds Hengband's English edition with its curses (GCU) frontend only:
# no X11, no Japanese, no networking (no libcurl, no score server, no
# error reports), no sound or music. Linux: run inside alpine:3.22 for a
# fully static binary (musl, static ncursesw); macOS: run on a runner of
# the target architecture, linking the system's ncurses. Elsewhere it
# links the host's ncursesw.
#   docker run --rm -v "$PWD":/src -w /src alpine:3.22 sh asciiverse/build.sh
# Leaves the program as ./hengband in the repository root. It reads its
# data from the lib folder beside it and keeps the player's files in
# $XDG_STATE_HOME/hengband (PATCHES.md).
#
# It is a big build (over a thousand C++ files at about 1 GB of objects);
# JOBS sets make's parallel jobs (default: the number of processors).
set -eu
# configure's curses checks may run a program that starts curses, which
# needs a terminal type; CI and containers have none
export TERM="${TERM:-xterm}"
if [ -f /etc/alpine-release ]; then
  apk add --no-cache build-base autoconf automake pkgconf ncurses-dev ncurses-static >/dev/null
  ldflags="-static"
else
  ldflags=""
fi
./bootstrap >/dev/null 2>&1
./configure --disable-japanese --disable-net --disable-worldscore --without-x \
  --disable-pch --disable-assert \
  CXXFLAGS="${CXXFLAGS:--O2}" LDFLAGS="$ldflags" >/dev/null
grep -q '#define USE_GCU 1' src/autoconf.h || { echo "curses frontend not found" >&2; exit 1; }
grep -q '#define JP 1' src/autoconf.h && { echo "Japanese build selected" >&2; exit 1; }
make clean >/dev/null 2>&1 || true
make -C src -j"${JOBS:-$(getconf _NPROCESSORS_ONLN)}" hengband >/dev/null
cp src/hengband hengband
strip hengband
