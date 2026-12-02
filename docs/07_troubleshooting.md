# 7. Troubleshooting: Windows, WSL, ROS 2, Docker URSim, MoveIt 2

| Symptom | Likely layer | First checks |
|---|---|---|
| `wsl` unavailable | Windows | Run PowerShell Admin, update Windows/WSL, enable virtualization, reboot |
| Ubuntu is 22.04/26.04 | OS version | Thesis stack uses Ubuntu **24.04** for Jazzy; install dedicated Ubuntu-24.04 distro, don't upgrade blindly |
| `ros2: command not found` | ROS shell | `source /opt/ros/jazzy/setup.bash`; inspect `echo $ROS_DISTRO` |
| `No package ur_robot_driver` | ROS package | `sudo apt install ros-jazzy-ur`; `ros2 pkg list | grep ur_robot_driver` |
| Docker command cannot connect | WSL integration | Docker Desktop engine running; Settings -> Resources -> WSL Integration enabled; `docker info` |
| Browser shows URSim but ROS cannot connect | Container networking | `docker ps`, `docker network inspect ursim_net`, `nc -vz 192.168.56.101 30002`; Docker Desktop container network may be hidden behind its VM/NAT |
| URSim launches wrong model | URSim options | Use `-m ur10 -v 3.15.8`, not UR10e/ur5e examples |
| No `/joint_states` | UR driver | `ros2 control list_controllers`, `robot_ip`, controller ports and URSim reachable |
| MoveIt service missing | MoveIt launch | Run `ur_moveit_config ur_moveit.launch.py ur_type:=ur10` after driver is active |
| Cartesian path fraction < 1 | Kinematic planning | Check tool pose, transformed coordinates, start state, collision geometry, joint solutions; historical initial Cartesian home fraction was 0.547 |
| Home path not reachable straight-line | Planning assumption | Use the original **joint-space** home transition, not forced Cartesian path |
| Goal unavailable | Controller/action | Verify passthrough controller active; `ros2 action info /passthrough_trajectory_controller/follow_joint_trajectory` |
| `robot_program_running=false` | External Control | Inspect PolyScope External Control program and resend service; do not fix by changing target geometry |
| Invalid trajectory timestamps | Export/trajectory | Check strictly increasing times and six finite joint values per point |
| Execution returns error | URSim controller | Save exact controller error, inspect controller state, program and point validity; never label as PASS without code 0 |
| MuJoCo viewer crashes | Graphics/WSLg | Test non-GUI mode if possible; update WSL graphics or WSLg; make sure WSL can run GUI apps |
| `pip install` externally managed error | Ubuntu Python | Use a venv for standalone Python demo; avoid overwriting system ROS Python dependencies |
| GitHub push denied | Git auth | `gh auth status`, check remote URL, repository permissions and login; never paste secret into public docs |

## WSL + Docker networking clarification

The official Universal Robots Docker guide uses a Docker network `ursim_net` with container IP `192.168.56.101`. This **assumes the ROS driver can reach that Docker network**. On a PC with Docker Desktop, the engine and containers may live in a separate WSL/VM context. Test the actual TCP connection **from the Ubuntu shell** before interpreting driver failures as robotics bugs. The GUI may work via a forwarded host port while controller port 30002 remains inaccessible.

Possible fixes depend on Docker Desktop version and configuration: check WSL integration, inspect published controller ports, ensure the driver uses an actually reachable controller endpoint, or use a properly configured Linux Docker Engine inside the same Ubuntu WSL distribution. Avoid running two conflicting Docker engines at once.

## Source fidelity vs controller compatibility

Before changing screw positions to get a plan to pass, independently verify Eq. 3.7 frame conversion and inverse. Before changing timing to get controller acceptance, verify strict `time_from_start` monotonicity and active External Control. This diagnostic hierarchy was central to the original thesis.
