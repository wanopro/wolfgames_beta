#!/bin/bash
# 폴드 펼친 화면(가로로 돌림) 점검: 앱 방향 고정을 무시하게 하고 화면 크기를 폴드 메인 화면처럼 바꾼 뒤 모든 화면을 찍음 (결과: out/)
# $FOLD = "land"(가로, 기본) | "port"(세로)
PKG=$(grep -oP 'applicationId = "\K[^"]+' app/build.gradle.kts)
mkdir -p out
adb install -r app/build/outputs/apk/debug/app-debug.apk >/dev/null
adb shell settings put global window_animation_scale 0; adb shell settings put global transition_animation_scale 0
adb shell cmd window set-ignore-orientation-request true   # 큰 화면처럼: 앱이 세로 고정을 요청해도 무시
# 삼성 '앱 화면 비율 → 전체 화면'처럼: 사용자 설정으로 전체 화면 (세로 고정 무시하고 가로 화면을 꽉 채움)
adb shell device_config put window_manager enable_app_compat_aspect_ratio_user_settings true
adb shell device_config put window_manager enable_app_compat_user_aspect_ratio_fullscreen true
adb shell pm set-user-min-aspect-ratio --user 0 $PKG 6 || echo "aspect override failed" >> out/log.txt
# 런처(작업 표시줄 안내창 · '응답 없음' 창)가 화면을 가리지 않게 끔
adb shell pm disable-user --user 0 com.google.android.apps.nexuslauncher >/dev/null 2>&1
adb shell am broadcast -a android.intent.action.CLOSE_SYSTEM_DIALOGS >/dev/null 2>&1
SCREENS="Home DiceMenu RollDice ShutBox FiveDice D789 CardMenu UpDown HoChiMinh FingerMenu Finger WolfMenu LuckMenu BattleMenu DiceDuel QuickMenu Reaction ColorReact Stopwatch Bomb Croc Ladder Roulette Race Pirate Arrow Four Calc Fx Language Changelog Tug Slap Beer Coin Kings Qr Plinko Ttt Gomoku Hotel NumberBomb Balloon Tower Simon WireCut Curling Sizes CalcSettle Phrase Settle Yabawi Share Slot Jenga Memory Balance NumMatch"
for MODE in land port; do
  if [ $MODE = land ]; then adb shell wm size 2184x1968; else adb shell wm size 1968x2184; fi
  adb shell wm density 420; sleep 3
  echo "$MODE: $(adb shell wm size | tail -1) $(adb shell wm density | tail -1)" >> out/log.txt
  adb shell am force-stop $PKG
  adb shell "run-as $PKG sh -c 'mkdir -p shared_prefs; echo \"<?xml version=\\\"1.0\\\" encoding=\\\"utf-8\\\" standalone=\\\"yes\\\" ?><map><string name=\\\"lang\\\">ko</string><string name=\\\"seen_version\\\">9.9</string></map>\" > shared_prefs/wolfgames.xml'"
  for S in $SCREENS; do
    adb shell am force-stop $PKG
    adb shell am start -n $PKG/com.wolfgames.app.MainActivity --es screen "$S" --ez autostart false >/dev/null; sleep 3.5
    adb shell am broadcast -a android.intent.action.CLOSE_SYSTEM_DIALOGS >/dev/null 2>&1
    adb exec-out screencap -p > out/${MODE}_${S}.png
    adb shell am force-stop $PKG
    adb shell am start -n $PKG/com.wolfgames.app.MainActivity --es screen "$S" --ez autostart true >/dev/null; sleep 3.5
    adb exec-out screencap -p > out/${MODE}_${S}_go.png
    adb shell pidof $PKG >/dev/null || echo "CRASH $MODE $S" >> out/log.txt
  done
done
adb logcat -d -s AndroidRuntime:E | tail -50 > out/crash.txt
