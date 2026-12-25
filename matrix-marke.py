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
    if neu in s and (regex or alt not in s or alt in neu): return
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
# ---------- Aufbau wie Vereinsbüro/Matrix Mail statt RustDesk (Patrick 25.12.2026) ----------
H = 'flutter/lib/desktop/pages/desktop_home_page.dart'
ers(H, "import 'package:flutter/services.dart';\n", "import 'package:flutter/services.dart';\nimport 'package:flutter_svg/flutter_svg.dart';\n", 1)
ers(H, '  Widget buildLeftPane(BuildContext context) {\n', '''  // Matrix Connect: dunkelgrüne Seite mit Team-Matrix-Zeichen, wie im Vereinsbüro
  static const _dunkelgruen = Color(0xFF174F37);
  static const _hellgruen = Color(0xFFC4F868);

  Widget buildLeftPane(BuildContext context) {
    final t = Theme.of(context);
    return Theme(
      data: t.copyWith(
        scaffoldBackgroundColor: const Color(0xFF23664A),
        colorScheme: t.colorScheme.copyWith(background: _dunkelgruen),
        textTheme: t.textTheme
            .apply(bodyColor: Colors.white, displayColor: Colors.white),
        inputDecorationTheme: const InputDecorationTheme(filled: false),
      ),
      child: Builder(builder: _buildLeftPane),
    );
  }

  Widget _matrixKopf() {
    return Row(
      children: [
        SvgPicture.asset('assets/icon.svg',
            width: 44, height: 44, colorFilter: svgColor(Colors.white)),
        const SizedBox(width: 10),
        const Expanded(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text('TEAM MATRIX',
                  style: TextStyle(
                      color: Colors.white,
                      fontSize: 15,
                      fontWeight: FontWeight.w700)),
              Text('Connect',
                  style: TextStyle(color: _hellgruen, fontSize: 13)),
            ],
          ),
        ),
      ],
    ).paddingOnly(left: 18, right: 12, top: 20, bottom: 10);
  }

  Widget _buildLeftPane(BuildContext context) {
''', 1)
ers(H, '''      Align(
        alignment: Alignment.center,
        child: loadLogo(),
      ),
''', '      _matrixKopf(),\n', 1)
ers(H, 'width: isIncomingOnly ? 280.0 : 200.0', 'width: isIncomingOnly ? 280.0 : 250.0', 1)
ers(H, 'const BoxDecoration(color: MyTheme.accent)', 'const BoxDecoration(color: _hellgruen)', 1)
ers(H, '            decoration: BoxDecoration(color: MyTheme.accent),', '            decoration: BoxDecoration(color: _hellgruen),', 1)
ers(H, '''                        style: TextStyle(
                          fontSize: 22,
                        ),''', '''                        style: const TextStyle(
                          fontSize: 25,
                          fontWeight: FontWeight.w600,
                          color: Colors.white,
                        ),''', 1)
ers(H, 'style: TextStyle(fontSize: 15),\n                          ).workaround', 'style: const TextStyle(\n                                fontSize: 18, color: Colors.white),\n                          ).workaround', 1)
V = 'flutter/lib/desktop/pages/connection_page.dart'
ers(V, 'width: 320 + 20 * 2,', 'width: 420 + 20 * 2,', 1)
ers(V, 'maxWidth: 319,', 'maxWidth: 419,', 1)
ers(V, '''          borderRadius: const BorderRadius.all(Radius.circular(13)),
          border: Border.all(color: Theme.of(context).colorScheme.background)),''', '''          color: Theme.of(context).colorScheme.background,
          borderRadius: const BorderRadius.all(Radius.circular(18))),''', 1)
# Kacheln und Kürzel nur in unseren Grüntönen, nie violett
C = 'flutter/lib/common.dart'
ers(C, '''  hash = hash % 16777216;
  return Color((hash & 0xFF7FFF) | (alpha << 24));''', '''  const toene = [0x008858, 0x174F37, 0x2F7D5B, 0x3F6E5A, 0x4C8C6B, 0x5B7A6A];
  return Color(toene[hash.abs() % toene.length] | ((alpha as int) << 24));''', 1)
for f in ['    "purple": Colors.purple,\n', '    "pink": Colors.pink[200]!,\n', '    "indigo": Colors.indigo,\n']:
    p = Q/C; p.write_text(p.read_text(encoding='utf-8').replace(f, ''), encoding='utf-8', newline='\n')
ers('flutter/lib/common/widgets/peer_card.dart', '''                    color: str2color('${peer.id}${peer.platform}', 0x7f),
                    child: Row(''', '''                    color: str2color('${peer.id}${peer.platform}'),
                    child: Row(''', 1)
ers(C, 'grayBg = Color(0xFFEFEFF2)', 'grayBg = Color(0xFFF0F5F0)', 1)
ers(C, 'border = Color(0xFFCCCCCC)', 'border = Color(0xFFD2DCD4)', 1)
ers(C, 'idColor = Color(0xFF00B6F0)', f'idColor = Color(0xFF{GRUEN})', 1)
# Einfache Worte für Kunden
D = 'src/lang/de.rs'
for a, b in [('("Your Desktop", "Ihr Desktop")', '("Your Desktop", "Hilfe bekommen")'),
             ('"Mit dieser ID und diesem Passwort kann auf Ihren Desktop zugegriffen werden."', '"Sagen Sie diese Nummer nur jemandem, dem Sie vertrauen."'),
             ('("Control Remote Desktop", "Entfernten Desktop steuern")', '("Control Remote Desktop", "Jemandem helfen")'),
             ('("Enter Remote ID", "Entfernte ID eingeben")', '("Enter Remote ID", "Nummer eingeben")'),
             ('("ID", "ID")', '("ID", "Ihre Nummer")')]:
    ers(D, a, b, 1)
