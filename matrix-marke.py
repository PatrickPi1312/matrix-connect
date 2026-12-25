"""Team-Matrix-Marke auf RustDesk 1.5.5 legen. Mehrfach ausführbar."""
import re, sys
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent/'matrix-grafik')); from icons import zeichen
Q = Path(__file__).parent
NAME, ANZEIGE = 'MatrixConnect', 'Matrix Connect'
HOST, KEY = '185.170.114.215', 'SLNdjRB28g4W7FAkIgF5jLhZ76JSp0GluWgwjZUKUWg='
GRUEN = '008858'
def ers(rel, alt, neu, n=None, regex=False):
    p = Q/rel; s = p.read_text(encoding='utf-8')
    if neu in s and (regex or alt not in s): return
    k = len(re.findall(alt, s)) if regex else s.count(alt)
    assert k and (n is None or k == n), (rel, alt, k)
    s = re.sub(alt, neu, s) if regex else s.replace(alt, neu)
    p.write_text(s, encoding='utf-8', newline='\n')
# Name, Server, Schlüssel
ers('libs/hbb_common/src/config.rs', 'RwLock::new("RustDesk".to_owned())', f'RwLock::new("{NAME}".to_owned())', 1)
ers('libs/hbb_common/src/config.rs', 'RENDEZVOUS_SERVERS: &[&str] = &["rs-ny.rustdesk.com"]', f'RENDEZVOUS_SERVERS: &[&str] = &["{HOST}"]', 1)
ers('libs/hbb_common/src/config.rs', 'RS_PUB_KEY: &str = "OeVuKk5nlHiXp+APNn0Y3pC1Iwpwn44JGqrQCsWqmBw="', f'RS_PUB_KEY: &str = "{KEY}"', 1)
# Farben wie Matrix Mail / Team-Matrix-Grün
ers('flutter/lib/common.dart', 'Color(0xFF0071FF)', f'Color(0xFF{GRUEN})', 1)
ers('flutter/lib/common.dart', 'Color(0x770071FF)', f'Color(0x77{GRUEN})', 1)
ers('flutter/lib/common.dart', 'Color(0xAA0071FF)', f'Color(0xAA{GRUEN})', 1)
ers('flutter/lib/desktop/widgets/tabbar_widget.dart', '"RustDesk",\n                              style', f'"{ANZEIGE}",\n                              style', 1)
# Verweise auf rustdesk.com → teammatrix.at (nur Seiten für Menschen, keine Dokumentation)
for rel in ['flutter/lib/common.dart', 'flutter/lib/desktop/pages/connection_page.dart', 'flutter/lib/desktop/pages/desktop_home_page.dart',
            'flutter/lib/desktop/pages/desktop_setting_page.dart', 'flutter/lib/desktop/pages/install_page.dart',
            'flutter/lib/mobile/pages/connection_page.dart', 'flutter/lib/mobile/pages/settings_page.dart']:
    p = Q/rel; s = p.read_text(encoding='utf-8')
    s = re.sub(r"https://rustdesk\.com(/privacy\.html|/download|/pricing|/)?(?=['\"])", 'https://teammatrix.at', s)
    s = s.replace("Text('rustdesk.com'", "Text('teammatrix.at'")
    p.write_text(s, encoding='utf-8', newline='\n')
# Android
ers('flutter/android/app/src/main/AndroidManifest.xml', 'android:label="RustDesk"', f'android:label="{ANZEIGE}"', 1)
ers('flutter/android/app/src/main/AndroidManifest.xml', 'android:label="RustDesk Input"', f'android:label="{ANZEIGE} Eingabe"', 1)
ers('flutter/android/app/src/main/res/values/strings.xml', '<string name="app_name">RustDesk</string>', f'<string name="app_name">{ANZEIGE}</string>', 1)
ers('flutter/android/app/src/main/res/values/strings.xml', 'when RustDesk screen', f'when {ANZEIGE} screen', 1)
ers('flutter/android/app/src/main/res/values/strings.xml', 'Keeps the RustDesk remote', f'Keeps the {ANZEIGE} remote', 1)
ers('flutter/android/app/build.gradle', 'applicationId "com.carriez.flutter_hbb"', 'applicationId "at.teammatrix.connect"', 1)
# Windows
for a, b in [('"RustDesk Remote Desktop"', f'"{ANZEIGE} – Fernhilfe von Team Matrix"'), ('"ProductName", "RustDesk"', f'"ProductName", "{ANZEIGE}"')]:
    ers('flutter/windows/runner/Runner.rc', a, b, 1)
