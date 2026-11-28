#!/bin/sh
# Git clean filter for Ableton Live files (.als, .alc, .adg, .adv).
# Reads Live's gzip file (or plain XML) on stdin and writes plain XML on
# stdout with the home folder replaced by ~ where it starts a path:
#   Value="$HOME/        ->  Value="~/
#   userfolder:$HOME/    ->  userfolder:~/
# The home folder is read from $HOME when the filter runs.
set -eu

home=${HOME%/}
[ -n "$home" ] || { echo "ableton clean: HOME is empty or /" >&2; exit 1; }

# Escape the characters that are special in a sed basic regular expression.
pat=$(printf '%s\n' "$home" | sed 's/[][\.*^$/]/\\&/g')

/usr/bin/gzip -dcf | LC_ALL=C sed \
  -e "s/Value=\"$pat\//Value=\"~\//g" \
  -e "s/userfolder:$pat\//userfolder:~\//g"
