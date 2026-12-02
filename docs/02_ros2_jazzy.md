# 2. Install ROS 2 Jazzy on Ubuntu 24.04 (WSL2)

Follow the **official ROS 2 Jazzy** installation path rather than installing a newer ROS distribution. Terminal commands below are intended for Ubuntu Bash inside WSL2.

## Check the system

```bash
lsb_release -a
locale
```

Set UTF-8 if needed:

```bash
sudo apt update && sudo apt install -y locales
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LANG=en_US.UTF-8
export LANG=en_US.UTF-8
```

## Enable Universe and the ROS 2 apt source

```bash
sudo apt install -y software-properties-common curl
sudo add-apt-repository universe
sudo apt update
export ROS_APT_SOURCE_VERSION=$(curl -s https://api.github.com/repos/ros-infrastructure/ros-apt-source/releases/latest | grep -F '"tag_name"' | awk -F\" '{print $4}')
echo "ROS apt source release: $ROS_APT_SOURCE_VERSION"
curl -L -o /tmp/ros2-apt-source.deb "https://github.com/ros-infrastructure/ros-apt-source/releases/download/${ROS_APT_SOURCE_VERSION}/ros2-apt-source_${ROS_APT_SOURCE_VERSION}.$(. /etc/os-release && echo ${UBUNTU_CODENAME:-${VERSION_CODENAME}})_all.deb"
sudo dpkg -i /tmp/ros2-apt-source.deb
```

If the `ROS_APT_SOURCE_VERSION` lookup returns an empty value, go to the ROS 2 Jazzy installation documentation and use its current apt-source instructions rather than constructing an invalid URL.

## Install ROS 2, MoveIt 2, and the Universal Robots driver

```bash
sudo apt update
sudo apt install -y ros-jazzy-desktop ros-dev-tools
sudo apt install -y ros-jazzy-moveit ros-jazzy-ur
sudo apt install -y ros-jazzy-ros2controlcli
```

The official Universal Robots documentation recommends the prebuilt `ros-${ROS_DISTRO}-ur` meta-package. If `ros-jazzy-ros2controlcli` is already installed, the last command can be skipped.

## Source environment

```bash
source /opt/ros/jazzy/setup.bash
ros2 --help
ros2 pkg list | grep -E '^(ur_robot_driver|ur_moveit_config|ur_client_library|moveit_ros_move_group)$'
```

Persist ROS setup for **new Ubuntu shells**:

```bash
echo 'source /opt/ros/jazzy/setup.bash' >> ~/.bashrc
```

**Do not source multiple ROS distributions in the same shell.**

## Basic ROS sanity check

Ubuntu Terminal 1:

```bash
source /opt/ros/jazzy/setup.bash
ros2 run demo_nodes_cpp talker
```

Ubuntu Terminal 2:

```bash
source /opt/ros/jazzy/setup.bash
ros2 run demo_nodes_py listener
```

The listener should print received messages. Stop them with Ctrl+C. This only tests ROS communication, not robot planning.

## Optional Python MuJoCo environment

The source workcell script is NOT included in this repository. For independent MuJoCo experiments, create a **separate** Python venv and install MuJoCo there, checking the original source's dependencies/version:

```bash
python3 -m venv ~/robotics/mujoco-venv
source ~/robotics/mujoco-venv/bin/activate
python -m pip install --upgrade pip
python -m pip install mujoco numpy
python -c 'import mujoco; print("MuJoCo version:", mujoco.__version__)'
deactivate
```

A GUI MuJoCo viewer may need WSLg and working graphics drivers. ROS 2 CLI and plan-only logic can be debugged without graphical rendering, depending on original code. **Do not assume the ROS 2 Python interpreter and a venv are automatically interchangeable**; the actual thesis runner may require system Python with its ROS packages or a venv configured to see system site packages.

Official ROS guide: https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html
Official UR driver install guide: https://docs.universal-robots.com/Universal_Robots_ROS2_Documentation/jazzy/doc/ur_robot_driver/ur_robot_driver/doc/installation/installation.html
