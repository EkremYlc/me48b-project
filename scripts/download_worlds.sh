#!/bin/bash
# Downloads the large mine/cave models that are too big for git into me48b_worlds/models/.
# The me48b_worlds package already puts that folder on GAZEBO_MODEL_PATH, so the worlds in
# me48b_worlds/worlds/ find them as model://<name>. The downloaded folders are listed in .gitignore.
#
#   bash scripts/download_worlds.sh            # everything
#   bash scripts/download_worlds.sh mine       # only the mine (engcang/gazebo_maps, large_mine_abandoned)
#   bash scripts/download_worlds.sh cave       # only the cave (LTU-RAI/gazebo_cave_world)
#
# Run it again any time: models that are already there are skipped. Delete a model's folder to fetch it again.
# Sources are pinned to a commit and checked with sha256, so every machine gets the same files.
set -euo pipefail

MODELS="$(cd "$(dirname "$0")/../me48b_worlds/models" && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

# fetch <url> <sha256> <file>
fetch() {
  echo "Downloading $1"
  curl -fL --retry 3 -o "$TMP/$3" "$1"
  echo "$2  $TMP/$3" | sha256sum -c --quiet - || { echo "ERROR: checksum mismatch for $3" >&2; exit 1; }
}

# Large mine: a scan of a real mine (Virginia City), edited by engcang from MBPlanner. BSD-3-Clause.
# https://github.com/engcang/gazebo_maps
get_mine() {
  if [[ -d "$MODELS/lc_mine" && -d "$MODELS/smaze_wall" ]]; then echo "mine: already there"; return; fi
  fetch "https://github.com/engcang/gazebo_maps/raw/6ecf68cf659e122be58fc09c7a2af61b956c3301/large_mine_abandoned.tar.xz" \
        a793524b3736f9257d1699637a7e61fc47a53298a37e743429c71e1aa5212a23 mine.tar.xz
  tar -xJf "$TMP/mine.tar.xz" -C "$TMP"
  rm -rf "$MODELS/lc_mine" "$MODELS/smaze_wall"
  mv "$TMP/large_mine_abandoned/lc_mine" "$TMP/large_mine_abandoned/smaze_wall" "$MODELS/"
  echo "mine: done"
}

# Cave: DARPA SubT tiles and custom models, by LTU-RAI. MIT. https://github.com/LTU-RAI/gazebo_cave_world
# Only the cave mesh and the entrance are taken; their artifacts (survivor, backpack, ...) are not used.
CAVE_MODELS=(cave_world tunnel_entrance)
get_cave() {
  local m have=1
  for m in "${CAVE_MODELS[@]}"; do [[ -d "$MODELS/$m" ]] || have=0; done
  if (( have )); then echo "cave: already there"; return; fi
  fetch "https://codeload.github.com/LTU-RAI/gazebo_cave_world/tar.gz/62ed2f33a65e39486a78aae42b5ab1ddbc954dfb" \
        69a8a281a7029c7324c45089d801e0669397e0236b68c5ba67839e3ceec3ea20 cave.tar.gz
  mkdir "$TMP/cave"
  tar -xzf "$TMP/cave.tar.gz" -C "$TMP/cave" --strip-components=1
  for m in "${CAVE_MODELS[@]}"; do
    rm -rf "${MODELS:?}/$m"
    mv "$TMP/cave/worlds/models/$m" "$MODELS/"
  done
  echo "cave: done"
}

case "${1:-all}" in
  mine) get_mine ;;
  cave) get_cave ;;
  all)  get_mine; get_cave ;;
  *)    echo "usage: $0 [mine|cave|all]" >&2; exit 1 ;;
esac
