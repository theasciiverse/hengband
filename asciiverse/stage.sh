#!/bin/sh
# Lays out the av archive in stage/: the program with the lib folder it
# reads its data from beside it, the readme, PATCHES.md and the licence.
# Run after asciiverse/build.sh, from the repository root.
set -eu
rm -rf stage && mkdir -p stage/lib
cp hengband stage/hengband
for d in edit file help pref; do
  tar -C lib --exclude='Makefile*' --exclude=delete.me -cf - "$d" | tar -C stage/lib -xf -
done
cp asciiverse/README.md PATCHES.md asciiverse/COPYING THIRD-PARTY-NOTICES.txt stage/
