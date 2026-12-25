#!/bin/bash
set -euo pipefail
sd=$(realpath -e "${1:?Pass the mounted blank microSD directory}")
mountpoint -q "$sd"
[[ $(findmnt -n -o FSTYPE -T "$sd") == vfat ]]
dev=$(findmnt -n -o SOURCE -T "$sd")
[[ $(lsblk -no TYPE "$dev") == part ]]
[[ -z $(find "$sd" -mindepth 1 -maxdepth 1 -print -quit) ]] || { echo "Use an empty card. Existing files preserved."; exit 1; }
mkdir "$sd/pony-light"
touch "$sd/pony-light/ENABLED"
sync -f "$sd"
test -f "$sd/pony-light/ENABLED"
echo "Habitat storage marker created on $dev. Eject before removal."
