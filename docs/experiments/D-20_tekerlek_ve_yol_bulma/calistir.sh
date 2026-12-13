#!/usr/bin/env bash
# D-20: both robot models, placements 1 to 5, at most 2 runs at once, stops when less than 30 % cpu stays idle. Mac only.
#   bash docs/experiments/D-20_tekerlek_ve_yol_bulma/calistir.sh        (ROS environment, root of the repository)
export HERE="$(cd "$(dirname "$0")" && pwd)" ME48B_PARALLEL=1
NEW="husky_xacro:=$(dirname "$HERE")/D-18_donus_hizi/tekerlek/husky_yanakaygan.urdf.xacro wheel_multiplier:=1.2"
export NEW
mine() { ps -Ao pid=,command= -E | grep "ROS_MASTER_URI=http://127.0.0.1:$1\b" | grep -v -e grep -e calistir.sh -e "kos()" | awk '{print $1}'; }
one() {     # model placement port
  [ -e "$HERE/durdu" ] && return
  export ROS_MASTER_URI=http://127.0.0.1:$3 GAZEBO_MASTER_URI=http://127.0.0.1:$(($3+1))
  if [ "$1" = yeni ]; then export ME48B_SIM_ARGS="$NEW"; fi
  bash me48b_mission/scripts/run_victim_experiment --navigate-unfiltered --low-laser --slam --round-trip "$HERE/$1_$2" "$2" > "$HERE/$1_$2.log" 2>&1
  for p in $(mine "$3" | grep -v "^$$\$"); do [ "$p" != "$BASHPID" ] && ps -o command= -p "$p" | grep -q ros_noetic && kill -KILL "$p" 2>/dev/null; done
  echo "$(date +%H:%M:%S) finished $1 $2"
}
export -f one mine
( low=0; echo "time,idle_cpu,free_memory,simulations" > "$HERE/kaynak.csv"      # stops everything if the computer is strained
  while sleep 10; do
    c=$(top -l 2 -n 0 -s 5 | awk '/CPU usage/ {v=$7} END {sub("%","",v); print int(v)}')
    f=$(memory_pressure | awk '/free percentage/ {gsub("%","",$NF); print $NF}')
    echo "$(date +%H:%M:%S),$c,$f,$(pgrep -f gzserver.real | wc -l | tr -d ' ')" >> "$HERE/kaynak.csv"
    if [ "$c" -lt 30 ] || [ "$f" -lt 25 ]; then low=$((low+1)); else low=0; fi
    if [ $low -ge 3 ]; then touch "$HERE/durdu"; echo "STOPPED: idle cpu $c%, free memory $f%"; pkill -INT -f "run_victim_experiment.*$HERE"; break; fi
  done ) & WATCH=$!
p=11600; for s in 2 1 3 4 5; do for m in yeni eski; do echo "$m $s $p"; p=$((p+2)); done; done | xargs -P 2 -L 1 bash -c 'one "$@"' _
kill $WATCH 2>/dev/null; echo "== done"
