import 'package:flutter/material.dart';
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
        const Card(child: ListTile(leading: Icon(Icons.pets), title: Text('Perseo'), subtitle: Text('Primero revisamos. No cambiamos nada.'))),
      ],
      const Card(child: ListTile(leading: Icon(Icons.info_outline), title: Text('Modo prototipo'), subtitle: Text('Motor ADB todavía no conectado a esta interfaz. No se ejecutan cambios.'))),
    ]);
    return Scaffold(appBar: AppBar(title: const Text('Despear ElAndroide')), body: Row(children: [
      if (wide) NavigationRail(selectedIndex: selected, onDestinationSelected: (i) => setState(() => selected=i), labelType: NavigationRailLabelType.all, destinations: List.generate(names.length, (i) => NavigationRailDestination(icon: Icon(icons[i]), label: Text(names[i])))),
      Expanded(child: content),
    ]), bottomNavigationBar: wide ? null : NavigationBar(selectedIndex: selected, onDestinationSelected: (i) => setState(() => selected=i), destinations: destinations));
  });
}
