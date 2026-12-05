import 'package:flutter/material.dart';
enum PerseoMood { idle, scanning, success, warning, protecting, restoring }
class Perseo extends StatelessWidget {
  final PerseoMood mood;
  const Perseo({super.key, required this.mood});
  static const messages = ['Primero revisamos. No cambiamos nada.', 'Olfateando los paquetes de tu Android…', '¡Listo! Revisa los resultados.', '¡Ojo! Revisa la conexión y los permisos.', 'Guardemos el estado antes de cambiar algo.', 'Revisemos qué cambios podemos revertir.'];
  @override
  Widget build(BuildContext context) => Card(child: ListTile(leading: AnimatedSwitcher(duration: const Duration(milliseconds: 200), child: Icon(mood == PerseoMood.warning ? Icons.warning_amber : Icons.pets, key: ValueKey(mood))), title: const Text('Perseo'), subtitle: Text(messages[mood.index])));
}
