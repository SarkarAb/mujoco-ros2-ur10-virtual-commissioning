# 6. Publish this portfolio on GitHub (first-time beginner steps)

These steps create a new public repository on **your own** GitHub account. They do not automatically publish anything until *you* run Git commands with your account credentials.

## Step A: examine content before publishing

- Read `docs/08_publication_checklist.md` and ensure your industrial partner/university permits release of the materials you intend to share.
- This public-review package intentionally excludes original industrial scripts, source videos and raw logs; preview screenshots are included and still require permission review.
- Run a search for secrets/personal identifiers: `grep -RniE '(password|token|secret|private.key|api.key)' --exclude-dir=.git .` and manually review matches.
- Do not upload unpublished thesis PDF, proprietary robot model CAD, passwords, identifying screenshots, or confidential industrial coordinates without explicit permission.

## Step B: Create a GitHub account and empty repository

1. Visit https://github.com/ and sign in.
2. Click **+** -> **New repository**.
3. Repository name: `mujoco-ros2-ur10-virtual-commissioning`.
4. Description: `MuJoCo-to-UR10 task transfer, ROS 2 Jazzy / MoveIt 2, controller-level virtual commissioning in Docker URSim`.
5. Choose **Public** only if you have permission to publish the chosen material. Otherwise begin Private and review it first.
6. Do not initialize with GitHub README or .gitignore (these are already in the ZIP). Create repository.

## Step C: Initialize local Git (Ubuntu terminal)

```bash
cd ~/projects/mujoco-ros2-ur10-virtual-commissioning
git init -b main
git status
git add README.md docs src tests scripts examples original_code evidence .github pyproject.toml .gitignore LICENSE
git status
git commit -m "Publish thesis methodology and offline UR10 transfer reference tools"
```

Inspect `git status` carefully: the original implementation scripts, secrets, private logs and generated files should **not** be tracked. The `.gitignore` deliberately protects common sensitive paths.

## Step D: Authenticate to GitHub

Option 1 (easier for beginners): Install GitHub CLI in Ubuntu and authenticate in the browser:

```bash
sudo apt update && sudo apt install -y gh
gh auth login
```

Choose GitHub.com and HTTPS when prompted, then follow on-screen browser authentication. Confirm:

```bash
gh auth status
```

Option 2: GitHub SSH keys, if you prefer SSH. Create an ED25519 key in WSL, copy only the **public** key to GitHub -> Settings -> SSH and GPG keys, then use an SSH `git@github.com:...` remote. See https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent . **Never upload the private key**.

## Step E: Push the already-created repository

After you create the empty repository on github.com, copy its exact Git HTTPS URL. Your supplied GitHub username is `SarkarAb`. Use this proposed repository URL:

```bash
git remote add origin https://github.com/SarkarAb/mujoco-ros2-ur10-virtual-commissioning.git
git remote -v
git push -u origin main
```

If Git says a remote already exists, use `git remote set-url origin ...` after checking the existing URL. If HTTPS asks for a password, GitHub does not accept a normal account password for Git pushes; use `gh auth login`, Git Credential Manager, or a supported access token.

## Step F: make the GitHub project attractive to recruiters

On the repository web page:

1. Open **About** (right sidebar) -> Edit -> add a short description.
2. Add **topics**: `robotics`, `ros2`, `moveit2`, `mujoco`, `universal-robots`, `ur10`, `virtual-commissioning`, `python`, `wsl2`.
3. Add a link to a sanitized demo video in `assets/` or your LinkedIn post if you own the video and can publish it.
4. Add an architecture diagram, sequence image and selected validation charts with clear captions distinguishing thesis results from new outputs.
5. Pin the repository to your GitHub profile.
6. Add the repository URL to your **CV (Projects section)** and LinkedIn **Featured** section.

## Step G: modify and publish future changes

```bash
cd ~/projects/mujoco-ros2-ur10-virtual-commissioning
git status
git diff
git add README.md docs src tests examples
git commit -m "Document URSim startup checks and update example tests"
git push
```

## Step H: Use GitHub Actions to demonstrate reference-code quality

The repository includes `.github/workflows/python-tests.yml`. GitHub Actions tests the pure-Python converter and structural checker, **not the original ROS 2 stack or an industrial robot**. Do not advertise a green CI badge as proof of the thesis controller execution; the controller evidence remains the historic experiment logs.

## Optional GitHub repository description for your profile

> MuJoCo-to-UR10 simulation-to-controller transfer project using ROS 2 Jazzy, MoveIt 2 and Docker-based URSim. Thesis-validated 18-screw task (131 motion segments, 897 joint points; URSim controller error code 0). This public companion contains methodology, synthetic frame-transform examples and offline tests; original industrial source is withheld pending release clearance.

## Video publishing policy

The two supplied recordings are roughly 12 MB and 60 MB. **Do not upload them to this source repository automatically**. If cleared for release, consider hosting a demo video externally (for example YouTube) and adding its link, or using a GitHub Release rather than committing a large video to the source-history. GitHub documentation recommends Git LFS for large binaries; uploads via browser and Git have different size limits.
