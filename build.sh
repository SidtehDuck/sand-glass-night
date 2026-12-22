#!/bin/bash
# ./build.sh : compile the two plugins for the Plasma version that runs here: the patched Union widget style and the KWin effect with its title bar.
# Run it once, and again after every Plasma update. The patches are written for 6.8.4; another version may need them adjusted.
set -euo pipefail
here=$(dirname "$(readlink -f "$0")"); cd "$here"
for c in cmake git c++ kwin_wayland; do command -v $c >/dev/null || { echo "Missing: $c (see README, What it needs)"; exit 1; }; done
[ -f /usr/include/vulkan/vulkan.h ] || [ -d kwin-glass/deps ] || { echo "Missing: the Vulkan headers (package vulkan-headers), KWin needs them to build."; exit 1; }
version=$(kwin_wayland --version | awk '{print $2}')
if [ -d build/union ] && [ "$(git -C build/union describe --tags --abbrev=0)" != "v$version" ]; then
  echo "build/union is for another version. Move it away and run this again."; exit 1
fi
if [ ! -d build/union ]; then
  git clone --quiet --depth 1 --branch "v$version" https://invent.kde.org/plasma/union.git build/union.new
  git -C build/union.new apply --whitespace=nowarn "$here/patches/sand-glass-all.patch" || { rm -rf build/union.new; echo "The patch does not fit Union $version. It was written for 6.8.4."; exit 1; }
  mv build/union.new build/union
fi
jobs=$(nproc)
cmake -S build -B build/out -DCMAKE_BUILD_TYPE=Release >/dev/null
cmake --build build/out -j"$jobs"
cmake -S kwin-glass -B kwin-glass/out -DCMAKE_BUILD_TYPE=Release >/dev/null
cmake --build kwin-glass/out -j"$jobs"
mkdir -p plugins/styles; cp build/out/out/libUnionWidgetsStyle.so plugins/styles/UnionWidgetsStyle.so
c++ -O1 -fPIC bench/shot.cpp -o bench/shot $(pkg-config --cflags --libs Qt6Gui Qt6DBus) 2>/dev/null || echo "bench/shot was not built; only bench/run needs it."
echo "$version" > plugins/built-for
echo "Built for Plasma $version. Next: ./install"