print('Aufbau gesetzt')
# Fernhilfe: Link „Ich helfe“ auf allen Geräten, unser Name als Hersteller (die Urheberzeile bleibt), Sitzungsfenster bleibt nach dem Annehmen offen
ers('flutter/macos/Runner/Info.plist', '<string>rustdesk</string>', '<string>matrixconnect</string>', 1)
ers('flutter/ios/Runner/Info.plist', '<string>rustdesk</string>', '<string>matrixconnect</string>', 1)
ers('flutter/android/app/src/main/AndroidManifest.xml', '<data android:scheme="rustdesk" />', '<data android:scheme="matrixconnect" />', 1)
ers('flutter/windows/runner/Runner.rc', '"CompanyName", "Purslane Tech Pte. Ltd."', '"CompanyName", "Team Matrix"', 1)
S = 'flutter/lib/desktop/pages/server_page.dart'
ers(S, '''                        handleAccept(context);
                        windowManager.minimize();
''', '''                        handleAccept(context); // Matrix Connect: Fenster bleibt sichtbar
''', 1)
ers(S, '''                          bind.cmSwitchPermission(
                              connId: client.id,
                              name: "keyboard",
                              enabled: enabled);
                          setState(() {
                            client.keyboard = enabled;
                          });
''', '''                          gFFI.serverModel.eingreifen(client, enabled);
''', 1)
ers('flutter/lib/models/server_model.dart', '''  void sendLoginResponse(Client client, bool res) async {
''', '''  /// Matrix Connect: Maus und Tastatur für den Helfer frei oder wieder zu.
  void eingreifen(Client client, bool an) {
    bind.cmSwitchPermission(connId: client.id, name: "keyboard", enabled: an);
    client.keyboard = an;
    notifyListeners();
  }

  void sendLoginResponse(Client client, bool res) async {
''', 1)
ers(S, '''    return Column(
      mainAxisAlignment: MainAxisAlignment.end,
      children: [
        Offstage(
          offstage: !client.inVoiceCall,
''', '''    return Column(
      mainAxisAlignment: MainAxisAlignment.end,
      children: [
        if (client.type_() == ClientType.remote)
          buildButton(
            context,
            color: client.keyboard ? const Color(0xFF9A5B00) : MyTheme.accent,
            onClick: () => model.eingreifen(client, !client.keyboard),
            text: client.keyboard
                ? 'Wieder nur zusehen lassen'
                : 'Bitte machen Sie das für mich',
            textColor: Colors.white,
          ),
        Offstage(
          offstage: !client.inVoiceCall,
''', 1)
print('Fernhilfe gesetzt')
# Namen statt Nummern (Patrick K., 25.12.2026): groß steht der Name, die Nummer nur klein zum Kennen
K = 'flutter/lib/common/widgets/peer_card.dart'
ers(C, '''String getDesktopTabLabel(String peerId, String alias) {
  String label = alias.isEmpty ? peerId : alias;
''', '''/// Matrix Connect: selbst vergebener Name, sonst Computername, sonst Benutzer, zuletzt die Nummer.
String anzeigeName(String nummer, String alias, String hostname, String username) {
  for (final n in [alias, hostname, username]) {
    if (n.trim().isNotEmpty) return n.trim();
  }
  return formatID(nummer);
}

String getDesktopTabLabel(String peerId, String alias) {
  if (alias.trim().isNotEmpty) return alias.trim();
  String label = peerId;
''', 1)
ers(C, '''      if (hostname.isNotEmpty &&
          !label.toLowerCase().contains(hostname.toLowerCase())) {
        label += "@$hostname";
      }
''', '''      label = anzeigeName(peerId, '', hostname, '');
''', 1)
ers(K, 'peer.alias.isEmpty ? formatID(peer.id) : peer.alias,\n', 'anzeigeName(\n                              peer.id, peer.alias, peer.hostname, peer.username),\n', 2)
ers(K, '''"${peer.alias.isEmpty ? formatID(peer.id) : peer.alias}"?''', '''"${anzeigeName(peer.id, peer.alias, peer.hostname, peer.username)}"?''', 1)
s = (Q/K).read_text(encoding='utf-8')
# Beide Kachelarten: die kleine Zeile zeigt die Nummer, der Hinweis beim Zeigen Benutzer und Computer
if 'Nummer ${formatID' not in s:
    n1, n2 = '                                child: Text(\n                                  name,\n', '                                      child: Text(\n                                        name,\n'
    assert s.count(n1) == 1 and s.count(n2) == 1, 'Nummernzeile'
    s = s.replace(n1, n1.replace('name,', "'Nummer ${formatID(peer.id)}',")).replace(n2, n2.replace('name,', "'Nummer ${formatID(peer.id)}',"))
    (Q/K).write_text(s, encoding='utf-8', newline='\n')
A = 'flutter/lib/common/widgets/autocomplete.dart'
ers(A, '''                                                      widget.peer.alias.isEmpty
                                                          ? formatID(
                                                              widget.peer.id)
                                                          : widget.peer.alias,
''', '''                                                      anzeigeName(
                                                          widget.peer.id,
                                                          widget.peer.alias,
                                                          widget.peer.hostname,
                                                          widget.peer.username),
''', 1)
ers(A, 'widget.peer.alias.isNotEmpty\n', '(widget.peer.alias + widget.peer.hostname + widget.peer.username).trim().isNotEmpty\n', 1)
ers(S, 'windowManager.setTitle(getWindowNameWithId(client.peerId));', "windowManager.setTitle('${client.name} - ${getWindowName()}');", 1)
print('Namen gesetzt')