# Fenster im Matrix-Mail-Stil: kein Rosa, kein Violett, kein RustDesk-Blau
FEST = f'Color(0xFF{GRUEN})'
ers('flutter/lib/desktop/pages/desktop_home_page.dart', 'Color.fromARGB(255, 226, 66, 188)', FEST, 1)
ers('flutter/lib/desktop/pages/desktop_home_page.dart', 'Color.fromARGB(255, 244, 114, 124)', 'Color(0xFF00704A)', 1)
ers('flutter/lib/desktop/pages/desktop_home_page.dart', 'Color.fromARGB(255, 198, 86, 157)', 'Color(0xFF9A5B00)', 1)
ers('flutter/lib/desktop/pages/desktop_home_page.dart', 'Color.fromARGB(255, 247, 205, 232)', 'Color(0xFFFBEBD0)', 1)
ers('flutter/lib/mobile/pages/server_page.dart', 'Color(0xffe242bc)', FEST, 1)
ers('flutter/lib/mobile/pages/server_page.dart', 'Color(0xfff4727c)', 'Color(0xFF00704A)', 1)
ers('flutter/lib/desktop/pages/server_page.dart', 'Color(0xff00bfe1)', FEST, 1)
ers('flutter/lib/desktop/pages/server_page.dart', 'Color(0xff0071ff)', 'Color(0xFF00704A)', 1)
for p in (Q/'flutter/lib').rglob('*.dart'):
    s = p.read_text(encoding='utf-8'); t = re.sub(r'0xFF2c8cff', f'0xFF{GRUEN}', s, flags=re.I)
    t = '\n'.join(z if re.search(r'"(blue|purple)":', z) else re.sub(r'Colors\.(blue|blueAccent|purple)\b(?!\[|\.shade)', FEST, z) for z in t.split('\n'))
    if t != s: p.write_text(t, encoding='utf-8', newline='\n')
