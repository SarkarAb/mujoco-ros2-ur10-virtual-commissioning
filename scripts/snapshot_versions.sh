#!/usr/bin/env bash
set -euo pipefail
# Safe diagnostics: does not access robot or send trajectories.
mkdir -p local_private
out="local_private/environment_versions_$(date +%Y%m%d_%H%M%S).txt"
{
  echo "Collected at $(date --iso-8601=seconds)"
  echo '-- OS --'; cat /etc/os-release
  echo '-- kernel --'; uname -a
  echo '-- WSL --'; grep -i microsoft /proc/version || true
  echo '-- Python --'; python3 --version
  echo '-- Git --'; git --version
  echo '-- Docker --'; docker --version || true
  echo '-- ROS --'; printenv ROS_DISTRO || true
  echo '-- ROS packages --'; dpkg-query -W 'ros-jazzy-*' 2>/dev/null | grep -E 'ros-jazzy-(ur|moveit|ros-base|desktop)' | head -40 || true
  echo '-- MuJoCo --'; python3 -m pip show mujoco 2>/dev/null | grep -E '^(Name|Version):' || true
} > "$out"
echo "Saved $out (private by default). Review before publishing."
