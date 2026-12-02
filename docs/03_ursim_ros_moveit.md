# 3. Docker URSim 3.15.8 -> UR10 ROS 2 driver -> MoveIt 2

**Simulation ONLY.** The original thesis used **UR10 with CB3 URSim 3.15.8**, not an e-Series UR10e. Installing the wrong robot/software generation may invalidate the comparison.

## Step A: Docker for WSL2

1. Install Docker Desktop for Windows from Docker's official website.
2. In Docker Desktop Settings -> General, enable **Use the WSL 2 based engine** if supported.
3. Settings -> Resources -> **WSL Integration**: enable Ubuntu-24.04 and apply.
4. Open Ubuntu Bash and check:

```bash
docker --version
docker info
docker ps
```

If `docker info` cannot reach the engine, fix Docker Desktop integration first. **Network caveat:** the simulator container's `192.168.56.101` address must be reachable *from the ROS driver process inside your Ubuntu distro*. Docker Desktop may put the container behind a separate Linux VM or NAT. The official same-Linux-host example cannot always be copied unchanged onto WSL2. If the connectivity probe below fails, solve the Docker/WSL networking topology before starting the driver; don't assume `localhost:6080` proves that port 30002 is reachable.

## Step B: launch the actual UR10 / CB3 simulator

Ubuntu Terminal 1:

```bash
source /opt/ros/jazzy/setup.bash
ros2 run ur_client_library start_ursim.sh -m ur10 -v 3.15.8
```

This is the official launcher command form, with the **original UR10 model and the historical URSim 3.15.8 version documented in the thesis**. Let it run. First launch may take time while image layers are downloaded.

The launcher prints a URL for the PolyScope GUI (CB3 commonly offers `http://192.168.56.101:6080/vnc.html` from the Docker host). If using Docker Desktop and Windows browser, loopback-published ports may instead work at `http://127.0.0.1:6080/vnc.html` when published; use the address reported by the launcher and check Docker's port mapping.

### Confirm container and network

In a **new Ubuntu terminal**:

```bash
docker ps
docker network inspect ursim_net
# On a reachable same-network setup:
nc -vz 192.168.56.101 30002
```

If `nc` is missing: `sudo apt install -y netcat-openbsd`.

The driver needs the controller network endpoint, **not the web UI**. For a Docker Desktop networking failure, consult the troubleshooting document. Running Docker Engine and ROS 2 inside the *same Ubuntu WSL distribution* is one possible advanced alternative to ensure container-IP routing, but do not attempt it blindly alongside Docker Desktop.

## Step C: launch the Universal Robots driver

Ubuntu Terminal 2:

```bash
source /opt/ros/jazzy/setup.bash
ros2 launch ur_robot_driver ur_control.launch.py \
  ur_type:=ur10 robot_ip:=192.168.56.101 \
  initial_joint_controller:=passthrough_trajectory_controller \
  launch_rviz:=false
```

The launch file and allowed `ur10` type are in the official driver docs. The passthrough controller was the actual thesis execution endpoint. Keep this terminal running.

## Step D: launch MoveIt 2

Ubuntu Terminal 3, after the driver is responsive:

```bash
source /opt/ros/jazzy/setup.bash
ros2 launch ur_moveit_config ur_moveit.launch.py ur_type:=ur10 launch_rviz:=true
```

If WSL graphics/RViz are unstable, test `launch_rviz:=false` for the planning service and debug WSLg separately. Make sure the MoveIt planning scene (including workcell collision objects) matches the original thesis runner before applying the original task.

## Step E: verify the stack before any trajectory execution

Ubuntu Terminal 4:

```bash
source /opt/ros/jazzy/setup.bash
ros2 topic list | grep joint_states
ros2 topic echo /joint_states --once
ros2 control list_controllers
ros2 service list | grep compute_cartesian_path
ros2 action info /passthrough_trajectory_controller/follow_joint_trajectory
ros2 topic echo /io_and_status_controller/robot_program_running --once
```

**Expected checks:** joint states arrive; passthrough controller exists and is active; MoveIt exposes Cartesian path planning; the FollowJointTrajectory action is available; External Control is running in URSim before execution.

In the original thesis run, the runner detected inactive External Control and invoked the **resend** service, after which the program became active. You can inspect the service and its type without changing state:

```bash
ros2 service type /io_and_status_controller/resend_robot_program
ros2 service list | grep io_and_status
```

Then use the actual URCap/PolyScope External Control program according to Universal Robots setup documentation. Do not blindly call a service with an assumed request type.

## Step F: original thesis plan-only and execute modes

Only after you have the **original** `new1.py`, `ur10_postprocessor.py` and `new1_complete_mujoco_motion.py` safely restored from your archive:

```bash
mkdir -p thesis_logs
source /opt/ros/jazzy/setup.bash
python3 new1_complete_mujoco_motion.py \
  --plan-only --screws 18 2>&1 | tee thesis_logs/new1_plan_18.log
```

Review all 18 screw positions, 131 segments, 129 operational Cartesian fractions, the two home transitions, joint order and strict time ordering. Only if the actual **URSim** endpoint is active and the plan succeeds, use the historical simulation command:

```bash
python3 new1_complete_mujoco_motion.py \
  --execute --screws 18 2>&1 | tee thesis_logs/new1_final_18_execution.log
```

**Do not run `--execute` against a real UR10.** Physical transfer requires a separate commissioning process involving calibration, payload, collision geometry, I/O, torque process and formal robot-cell safety validation.

## Key differences versus generic online tutorials

- `ur_type:=ur10` (legacy UR10), not `ur10e` or `ur5e`.
- `-v 3.15.8` for thesis reproduction, not latest e-Series or PolyScope X.
- `initial_joint_controller:=passthrough_trajectory_controller` for the thesis controller path.
- `FollowJointTrajectory` goal contains the *complete* validated process, not 18 separate trial goals.
- The GUI browser provides operator access; **it is not the trajectory transfer path**.

Official documentation:
- https://docs.universal-robots.com/Universal_Robots_ROS2_Documentation/jazzy/doc/ur_robot_driver/ur_robot_driver/doc/usage/simulation.html
- https://docs.universal-robots.com/Universal_Robots_ROS2_Documentation/jazzy/doc/ur_client_library/doc/setup/ursim_docker.html
- https://docs.universal-robots.com/Universal_Robots_ROS2_Documentation/jazzy/doc/ur_robot_driver/ur_moveit_config/doc/index.html

## Optional: create a ROS 2 trajectory *message* without sending motion

Once you have ROS 2 Jazzy sourced, this project's reference helper can construct a `control_msgs/action/FollowJointTrajectory` goal in memory from the **stationary format-only example**:

```bash
source /opt/ros/jazzy/setup.bash
cd ~/projects/mujoco-ros2-ur10-virtual-commissioning
python3 scripts/ros2_goal_message_preview.py examples/format_only_joint_goal.json
```

Expected output: two stationary points, a final timestamp of 1.01 s, and the explicit message **NO action was sent**. This only tests the ROS **message schema**. It does not convert MuJoCo movements into joint-space plans. For the actual 897-point trajectory, you still need the original MoveIt runner and original MuJoCo task scripts.
