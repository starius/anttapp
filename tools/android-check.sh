#!/usr/bin/env bash
set -euo pipefail
export ANDROID_HOME=${ANDROID_HOME:-/nix/store/pkg5y1jffdhydsbpx9x0687l0zxi556h-androidsdk/libexec/android-sdk}
export ANDROID_USER_HOME=/tmp/antt-reader-android
export ANDROID_AVD_HOME=/tmp/antt-reader-android/avd
export ANDROID_SERIAL=emulator-5580
export ADB=${ADB:-/nix/store/pc4dadzm7b32pffsbf94p768snycl4c1-android-sdk-platform-tools-37.0.0/bin/adb}
if "$ADB" devices | grep -q '^emulator-5580'; then
  echo "Using the existing AnTT Reader emulator"
  emulator_pid=$(tr -cd '0-9' < "$ANDROID_AVD_HOME/antt-reader.avd/hardware-qemu.ini.lock")
else
  "$ANDROID_HOME/emulator/emulator" -avd antt-reader -no-window -no-audio -gpu swiftshader -accel off -no-snapshot -memory 2048 -cores 2 -port 5580 -no-boot-anim -prop ro.hw_timeout_multiplier=10 > /tmp/antt-reader-emulator-final.log 2>&1 &
  emulator_pid=$!
  trap 'kill "$emulator_pid" 2>/dev/null || true' EXIT
fi
for step in $(seq 1 100); do
  if ! kill -0 "$emulator_pid" 2>/dev/null; then tail -30 /tmp/antt-reader-emulator-final.log; exit 1; fi
  status=$("$ADB" -s "$ANDROID_SERIAL" shell getprop sys.boot_completed 2>/dev/null | tr -d '\r' || true)
  if [ "$status" = 1 ]; then break; fi
  echo "Waiting for Android startup ($step)"
  sleep 10
done
"$ADB" -s "$ANDROID_SERIAL" shell wm size 390x844
"$ADB" -s "$ANDROID_SERIAL" shell wm density 160
node tests/android.mjs
