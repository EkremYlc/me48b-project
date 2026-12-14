#!/usr/bin/env bash
# Like paralel.sh, but one run after the other, for the shared machine (K-023). From the root of the repository, in tmux:
#   ME48B_WORLD=test_cave bash docs/experiments/sirayla.sh FOLDER "14 15"
# Each run also gets hiz.csv: simulation time and real time every 5 s (their ratio is the RTF).
F="$(cd "$1" && pwd)"; REPO="$(pwd)"
for s in $2; do while IFS='|' read -r name args sim nav exp <&3; do
  name=$(echo $name); [ -n "$name" ] || continue; [ -e "$F/durdu" ] && break 2; out="$F/${name}_$s"; [ -e "$out" ] && continue
  export ME48B_SIM_ARGS="$(echo $sim | sed "s|REPO|$REPO|g")" ME48B_NAV_ARGS="$(echo $nav | sed "s|REPO|$REPO|g")" ME48B_EXPLORE_ARGS="$(echo $exp)"
  ( while sleep 5; do t=$(timeout 4 rostopic echo -n 1 /clock 2>/dev/null | awk '/secs:/ && !/nsecs/ {print $2}'); [ -n "$t" ] && [ -d "$out" ] && echo "$(date +%s),$t" >> "$out/hiz.csv"; done ) & W=$!
  mkdir -p "$F/yakalama/${name}_$s"
  ( until rostopic list 2>/dev/null | grep -q /move_base/global_costmap/costmap; do sleep 2; done; exec python3 docs/experiments/yakala.py "$F/yakalama/${name}_$s" ) > /dev/null 2>&1 & C=$!
  bash me48b_mission/scripts/run_victim_experiment $args "$out" "$s" > "$out.log" 2>&1 < /dev/null
  kill $W $C 2>/dev/null; rmdir "$F/yakalama/${name}_$s" 2>/dev/null
  echo "$(date +%H:%M:%S) finished $name $s"
done 3< "$F/ayarlar.txt"; done; echo "== done"
