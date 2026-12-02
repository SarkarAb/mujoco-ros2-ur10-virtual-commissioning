# 9. Sources and documentation

## Source for this portfolio project

**Bin Masood, Abdullah.** *MuJoCo-to-UR10 Trajectory Transfer and Controller-Level Virtual Commissioning.* Master in Industrial Mechanical Engineering, Free University of Bozen-Bolzano, October 2026. **User-provided thesis PDF** (79 pages); project process based primarily on Chapters 3-5 and Appendix A. This repo does NOT bundle the thesis PDF or author's private experimental scripts.

## Current official setup documentation (verified December 2026)

- Ubuntu/Canonical: WSL2 install Ubuntu 24.04: https://ubuntu.com/wsl/docs/stable/howto/install-ubuntu-wsl2/
- Microsoft: WSL setup: https://learn.microsoft.com/en-us/windows/wsl/install
- Microsoft: WSL development environment: https://learn.microsoft.com/en-us/windows/wsl/setup/environment
- ROS 2: Jazzy deb installation for Ubuntu 24.04: https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html
- Universal Robots: ROS 2 driver installation: https://docs.universal-robots.com/Universal_Robots_ROS2_Documentation/jazzy/doc/ur_robot_driver/ur_robot_driver/doc/installation/installation.html
- Universal Robots: URSim simulation: https://docs.universal-robots.com/Universal_Robots_ROS2_Documentation/jazzy/doc/ur_robot_driver/ur_robot_driver/doc/usage/simulation.html
- Universal Robots: URSim Docker and network: https://docs.universal-robots.com/Universal_Robots_ROS2_Documentation/jazzy/doc/ur_client_library/doc/setup/ursim_docker.html
- Universal Robots: Driver startup: https://docs.universal-robots.com/Universal_Robots_ROS2_Documentation/jazzy/doc/ur_robot_driver/ur_robot_driver/doc/usage/startup.html
- Universal Robots: MoveIt config launch: https://docs.universal-robots.com/Universal_Robots_ROS2_Documentation/jazzy/doc/ur_robot_driver/ur_moveit_config/doc/index.html
- Docker: WSL2 engine integration: https://docs.docker.com/desktop/features/wsl/
- GitHub: managing remotes: https://docs.github.com/en/get-started/git-basics/managing-remote-repositories
- GitHub: SSH credentials: https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent
- GitHub: pushing commits: https://docs.github.com/en/get-started/using-git/pushing-commits-to-a-remote-repository

Current command shapes are drawn from official documentation. Some online tutorials demonstrate **UR5e** or **UR10e**, but the thesis used a legacy **UR10 CB3 with URSim 3.15.8**, so those robot names cannot be substituted without changing the model/experiment. Browser UI port forwarding and container-IP reachability can vary with Docker Desktop and WSL2 versions.
