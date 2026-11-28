#!/bin/sh
# Git smudge filter for Ableton Live files (.als, .alc, .adg, .adv).
# Reads the plain XML that clean.sh stored and writes a gzip file for Live,
# with ~ replaced by this checkout's home folder where it starts a path:
#   Value="~/        ->  Value="$HOME/
#   userfolder:~/    ->  userfolder:$HOME/
# gzip -n leaves the name and time out of the header, so the output depends
# only on the XML and $HOME.
set -eu

home=${HOME%/}
[ -n "$home" ] || { echo "ableton smudge: HOME is empty or /" >&2; exit 1; }

# Escape the characters that are special in a sed replacement.
rep=$(printf '%s\n' "$home" | sed 's/[\&/]/\\&/g')

LC_ALL=C sed \
  -e "s/Value=\"~\//Value=\"$rep\//g" \
  -e "s/userfolder:~\//userfolder:$rep\//g" | /usr/bin/gzip -cn
