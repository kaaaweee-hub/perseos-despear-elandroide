# Interfaz multiplataforma experimental
Flutter compartido para macOS, Windows, Linux y Android. Esta base no ejecuta ADB.
Desde app/, con Flutter instalado:
```sh
flutter create --platforms=macos,windows,linux,android --project-name despear .
flutter pub get
flutter test
flutter run -d macos
```
Los proyectos nativos aún no están versionados. Android requerirá un adaptador de permisos separado. Perseo usa un icono provisional hasta integrar los sprites originales.
