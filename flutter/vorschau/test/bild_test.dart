import 'dart:io'; import 'package:flutter/material.dart'; import 'package:flutter/services.dart'; import 'package:flutter_test/flutter_test.dart'; import 'package:vorschau/leiste.dart';
void main() {
  setUpAll(() async {
    for (final e in {'Roboto':'${Platform.environment['FLUTTER_ROOT']}/bin/cache/artifacts/material_fonts/Roboto-Regular.ttf','MaterialIcons':'${Platform.environment['FLUTTER_ROOT']}/bin/cache/artifacts/material_fonts/MaterialIcons-Regular.otf'}.entries) { final l=FontLoader(e.key)..addFont(Future.value(ByteData.sublistView(File(e.value).readAsBytesSync()))); await l.load(); }
  });
  for (final g in {'quer':const Size(824,150),'hoch':const Size(402,150)}.entries) testWidgets(g.key,(t) async {
    t.view.devicePixelRatio=2; t.view.physicalSize=g.value*2; var zu=0; gFFI.inputModel.tasten.clear();
    await t.pumpWidget(MaterialApp(debugShowCheckedModeBanner:false,home:Scaffold(backgroundColor:const Color(0xFFDDE5DF),body:Stack(children:[KeyHelpTools(keyboardIsVisible:true,showGestureHelp:false,onClose:()=>zu++)]))));
    await t.pump(const Duration(seconds:1));
    await expectLater(find.byType(MaterialApp),matchesGoldenFile('${g.key}-1.png'));
    expect(gFFI.cursorModel.rect!.height,lessThanOrEqualTo(48));
    await t.tap(find.text('Esc')); if (g.key=='hoch') { expect(find.text('Einfügen').hitTestable(),findsNothing); await t.drag(find.byType(ListView).first,const Offset(-400,0)); await t.pumpAndSettle(); } await t.tap(find.text('Einfügen')); expect(gFFI.inputModel.tasten,['VK_ESCAPE','ctrl+VK_V']); expect(gFFI.inputModel.ctrl,false);
    await t.tap(find.text('Mehr')); await t.pump(const Duration(seconds:1)); expect(find.text('Alt'),findsOneWidget);
    await expectLater(find.byType(MaterialApp),matchesGoldenFile('${g.key}-2.png'));
    await t.tap(find.byIcon(Icons.keyboard_hide)); expect(zu,1); await t.pump(const Duration(seconds:1));
  });
}
