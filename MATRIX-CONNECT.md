# Matrix Connect

Fernhilfe von Team Matrix AI Solutions (Wien). Matrix Connect ist eine angepasste Fassung von
[RustDesk](https://github.com/rustdesk/rustdesk) 1.5.5 (Purslane Ltd., Lizenz AGPL-3.0, siehe `LICENCE`).

## Was geändert ist

- Name „Matrix Connect“, Team-Matrix-Zeichen und -Farben (`matrix-marke.py`, `matrix-grafik/`)
- eigener Vermittlungsserver mit öffentlichem Schlüssel fest eingetragen (`libs/hbb_common/src/config.rs`)
- Verweise auf rustdesk.com zeigen auf teammatrix.at
- Android-Kennung `at.teammatrix.connect`
- Bauablauf auf Windows (x64), macOS (Apple-Chip) und Android (arm64) beschränkt (`.github/workflows/matrix-connect.yml`)

Alle Änderungen sind im Git-Verlauf gegen den unveränderten Stand (erster Eintrag) nachvollziehbar.
RustDesk ist eine Marke von Purslane Ltd.; Matrix Connect ist kein Produkt von Purslane.
