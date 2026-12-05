import 'package:flutter/material.dart';
import 'desktop_bridge.dart';
import 'perseo.dart';
void main() => runApp(const Despear());
class Despear extends StatelessWidget {
  const Despear({super.key});
  @override
  Widget build(BuildContext context) => MaterialApp(
    title: 'PerseOS Despear ElAndroide',
    theme: ThemeData(colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xff78bc91), brightness: Brightness.dark), scaffoldBackgroundColor: const Color(0xff101c20), useMaterial3: true),
    home: const Home(),
  );
}
class Home extends StatefulWidget {
  const Home({super.key});
  @override
  State<Home> createState() => _HomeState();
}
class _HomeState extends State<Home> {
  int selected = 0;
  final bridge = DesktopBridge();
  final serial = TextEditingController();
  String output = '';
  bool busy = false;
  PerseoMood mood = PerseoMood.idle;
  @override
  void dispose() { serial.dispose(); super.dispose(); }
  Future<void> read(String command) async {
    setState(() { busy = true; mood = PerseoMood.scanning; output = ''; });
    try {
      final result = await bridge.run(command, serial: serial.text.trim().isEmpty ? null : serial.text.trim());
      if (mounted) setState(() { output = result; mood = PerseoMood.success; });
    } catch (e) { if (mounted) setState(() { output = e.toString(); mood = PerseoMood.warning; }); }
    finally { if (mounted) setState(() => busy = false); }
  }
  static const names = ['Inicio','Diagnóstico','Despear','Historial','Ajustes'];
  static const icons = [Icons.home_outlined, Icons.search, Icons.apps, Icons.history, Icons.settings_outlined];
  @override
  Widget build(BuildContext context) => LayoutBuilder(builder: (context, constraints) {
    final wide = constraints.maxWidth >= 760;
    final destinations = List.generate(names.length, (i) => NavigationDestination(icon: Icon(icons[i]), label: names[i]));
    final content = ListView(padding: const EdgeInsets.all(24), children: [
      Text(names[selected], style: Theme.of(context).textTheme.headlineMedium),
      const SizedBox(height: 16),
      if (selected == 0) ...[
        Container(padding: const EdgeInsets.all(24), decoration: BoxDecoration(borderRadius: BorderRadius.circular(20), gradient: const LinearGradient(colors: [Color(0xff173b32),Color(0xff203b50)])), child: const Column(crossAxisAlignment: CrossAxisAlignment.start, children: [Text('PERSEOS · LA ARAUCANÍA', style: TextStyle(letterSpacing: 2)), SizedBox(height: 12), Text('Tu Android. Tus decisiones.', style: TextStyle(fontSize: 26, fontWeight: FontWeight.bold)), Text('Alpha · Interfaz en desarrollo')])),
        const SizedBox(height: 16),
        Perseo(mood: mood),
      ],
      if (selected == 1 || selected == 2) ...[
        TextField(controller: serial, decoration: const InputDecoration(labelText: 'Serial ADB (opcional si solo hay un equipo autorizado)')),
        Wrap(spacing: 8, children: [for (final command in ['devices','diagnose','list']) OutlinedButton(onPressed: busy || !bridge.supported ? null : () => read(command), child: Text(command))]),
        if (busy) const LinearProgressIndicator(),
        Perseo(mood: mood),
        SelectableText(output),
      ],
      const Card(child: ListTile(leading: Icon(Icons.info_outline), title: Text('Modo prototipo'), subtitle: Text('Solo lectura en escritorio. Intervención bloqueada. Android requiere adaptador.'))),
    ]);
    return Scaffold(appBar: AppBar(title: const Text('Despear ElAndroide')), body: Row(children: [
      if (wide) NavigationRail(selectedIndex: selected, onDestinationSelected: (i) => setState(() => selected=i), labelType: NavigationRailLabelType.all, destinations: List.generate(names.length, (i) => NavigationRailDestination(icon: Icon(icons[i]), label: Text(names[i])))),
      Expanded(child: content),
    ]), bottomNavigationBar: wide ? null : NavigationBar(selectedIndex: selected, onDestinationSelected: (i) => setState(() => selected=i), destinations: destinations));
  });
}
