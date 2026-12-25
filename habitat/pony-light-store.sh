#!/bin/sh
# BusyBox SD sink. Only the dedicated ring is writable through this helper.
set -eu
umask 077
case "${1:-}" in ''|*[!0-9]*) exit 2;; esac
[ "${#1}" -le 9 ] || exit 2
sd=/tmp/sdcard
grep -q " $sd " /proc/mounts || { echo 'SD not mounted' >&2; exit 3; }
d=$sd/pony-light
[ ! -L "$d" ] && [ -f "$d/ENABLED" ] || exit 4
dest=$d/$(( $1 / 2 % 1024 )).json
tmp=$(mktemp "$d/.sample.XXXXXX")
trap 'rm -f "$tmp"' EXIT
head -c 65537 > "$tmp"
n=$(wc -c < "$tmp")
[ "$n" -gt 0 ] && [ "$n" -le 65536 ] || exit 5
grep -q '"schema":"pony.light.1"' "$tmp" || exit 6
mv -f "$tmp" "$dest"
