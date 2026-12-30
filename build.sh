#!/bin/bash
# ./build.sh : compile the two plugins for the Plasma version that runs here: the patched Union widget style and the KWin effect with its title bar.
# Run it once, and again after every Plasma update. The patches are written for 6.8.4; another version may need them adjusted.
set -euo pipefail
here=$(dirname "$(readlink -f "$0")"); cd "$here"
[ $# = 0 ] || { sed -n '2,3s/^# //p' "$0"; [ "$1" = --help ] || [ "$1" = -h ]; exit; }
for c in cmake git c++ kwin_wayland; do command -v $c >/dev/null || { echo "Missing: $c (see README, What it needs)"; exit 1; }; done
[ -f /usr/include/vulkan/vulkan.h ] || [ -d kwin-glass/deps ] || { echo "Missing: the Vulkan headers (package vulkan-headers), KWin needs them to build."; exit 1; }
version=$(kwin_wayland --version 2>/dev/null | awk '{print $2}')
# build/union is Union's source with our patch. build/union.from remembers which version and patch it was made from, and what the
# patched source looked like, so that an old one is fetched again, but never one that somebody has worked on.
patch=patches/sand-glass-all.patch
sum() { sha256sum | cut -c1-64; }
own() { git -C build/union diff HEAD; }
want="$version $(sum < $patch)"
if [ -d build/union ]; then
  [ "$(git -C build/union describe --tags --abbrev=0 2>/dev/null)" = "v$version" ] && same=1 || same=
  if [ -n "$same" ] && own | cmp -s - $patch; then echo "$want $(own | sum)" > build/union.from; fi # it is the patch
  read -r was_version was_patch was_source < build/union.from 2>/dev/null || true
  if [ "${was_version:-} ${was_patch:-}" = "$want" ]; then
    [ "$(own | sum)" = "$was_source" ] || echo "build/union has changes that are not in the patch; building with them."
  elif [ "$(own | sum)" = "${was_source:-}" ]; then
    echo "Plasma or the patch is newer than build/union: fetching it again."; rm -rf build/union build/out
  else
    old=build/union.old-$(date +%Y%m%d-%H%M%S); mv build/union "$old"; rm -rf build/out
    echo "build/union is for another version or patch and may hold changes of yours. It is kept as $old."
  fi
fi
if [ ! -d build/union ]; then
  rm -rf build/union.new # from a download that was interrupted
  git clone --quiet --depth 1 --branch "v$version" https://invent.kde.org/plasma/union.git build/union.new
  # what the patch was written for and tested with; a tag could be moved
  [ "$version" != 6.8.4 ] || [ "$(git -C build/union.new rev-parse HEAD)" = a35956722b55c397740dcdd523062243576c74ee ] || { rm -rf build/union.new; echo "Union's source is not the one this was made with. Nothing was built."; exit 1; }
  git -C build/union.new apply --whitespace=nowarn "$here/patches/sand-glass-all.patch" || { rm -rf build/union.new; echo "The patch does not fit Union $version. It was written for 6.8.4."; exit 1; }
  git -C build/union.new add --all --intent-to-add # so that `git diff HEAD` shows the new files too
  mv build/union.new build/union; echo "$want $(own | sum)" > build/union.from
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
