import 'package:flutter_test/flutter_test.dart';
import 'package:despear/main.dart';
void main() {
  testWidgets('Inicio y navegación sin operaciones ADB', (tester) async {
    await tester.pumpWidget(const Despear());
    expect(find.text('Tu Android. Tus decisiones.'), findsOneWidget);
    await tester.tap(find.text('Diagnóstico'));
    await tester.pumpAndSettle();
    expect(find.text('Modo prototipo'), findsOneWidget);
  });
}
