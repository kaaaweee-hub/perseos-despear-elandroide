<div align="center">

<img src="https://raw.githubusercontent.com/kaaaweee-hub/perseos-despear-elandroide/main/docs/assets/logo.webp" alt="PerseOS — identidad gráfica anterior" width="320">

# PerseOS Despear ElAndroide

**Tu Android. Tus decisiones.**

Sacándole los peos que los fabricantes le dejan a tu Android.

![Alpha](https://img.shields.io/badge/estado-ALPHA-e4a34b?style=flat-square)
![Flutter](https://img.shields.io/badge/UI-Flutter-00CFE8?style=flat-square)
![Python](https://img.shields.io/badge/motor-Python-3975a5?style=flat-square)
![MIT](https://img.shields.io/badge/licencia-MIT-78bc91?style=flat-square)
![Chile](https://img.shields.io/badge/origen-La_Araucanía-173b32?style=flat-square)

[Landing](https://kaaaweee-hub.github.io/perseos-despear-elandroide/) · [Inicio rápido](#inicio-rápido) · [Aplicación gráfica](#aplicación-gráfica) · [Arquitectura](#arquitectura) · [Seguridad](#seguridad)

</div>

---

## Desde Temuco, para tu Android

Proyecto chileno de código abierto para identificar y administrar software preinstalado mediante ADB, sin root. No es un limpiador de RAM ni promete mejoras automáticas de autonomía.

| Sin root | Sin trucos | Tú eliges |
| :---: | :---: | :---: |
| ADB estándar | Sin modificar pantalla, animaciones o energía | Selección explícita y registro de cambios |

> [!IMPORTANT]
> Alpha experimental. El diagnóstico CLI y la clasificación del catálogo se comprobaron en Motorola Edge 40 Neo con Android 15. La nueva interfaz, restauración v2 y compilaciones todavía requieren pruebas. En teléfonos de uso cotidiano utiliza solo diagnóstico. No hay instaladores oficiales.

## Perseo y La Araucanía

Perseo es el pug digital del ecosistema PerseOS: regalón, mañoso y con sus canitas. Su asistente contextual está programado con estados de espera, diagnóstico, éxito, advertencia, protección y recuperación. Los tres últimos no implican operaciones automáticas; la interfaz actual es de solo lectura.

La identidad visual combina pixel art de 16 bits, minimalismo, azul nocturno, cian neón y verde bosque. Temuco, las araucarias, los lagos y volcanes del sur inspiran los futuros fondos. El nuevo icono aprobado por el propietario dispone de un script de incorporación, pero sus archivos binarios aún no están publicados en el repositorio. La cabecera conserva temporalmente el logo anterior.

## Compatibilidad

| Plataforma | Interfaz | Acceso al dispositivo |
|---|---|---|
| macOS | Flutter, pendiente de compilación | Puente Python/ADB de lectura |
| Windows | Flutter, pendiente de compilación | Puente Python/ADB de lectura |
| Linux | Flutter, pendiente de compilación | Puente Python/ADB de lectura |
| Android | Flutter, pendiente de compilación | Adaptador de permisos pendiente |

El perfil Motorola es experimental; Samsung, Xiaomi, Pixel y otros fabricantes requieren validación específica. No existe una lista universal de paquetes seguros.

## Inicio rápido

Requisitos: Git, Python 3.10+, [Platform Tools](https://developer.android.com/tools/releases/platform-tools), depuración USB autorizada.

```bash
git clone -b feat/flutter-foundation https://github.com/kaaaweee-hub/perseos-despear-elandroide.git
cd perseos-despear-elandroide
python3 -m despear devices
python3 -m despear diagnose
python3 -m despear list
```

Si hay varios dispositivos, usa `python3 -m despear --serial IDENTIFICADOR list`. Los comandos anteriores son de solo lectura. En Windows usa Python según tu instalación.

## Aplicación gráfica

Prototipo de escritorio en la rama [feat/flutter-foundation](https://github.com/kaaaweee-hub/perseos-despear-elandroide/tree/feat/flutter-foundation). Requiere Flutter y las herramientas nativas correspondientes. Los proyectos nativos todavía deben generarse. Desde la raíz del repositorio, en macOS:

```bash
export DESPEAR_ROOT="$PWD"
cd app
flutter create --platforms=macos,windows,linux,android --project-name despear .
flutter pub get
flutter test
flutter run -d macos
```

Estas instrucciones son experimentales y no han sido verificadas mediante una compilación real. ADB y Python deben estar disponibles en el entorno de ejecución. Android no dispone aún de un adaptador nativo.

## Arquitectura

```mermaid
flowchart TD
 A[Flutter: interfaz compartida] --> B[Perseo y diseño visual]
 A --> C[Puente de lectura]
 C --> D[Python / ADB]
 D --> E[Diagnóstico y catálogo JSON]
 D --> F[Motor de transacciones v2]
 F --> G[Respaldo y restauración experimental]
 A -. Adaptador pendiente .-> H[Android nativo]
```

[Documentación de arquitectura](https://github.com/kaaaweee-hub/perseos-despear-elandroide/blob/feat/flutter-foundation/docs/ARQUITECTURA.md)

## Seguridad

- Selección de paquetes de sistema dentro del catálogo permitido.
- Registro del intento antes de la intervención, estado original y comprobación posterior.
- Restauración v2 con comprobación de identidad y estado exacto; respaldos antiguos requieren revisión manual.
- Recuperación de intentos interrumpidos implementada experimentalmente.
- Las operaciones simultáneas aún requieren protección adicional.
- La GUI no permite modificar paquetes. No hay garantía de recuperación total ni de mejora de rendimiento.

## Hoja de ruta · v0.2 Araucanía Alpha

| Componente | Estado |
|---|---|
| CLI y catálogo inicial | Lectura comprobada en Motorola |
| Restauración v2 | Código publicado, pruebas pendientes |
| Flutter y navegación adaptable | Código publicado |
| Puente ADB de lectura | Integrado, pendiente de ejecución |
| Perseo contextual | Componente con iconos provisionales |
| Pruebas CI | Configuradas, resultados por verificar |
| Icono oficial y paisajes | Integración binaria pendiente |
| Historial gráfico y bloqueo concurrente | Pendientes |
| Instaladores y Android nativo | Pendientes |

## Participa

[Reportar problemas](https://github.com/kaaaweee-hub/perseos-despear-elandroide/issues) · [Desarrollo activo](https://github.com/kaaaweee-hub/perseos-despear-elandroide/tree/feat/flutter-foundation) · [Licencia MIT](LICENSE)

No compartas seriales, huellas completas de firmware ni datos personales en los reportes.

<div align="center">

**PerseOS · Tecnología con identidad propia · La Araucanía, Chile**

</div>
