# 1. Windows -> WSL2 -> Ubuntu 24.04 -> Git

The original thesis ran its robot-controller integration in Ubuntu 24.04 on WSL2, not in a separate native Ubuntu installation. Follow this from **Windows PowerShell** and then **Ubuntu Bash**. Do not paste Bash commands into PowerShell.

## Step A: install Ubuntu 24.04 inside Windows

Open **PowerShell as Administrator**:

```powershell
wsl --status
wsl --list --online
wsl --install -d Ubuntu-24.04
```

Restart Windows if requested. On first Ubuntu launch, set up a Linux user/password. Then confirm:

```powershell
wsl --update
wsl --set-default-version 2
wsl --list --verbose
wsl -d Ubuntu-24.04
```

Look for `Ubuntu-24.04` and VERSION `2`. **If Ubuntu is already installed, do not overwrite it.** If `wsl --install` says distribution already exists, skip installation and use the existing distro.

## Step B: set up the Ubuntu shell

Inside **Ubuntu**:

```bash
cd ~
cat /etc/os-release
uname -a
sudo apt update && sudo apt upgrade -y
sudo apt install -y git curl wget ca-certificates build-essential python3 python3-pip python3-venv python3-pytest
mkdir -p ~/robotics ~/projects
```

Expect the Ubuntu release to identify `24.04` / Noble. Keep active ROS workspaces and Git repos under `/home/<linux-user>/` rather than `/mnt/c/...`, because Linux filesystem performance and permissions are better there. Access the Ubuntu files from Windows Explorer via `\\wsl$` (or `\\wsl.localhost`).

## Step C: configure Git

```bash
git --version
git config --global user.name "Abdullah Bin Masood"
git config --global user.email "abdullahandco29@gmail.com"
git config --global init.defaultBranch main
git config --global core.autocrlf input
git config --global --list
```

The name/email in Git metadata is *public* on published commits. If you prefer your GitHub no-reply address, configure that instead. This is Git metadata; it is separate from authentication.

## Step D: use the repository ZIP

Unzip the supplied GitHub starter into your Windows Downloads folder. Open **Ubuntu** and copy it to Linux home, replacing `<YOUR_WINDOWS_USERNAME>`:

```bash
cp -a "/mnt/c/Users/<YOUR_WINDOWS_USERNAME>/Downloads/mujoco-ros2-ur10-virtual-commissioning" ~/projects/
cd ~/projects/mujoco-ros2-ur10-virtual-commissioning
ls -la
```

If Windows extracted a folder with a slightly different name, use that exact folder name.

## Step E: edit with VS Code (optional)

Install VS Code on Windows and the Microsoft WSL extension. From Ubuntu:

```bash
cd ~/projects/mujoco-ros2-ur10-virtual-commissioning
code .
```

If `code` isn't on PATH, use VS Code -> WSL: Connect to WSL, then open the folder.

## Step F: your first offline test

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
pytest -q
python -m ur10_transfer.cli export-demo --output generated/illustrative_targets.json
python -m ur10_transfer.cli check-demo generated/illustrative_targets.json
python -m ur10_transfer.cli check-goal examples/format_only_joint_goal.json
```

A successful result here validates the **synthetic reference converter only**. It does NOT mean ROS 2 MoveIt 2 or URSim ran successfully.

Official Windows/Ubuntu WSL instructions: https://ubuntu.com/wsl/docs/stable/howto/install-ubuntu-wsl2/ and https://learn.microsoft.com/en-us/windows/wsl/install
