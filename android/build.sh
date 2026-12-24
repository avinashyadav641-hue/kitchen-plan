#!/bin/bash
# Builds app/KitchenPlan.apk without Gradle: aapt2 -> javac -> d8 -> zipalign -> apksigner.
# Usage: TOOLS=<dir with jdk/, bt/, plat/> SIGNING_DIR=<dir with kitchenplan.jks + password.txt> android/build.sh <versionCode> <versionName>
# The signing key is NOT in this repo. Every update must be signed with the same key, or phones refuse it.
set -euo pipefail
cd "$(dirname "$0")"
TOOLS=${TOOLS:?set TOOLS to the toolchain folder}
SIGNING_DIR=${SIGNING_DIR:?set SIGNING_DIR to the folder with kitchenplan.jks and password.txt}
[ -f "$SIGNING_DIR/kitchenplan.jks" ] || { echo "signing key not found in $SIGNING_DIR" >&2; exit 1; }
VC=${1:?versionCode}; VN=${2:?versionName}
export JAVA_HOME=$(ls -d "$TOOLS"/jdk/*/Contents/Home); export PATH="$JAVA_HOME/bin:$PATH"
BT=$(ls -d "$TOOLS"/bt/*); JAR=$(ls "$TOOLS"/plat/*/android.jar)
rm -rf build assets && mkdir -p build/classes build/dex assets
cp ../app/index.html assets/index.html
"$BT/aapt2" compile --dir res -o build/res.zip
"$BT/aapt2" link -o build/base.apk -I "$JAR" --manifest AndroidManifest.xml -A assets \
  --min-sdk-version 24 --target-sdk-version 34 --version-code "$VC" --version-name "$VN" build/res.zip
javac -nowarn -Xlint:-options -source 8 -target 8 -bootclasspath "$JAR" -d build/classes src/app/kitchenplan/*.java
"$BT/d8" --release --min-api 24 --lib "$JAR" --output build/dex build/classes/app/kitchenplan/*.class
(cd build/dex && zip -q ../base.apk classes.dex)
"$BT/zipalign" -p -f 4 build/base.apk build/aligned.apk
PW=$(cat "$SIGNING_DIR/password.txt")
"$BT/apksigner" sign --ks "$SIGNING_DIR/kitchenplan.jks" --ks-key-alias kitchenplan --ks-pass "pass:$PW" --key-pass "pass:$PW" --out ../app/KitchenPlan.apk build/aligned.apk
rm -f ../app/KitchenPlan.apk.idsig
"$BT/apksigner" verify --print-certs ../app/KitchenPlan.apk | head -2
"$BT/aapt2" dump badging ../app/KitchenPlan.apk | grep -E "^package|sdkVersion|targetSdk"
