#!/usr/bin/env bash
# D-19: how many full simulations (camera, tag detection, SLAM, move_base) run at once on this computer?
# Adds one at a time and closes everything as soon as the computer is strained.
#   bash docs/experiments/D-19_paralel/yuk_testi.sh OUT.csv [MOST]        (ROS environment, root of the repository)
HERE="$(cd "$(dirname "$0")" && pwd)"; OUT="$1"; MOST="${2:-6}"; LOG="${TMPDIR:-/tmp}/me48b_yuk"; mkdir -p "$LOG"; set -m; JOBS=""
# roslaunch needs up to ~20 s to close its nodes; killed earlier, it leaves Gazebo running (happened in the first run)
finish() { for j in $JOBS; do kill -INT -- -$j 2>/dev/null; done; for _ in $(seq 60); do kill -0 $JOBS 2>/dev/null || break; sleep 1; done
  pgrep -fl gzserver.real && echo "WARNING: simulations are still running"; }
trap finish EXIT; trap 'exit 1' INT TERM
free_memory() { memory_pressure | awk '/free percentage/ {gsub("%","",$NF); print $NF}'; }
idle_cpu() { top -l 2 -n 0 -s 5 | awk '/CPU usage/ {v=$7} END {sub("%","",v); print int(v)}'; }
slowed() { pmset -g therm | awk '/CPU_Speed_Limit/ {if ($3 < 100) print "yes"}'; }
strained() { f=$(free_memory); c=$(idle_cpu); h=$(slowed); REASON=""
  [ "$f" -lt 30 ] && REASON="free memory $f%"; [ "$c" -lt 30 ] && REASON="$REASON idle cpu $c%"; [ -n "$h" ] && REASON="$REASON hot"; [ -n "$REASON" ]; }
world="$(rospack find me48b_worlds)/worlds/test_tunnel_dark.world"
echo "simulations,lowest_rtf,mean_rtf,lowest_camera_hz,cpu_of_simulations,memory_of_simulations_mb,mac_idle_cpu,mac_free_memory" > "$OUT"
for n in $(seq 1 "$MOST"); do
  if strained; then echo "stopped before $n: $REASON"; break; fi
  export ROS_MASTER_URI=http://127.0.0.1:$((11500+2*n)) GAZEBO_MASTER_URI=http://127.0.0.1:$((11501+2*n))
  roslaunch me48b_bringup sim.launch world:="$world" low_laser:=true > "$LOG/sim$n.log" 2>&1 & JOBS="$JOBS $!"
  for _ in $(seq 60); do rostopic list 2>/dev/null | grep -qx /odometry/filtered && break; sleep 1; done; sleep 5
  roslaunch me48b_navigation slam.launch > "$LOG/slam$n.log" 2>&1 & JOBS="$JOBS $!"
  roslaunch me48b_navigation move_base.launch turn_filter:=false > "$LOG/nav$n.log" 2>&1 & JOBS="$JOBS $!"
  roslaunch me48b_mission victim_detection.launch target_frame:=map output_file:="$LOG/found$n.csv" > "$LOG/det$n.log" 2>&1 & JOBS="$JOBS $!"
  rostopic pub -r 10 /cmd_vel geometry_msgs/Twist '{angular: {z: 0.6}}' > /dev/null 2>&1 & JOBS="$JOBS $!"     # so that SLAM has work
  sleep 25
  ports=""; for k in $(seq 1 "$n"); do ports="$ports $((11500+2*k))"; done
  python3 "$HERE/hiz_olc.py" $ports > "$LOG/speed.txt" & M=$!
  c=$(idle_cpu); f=$(free_memory)
  use=$(ps -Ao pcpu,rss,command | awk '/ros_noetic/ && !/awk/ {c+=$1; m+=$2} END {printf "%.0f,%.0f", c, m/1024}')
  wait $M
  echo "$n,$(cat "$LOG/speed.txt"),$use,$c,$f" | tee -a "$OUT"
  awk -F, '{exit !($1 < 0.9)}' "$LOG/speed.txt" && { echo "stopped at $n: the simulation is slower than real time"; break; }
  if strained; then echo "stopped at $n: $REASON"; break; fi
done
echo "== done"
