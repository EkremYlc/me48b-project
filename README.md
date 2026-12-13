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

To be added once the first launch file works.
