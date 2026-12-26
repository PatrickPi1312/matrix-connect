#!/bin/bash
# Macht aus dem fertigen Paket „rustdesk“ das Paket „matrixconnect“. Beide dürfen nebeneinander installiert sein.
# Aufruf: matrix-deb.sh <rustdesk.deb> <ziel.deb>
set -euo pipefail
R=$(mktemp -d); trap 'rm -rf "$R"' EXIT
dpkg-deb -R "$1" "$R"
cd "$R"
rm -rf usr/lib/rustdesk DEBIAN/md5sums       # nur für Wayland ohne Anmeldung, Matrix OS nutzt X11
mv usr/share/rustdesk usr/share/matrixconnect
mv usr/share/matrixconnect/rustdesk usr/share/matrixconnect/matrixconnect
find . -depth -name '*rustdesk*' ! -name 'librustdesk.so' | while read -r f; do mv "$f" "$(dirname "$f")/$(basename "$f" | sed 's/rustdesk/matrixconnect/g')"; done
# etc gibt es nicht in jeder Fassung; grep meldet das als Fehler, obwohl alles gefunden wurde
{ grep -rIl -i rustdesk DEBIAN etc usr/share/applications usr/share/matrixconnect/files 2>/dev/null || true; } | while read -r f; do sed -i 's/rustdesk/matrixconnect/g; s/RustDesk/Matrix Connect/g' "$f"; done
sed -i 's#^Homepage:.*#Homepage: https://github.com/PatrickPi1312/matrix-connect#; s#^Maintainer:.*#Maintainer: Team Matrix <office@teammatrix.at>#' DEBIAN/control
[ ! -f DEBIAN/conffiles ] || sed -i '/^$/d' DEBIAN/conffiles
grep -E '^(Package|Version|Architecture):' DEBIAN/control
grep -h MimeType usr/share/applications/*.desktop
cd - >/dev/null
dpkg-deb --root-owner-group -b "$R" "$2"
