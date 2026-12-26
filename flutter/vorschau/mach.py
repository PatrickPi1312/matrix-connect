import os; os.makedirs('lib',exist_ok=True)
t=open('../lib/mobile/pages/remote_page.dart',encoding='utf-8').read()
a=t.index('class KeyHelpTools extends'); b=t.index('class ImagePaint extends',a); i=t.index('void sendPrompt(')
j=t.index('\n}\n',i)+3
open('lib/leiste.dart','w',encoding='utf-8').write('''import 'package:flutter/material.dart'; import 'package:flutter/services.dart';
const kPeerPlatformMacOS='Mac OS', kPeerPlatformWindows='Windows', kPeerPlatformLinux='Linux';
class MyTheme { static const accent=Color(0xFF3E8E5E); }
class InputModel { bool ctrl=false,alt=false,shift=false,command=false; final tasten=<String>[]; void inputKey(String k)=>tasten.add('${ctrl?"ctrl+":""}${command?"cmd+":""}$k'); }
class Pi { String platform='Linux'; } class Ffi { final pi=Pi(); } class Cur { void keyHelpToolsVisibilityChanged(Rect? r,bool b){ rect=r; } Rect? rect; }
class G { final inputModel=InputModel(); final ffiModel=Ffi(); final cursorModel=Cur(); } final gFFI=G();
'''+t[a:b]+t[i:j])
