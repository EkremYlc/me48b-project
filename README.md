# ME48B Term Project: Autonomous Search Robot for Underground Mines

A simulated ground robot that enters an underground mine after an accident, explores it without
a prior map or GPS, builds a map, finds victims and reports their locations.

- ROS Noetic, Gazebo 11 (Classic), Ubuntu 20.04, Python 3.8
- Robot: Clearpath Husky (simulated)

## Repository layout

This repository is the `src/` folder of a catkin workspace.

| Package | Contents |
|---|---|
| `me48b_bringup` | Launch files that start the world, the robot and its sensors |
| `me48b_navigation` | SLAM, localization (EKF), navigation and exploration settings |
| `me48b_mission` | Our own nodes: mission state machine, victim localization |
| `me48b_worlds` | Gazebo worlds and models (mine, debris, victims) |
| `docs/` | Report, figures, notes |

## Setup

Machine setup (ROS, Gazebo and all dependencies) will be added as a script in `scripts/`.
Until then:

```bash
mkdir -p ~/catkin_ws && cd ~/catkin_ws
git clone https://github.com/EkremYlc/me48b-project src
rosdep install --from-paths src --ignore-src -y
catkin_make
source devel/setup.bash
```

## Quick start

To be added once the first launch file works.
