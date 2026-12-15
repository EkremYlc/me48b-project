#!/usr/bin/env bash
# Runs navigation experiments side by side (Mac only; from the root of the repository, with a ROS environment):
#   bash docs/experiments/paralel.sh FOLDER "21 22 23"
# FOLDER/ayarlar.txt has one variant per line:  name | arguments of run_victim_experiment | arguments of sim.launch | of move_base.launch | of exploration.launch
# Results: FOLDER/NAME_SEED/. At most 2 at once; stops everything when less than 30 % of the cpu or 25 % of the memory
# stays free for ~45 s. Writes FOLDER/kaynak.csv.
export F="$(cd "$1" && pwd)" ME48B_PARALLEL=1; SEEDS="$2"
export REPO="$(pwd)"
mine() { ps -Ao pid=,command= -E | grep "ROS_MASTER_URI=http://127.0.0.1:$1 " | grep ros_noetic | grep -v -e grep -e run_victim -e paralel.sh | awk '{print $1}'; }
one() {     # name seed port
  [ -e "$F/durdu" ] && return
  IFS='|' read -r _ args sim nav exp < <(grep "^$1 *|" "$F/ayarlar.txt")
  export ROS_MASTER_URI=http://127.0.0.1:$3 GAZEBO_MASTER_URI=http://127.0.0.1:$(($3+1)) ME48B_SIM_ARGS="$(echo $sim | sed "s|REPO|$REPO|g")" ME48B_EXPLORE_ARGS="$(echo $exp)" ME48B_NAV_ARGS="$(echo $nav | sed "s|REPO|$REPO|g")"
  mkdir -p "$F/yakalama/$1_$2"      # costmaps and plans whenever move_base gets stuck
  ( until rostopic list 2>/dev/null | grep -q /move_base/global_costmap/costmap; do sleep 2; done; exec python3 docs/experiments/yakala.py "$F/yakalama/$1_$2" ) > /dev/null 2>&1 & C=$!
  bash me48b_mission/scripts/run_victim_experiment $args "$F/$1_$2" "$2" > "$F/$1_$2.log" 2>&1
  kill $C 2>/dev/null; rmdir "$F/yakalama/$1_$2" 2>/dev/null
  for p in $(mine "$3"); do kill -KILL "$p" 2>/dev/null; done
  echo "$(date +%H:%M:%S) finished $1 $2"
}
export -f one mine
( low=0; echo "time,idle_cpu,free_memory,simulations" > "$F/kaynak.csv"
  while sleep 10; do
    c=$(top -l 2 -n 0 -s 5 | awk '/CPU usage/ {v=$7} END {sub("%","",v); print int(v)}')
    f=$(memory_pressure | awk '/free percentage/ {gsub("%","",$NF); print $NF}')
    echo "$(date +%H:%M:%S),$c,$f,$(pgrep -f gzserver.real | wc -l | tr -d ' ')" >> "$F/kaynak.csv"
    if [ "$c" -lt 30 ] || [ "$f" -lt 25 ]; then low=$((low+1)); else low=0; fi
    if [ $low -ge 3 ]; then touch "$F/durdu"; echo "STOPPED: idle cpu $c%, free memory $f%"; pkill -INT -f "run_victim_experiment.*$F"; break; fi
  done ) & WATCH=$!
p=${ILK_PORT:-11700}; for s in $SEEDS; do while IFS='|' read -r name _; do [ -n "$name" ] && echo "$name $s $p"; p=$((p+2)); done < "$F/ayarlar.txt"; done |
  xargs -P ${AYNI_ANDA:-2} -L 1 bash -c 'one "$@"' _
kill $WATCH 2>/dev/null; echo "== done"
