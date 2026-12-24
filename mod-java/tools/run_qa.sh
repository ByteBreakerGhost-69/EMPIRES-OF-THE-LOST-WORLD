#!/bin/bash
# tools/run_qa.sh PHASE [IDS] : prepares a quiet client profile and runs the scripted in-game check. Phases: slice, all, actions, persist1, persist2, perf, construct, palace, crash1, crash2 (after crash1)
cd "$(dirname "$0")/.."; R=build/run/qa; mkdir -p $R QA/logs QA/screenshots
[ "$1" = persist2 ] || rm -rf "$R/saves/empires_qa"
case "$1" in construct|palace|crash1) rm -rf "$R/saves/empires_construct_test";; esac      # its own test world, made anew
cat > $R/options.txt <<OPT
version:3955
onboardAccessibility:false
skipMultiplayerWarning:true
pauseOnLostFocus:false
tutorialStep:none
joinedFirstServer:true
narrator:0
soundCategory_master:0.0
renderDistance:${QA_RENDER:-6}
simulationDistance:5
graphicsMode:1
guiScale:2
maxFps:60
overrideWidth:${QA_WIDTH:-960}
overrideHeight:${QA_HEIGHT:-960}
fullscreen:false
lang:en_us
OPT
./gradlew runQaClient --console=plain -PqaPhase="$1" -PqaIds="$2" > "QA/logs/qa-$1.log" 2>&1
grep -aE "QA_FINISHED|QA_CRASH|BUILD (SUCC|FAIL)|error:|wrong|Exception|Failed to load|ERROR" "QA/logs/qa-$1.log" | head -20
