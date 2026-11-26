# Android build

Quiz Club is an offline Kivy app. It has no network permission and keeps accounts and scores in Android's private app storage. Passwords are stored as salted hashes. Accounts do not sync between devices and there is no password recovery. The existing `quiz_data.json` file and desktop modules are not included in the Android package.

## Build with WSL2

Use Ubuntu under WSL2 and keep the project inside the Linux filesystem (for example, `~/projects/quiz-club`) for faster builds. Install the Android build dependencies:

```bash
sudo apt update
sudo apt install -y git zip unzip openjdk-17-jdk python3-pip python3-venv \
  autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev \
  libtinfo6 cmake libffi-dev libssl-dev build-essential
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel cython buildozer
buildozer android debug
```

The first build downloads the Android SDK, NDK, and Python-for-Android toolchain. A debug APK is written under `bin/` for device testing. The Play upload artifact is an Android App Bundle:

```bash
buildozer android release
```

`buildozer.spec` targets API 36, the current Google Play minimum for new Android app submissions. It packages the launcher and adaptive icons from `assets/`. Before submitting, use your own Play Console signing setup, verify the generated AAB in Play Console, and provide the required store listing assets and declarations. Do not commit signing keys or passwords.

## Local checks

The existing `quiz.py` remains the desktop version. For the phone-shaped desktop preview, use Python 3.12 and run:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install "kivy[base]==2.3.1"
.\.venv\Scripts\python.exe main.py
```

Android packaging is not supported directly by Windows Python; use WSL2 for Buildozer.