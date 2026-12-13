P=$1; D=$2; export ROS_PACKAGE_PATH=$P:$ROS_PACKAGE_PATH ROS_MASTER_URI=http://127.0.0.1:11399 ROS_IP=127.0.0.1 PYTHONDONTWRITEBYTECODE=1 ROS_LOG_DIR=$D/log HOME=$D/home; mkdir -p $HOME
python $D/rl.py me48b_mission victim_detection.launch > $D/launch.log 2>&1 & L=$!
sleep 8; rosnode list
perl -e "alarm 50; exec @ARGV" python $D/fake_camera.py $P
timeout_() { perl -e "alarm shift; exec @ARGV" "$@"; }; timeout_ 10 rostopic echo -n1 /victims | grep -E "ns:|id:|frame_id|text|  x:|  y:|  z:" | head -14
python $D/fake_gazebo.py & G=$!; sleep 2
rosrun me48b_mission place_victims --seed 1
kill $G; kill -INT $L; wait $L
echo "--- found"; cat $HOME/me48b_results/victims_found.csv; echo "--- truth file"; cat $HOME/me48b_results/victims_truth.csv
echo "--- launch log"; grep -E "victim|ERROR|WARN|Traceback|died|Error" $D/launch.log | cut -c1-220 | sort | uniq -c | head -20