# Hinweise
ers('flutter/lib/common.dart', "if (bind.mainGetBuildinOption(key: \"hide-powered-by-me\") == 'Y') {", "if (true) { // Herkunft steht unter Einstellungen → Über", 1)
ers('flutter/lib/desktop/pages/desktop_setting_page.dart', "Purslane Tech Pte. Ltd.\\n$license'", "Purslane Tech Pte. Ltd.\\n$license\\n\\nMatrix Connect ist eine angepasste Fassung von RustDesk 1.5.5 (AGPL-3.0).\\nQuelltext: github.com/PatrickPi1312/matrix-connect'", 1)
ers('flutter/lib/desktop/pages/desktop_setting_page.dart', "translate('Slogan_tip')", "'Fernhilfe von Team Matrix, Wien'", 1)
ers('flutter/lib/common/widgets/peers_view.dart', 'Icons.sentiment_very_dissatisfied_rounded', 'Icons.devices_rounded', 1)
# Unser Server ist der eigene: kein „eigenen Server einrichten“, keine Bremse für öffentliche Server, keine Anfragen an rustdesk.com, keine RustDesk-Konten
ers('src/common.rs', '    crate::get_custom_rendezvous_server(get_option("custom-rendezvous-server")).is_empty()\n', '    false // Matrix Connect: immer eigener Server\n', 1)
ers('src/common.rs', '    "https://admin.rustdesk.com".to_owned()\n', '    String::new() // Matrix Connect: kein Kontoserver\n', 1)
# Windows-Datei
ers('libs/portable/Cargo.toml', 'ProductName = "RustDesk"', f'ProductName = "{ANZEIGE}"', 1)
ers('libs/portable/Cargo.toml', 'OriginalFilename = "rustdesk.exe"', f'OriginalFilename = "{NAME}.exe"', 1)
ers('libs/portable/Cargo.toml', 'FileDescription = "RustDesk Remote Desktop"', f'FileDescription = "{ANZEIGE} – Fernhilfe von Team Matrix"', 1)
ers('libs/hbb_common/src/config.rs', 'HARD_SETTINGS: RwLock<HashMap<String, String>> = Default::default();', 'HARD_SETTINGS: RwLock<HashMap<String, String>> = RwLock::new(HashMap::from([("disable-account".to_owned(), "Y".to_owned())]));', 1)
ers('res/msi/preprocess.py', '    license_content = re.sub(r"Purslane(?: Tech Pte\\.)? Ltd", app_name, license_content, flags=re.IGNORECASE)\n', '    # Matrix Connect: Urheber Purslane bleibt stehen\n', 1)
# Mac: App heißt wie APP_NAME, eigene Kennung
ers('flutter/macos/Runner/Configs/AppInfo.xcconfig', 'PRODUCT_NAME = RustDesk', f'PRODUCT_NAME = {NAME}', 1)
ers('flutter/macos/Runner/Configs/AppInfo.xcconfig', 'com.carriez.flutterHbb', 'at.teammatrix.connect', 1)
ers('flutter/macos/Runner.xcodeproj/project.pbxproj', 'com.carriez.rustdesk', 'at.teammatrix.connect', 3)
ers('flutter/macos/Runner.xcodeproj/project.pbxproj', 'RustDesk.app', f'{NAME}.app')
ers('flutter/macos/Runner.xcodeproj/xcshareddata/xcschemes/Runner.xcscheme', 'RustDesk.app', f'{NAME}.app', 4)
ers('flutter/macos/Runner/Base.lproj/MainMenu.xib', 'customModule="RustDesk"', f'customModule="{NAME}"', 2)
ers('build.py', 'Release/RustDesk.app/Contents/MacOS/', f'Release/{NAME}.app/Contents/MacOS/', 1)
# Symbole
for d, g in {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}.items():
    r = Q/f'flutter/android/app/src/main/res/mipmap-{d}'
    zeichen(g).save(r/'ic_launcher.png'); zeichen(g, rund=0.5).save(r/'ic_launcher_round.png')
    zeichen(int(g*2.25), hinten=None, rand=0.30).save(r/'ic_launcher_foreground.png')
    zeichen(g//2, hinten=None, farbe=(255, 255, 255, 255), rand=0.06).save(r/'ic_stat_logo.png')
gross = zeichen(1024, rund=0.22)
gross.save(Q/'res/mac-icon.png'); zeichen(512).save(Q/'res/icon.png')
for g, n in [(32, '32x32.png'), (64, '64x64.png'), (128, '128x128.png'), (256, '128x128@2x.png')]:
    zeichen(g).save(Q/'res'/n)
for ziel in ['res/icon.ico', 'flutter/windows/runner/resources/app_icon.ico']:
    zeichen(256).save(Q/ziel, sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
gross.save(Q/'flutter/macos/Runner/AppIcon.icns')
(Q/'flutter/assets/icon.svg').write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-20 -55 345 345"><g fill="#008858">'
    '<path d="M35 0H305L270 42H184V110L154 132 127 110V42H0Z"/><path d="M25 62C48 62 68 80 94 99L151 142 122 165 73 128V235H25Z"/>'
    '<path d="M304 51V235H256V128L151 207 124 185 266 76C282 63 292 55 304 51Z"/></g></svg>\n', encoding='utf-8', newline='\n')
print('Marke gesetzt')
