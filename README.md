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
| `docs/` | Plan, decisions, VM guide, experiments and their raw results |
| `report/` | IEEE report (`main.tex`) and its figures |
| `presentation/` | Final slides |
| `scripts/` | Setup script (VM or any Ubuntu 20.04 machine), download script for the candidate worlds |

## Setup

The team works on a shared Google Cloud VM (`me48b-sim`). How to connect, the one-time setup for each
teammate and the daily start/stop commands are in [docs/vm.md](docs/vm.md) (Turkish).

On any Ubuntu 20.04 machine (the VM, WSL2 or a local install), clone the repository as the `src/` folder
of a catkin workspace and run the setup script. It installs ROS Noetic, Gazebo 11 and every package the
project uses, then builds the workspace. Running it again is safe.

```bash
mkdir -p ~/catkin_ws
git clone https://github.com/EkremYlc/me48b-project ~/catkin_ws/src   # private repo: use `gh repo clone` on the VM
bash ~/catkin_ws/src/scripts/setup_vm.sh
```

Team rules (Git workflow, cloud credit, sourcing theory) are in [CLAUDE.md](CLAUDE.md), the task list
is in [TODO.md](TODO.md), the project plan (methods, sources, risks) is in [docs/plan.md](docs/plan.md)
and every decision with the options considered is in [docs/decisions.md](docs/decisions.md).

## Quick start

After the setup script, one command runs the whole mission: Gazebo (without a window), the robot, SLAM,
navigation, victim detection and our exploration program. The robot explores the mine, returns to the
entrance and writes a report.

```bash
source ~/catkin_ws/devel/setup.bash
roslaunch me48b_mission mission.launch seed:=124 rviz:=true
```

| Argument | Default | Meaning |
|---|---|---|
| `seed` | 1 | where the five victims are placed (0 = no victims) |
| `world` | `mine` | `mine`, `test_tunnel` or `test_cave` |
| `time_limit` | 2400 | seconds of simulation time before the robot turns back |
| `results` | `~/me48b_results/mission` | folder for the report, the map and the victim photos |
| `rviz`, `gui` | false | open RViz / the Gazebo window (slow without a GPU) |

A mission takes about 2000 s of simulation time. The experiments and their raw results are in
[docs/experiments/](docs/experiments/README.md); the report is in [report/](report/) and the slides in
[presentation/](presentation/).

## Results

Final evaluation on 20 victim placements the robot had never been tested on (D-48, decision K-037):
20 of 20 missions ended at the entrance, 100 of 100 victims were found, the mean position error was
0.11 m and the robot never touched a victim.

Video of one full mission (placement 124): [Google Drive folder](https://drive.google.com/drive/folders/168X8H_6BCNLsMfZwUw76MTtgGABJGN8_), as a short version (25x speed, 79 s)
and in full length (33 min).
