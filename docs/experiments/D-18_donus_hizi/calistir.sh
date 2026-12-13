#!/usr/bin/env bash
# D-18. Run from the root of the repository with a ROS environment:  bash docs/experiments/D-18_donus_hizi/calistir.sh OUT_FOLDER
HERE="$(cd "$(dirname "$0")" && pwd)"; OUT="$1"; mkdir -p "$OUT"; set -m
{ echo "date: $(date '+%Y-%m-%d %H:%M %z')"; echo "machine: $(uname -sm), $(sysctl -n machdep.cpu.brand_string 2>/dev/null)"
  echo "commit: $(git rev-parse --short HEAD) ($(git rev-parse --abbrev-ref HEAD))"; } | tee "$OUT/info.txt"
roslaunch me48b_bringup sim.launch world:="$(rospack find me48b_worlds)/worlds/test_tunnel_dark.world" > "$OUT/sim.log" 2>&1 & SIM=$!
trap 'kill -INT -- -$SIM 2>/dev/null; wait $SIM 2>/dev/null' EXIT
until rostopic list 2>/dev/null | grep -qx /odometry/filtered; do sleep 1; done; sleep 10
( while kill -0 $SIM 2>/dev/null; do ps -Ao pcpu,comm | awk '{n=$2; sub(/.*\//,"",n); if(n ~ /gzserver|python|ekf|controller|robot_state|twist_mux|ros/) {s+=$1; if(n=="gzserver") g+=$1}} END{print strftime("%H:%M:%S"), g, s}' >> "$OUT/cpu.txt" 2>/dev/null || ps -Ao pcpu,comm | grep gzserver >> "$OUT/cpu.txt"; sleep 10; done ) & CPU=$!
python3 "$HERE/donus_hizi.py" "$OUT/donus_hizi.csv" | tee "$OUT/donus_hizi.txt"
kill $CPU 2>/dev/null
echo "== done"
