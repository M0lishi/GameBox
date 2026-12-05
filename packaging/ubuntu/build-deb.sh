#!/usr/bin/env bash
set -euo pipefail

project_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)"
dist_dir="$project_root/dist"
version="$(<"$project_root/packaging/version.txt")"
architecture="$(dpkg --print-architecture)"

package_dir="$(mktemp -d)"
trap 'rm -rf -- "$package_dir"' EXIT
chmod 0755 "$package_dir"

install -Dm755 "$dist_dir/GameBox" "$package_dir/usr/bin/gamebox"
install -Dm644 "$project_root/packaging/ubuntu/gamebox.desktop" \
    "$package_dir/usr/share/applications/gamebox.desktop"
installed_size="$(du -sk "$package_dir" | cut -f1)"

install -d "$package_dir/DEBIAN"
cat > "$package_dir/DEBIAN/control" <<EOF
Package: gamebox
Version: $version
Architecture: $architecture
Section: games
Priority: optional
Maintainer: GameBox contributors <noreply@github.com>
Installed-Size: $installed_size
Depends: libc6 (>= 2.39), libsdl2-2.0-0, libgl1, fontconfig, fonts-dejavu-core
Description: Collection of eight desktop mini-games
 GameBox includes Snake, Minesweeper, Hangman, Tic-Tac-Toe, Memory,
 Rock-Paper-Scissors, Guess the Number, and a reaction test.
EOF

dpkg-deb --root-owner-group --build "$package_dir" "$dist_dir"
