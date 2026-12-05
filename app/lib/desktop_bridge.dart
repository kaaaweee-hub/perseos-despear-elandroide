import 'dart:io';
import 'dart:convert';

class DesktopBridge {
  bool get supported => Platform.isMacOS || Platform.isWindows || Platform.isLinux;
  Future<String> run(String command, {String? serial}) async {
    if (!supported) throw UnsupportedError('Android requiere un adaptador de permisos independiente.');
    if (!['devices','diagnose','list'].contains(command)) throw ArgumentError('Solo lectura');
    final root = Platform.environment['DESPEAR_ROOT'];
    if (root == null || root.isEmpty) throw StateError('Configura DESPEAR_ROOT con la ruta del repositorio.');
    final args = ['-m','despear',if(serial != null) ...['--serial',serial],command];
    final process = await Process.start(Platform.isWindows ? 'python' : 'python3',args,workingDirectory:root,runInShell:false);
    final output = process.stdout.transform(utf8.decoder).join();
    final errors = process.stderr.transform(utf8.decoder).join();
    try {
      final code = await process.exitCode.timeout(const Duration(seconds: 120));
      final result = await output;
      final error = await errors;
      if (code != 0) throw StateError('$result\n$error');
      return result;
    } finally { process.kill(); }
  }
}
