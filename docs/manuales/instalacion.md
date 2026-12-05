# Instalación y diagnóstico

## 🚀 Inicio rápido

La rama principal contiene esta presentación. El código experimental está en [feat/alpha-adb-engine](https://github.com/kaaaweee-hub/perseos-despear-elandroide/tree/feat/alpha-adb-engine).

### 1. Preparar el computador

Instala [Python 3.10 o superior](https://www.python.org/downloads/), Git y [Android SDK Platform Tools](https://developer.android.com/tools/releases/platform-tools).

| Sistema | Instalación de ADB |
|---|---|
| macOS | `brew install android-platform-tools` si tienes Homebrew |
| Windows | Descargar Platform Tools y agregar su carpeta a PATH |
| Linux Mint / Ubuntu | `sudo apt install adb` |

### 2. Preparar Android

En Ajustes, busca el número de compilación y pulsa siete veces para activar las opciones de desarrollador. Activa depuración USB, conecta el cable y autoriza únicamente tu computador de confianza. La ubicación de estos ajustes varía según el fabricante.

### 3. Ejecutar el diagnóstico

```bash
git clone -b feat/alpha-adb-engine https://github.com/kaaaweee-hub/perseos-despear-elandroide.git
cd perseos-despear-elandroide
python3 -m despear devices
python3 -m despear diagnose
python3 -m despear list
```

En Windows utiliza `py -3` en lugar de `python3` si corresponde. Si hay varios dispositivos, utiliza `python3 -m despear --serial IDENTIFICADOR list`.

Estos comandos son de solo lectura. No desactivan aplicaciones.

### 4. Interpretar el catálogo

| Estado | Significado |
|---|---|
| ACTIVO | Paquete habilitado |
| DESACTIVADO | Paquete ya deshabilitado |
| AUSENTE | Paquete no detectado |

Cada entrada explica su función y las posibles consecuencias de desactivarla. No todos los paquetes opcionales son innecesarios para todas las personas.

