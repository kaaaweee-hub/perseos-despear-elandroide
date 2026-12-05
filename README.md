<!-- PERSEOS-BRANDING -->
<div align="center">
  <img src="docs/assets/logo.webp"
       alt="PerseOS Despear ElAndroide"
       width="680">
</div>

<div align="center">

# 🐾 PerseOS
# DESPEAR ELANDROIDE

**Sacándole los peos que los fabricantes le dejan a tu Android.**

![Estado](https://img.shields.io/badge/estado-Alpha-orange?style=flat-square)
![Licencia](https://img.shields.io/badge/licencia-MIT-green?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square)
![ADB](https://img.shields.io/badge/Android-ADB-3DDC84?style=flat-square)
![Chile](https://img.shields.io/badge/Hecho_en-Chile-red?style=flat-square)

**Sin root · Sin publicidad propia · Sin optimizaciones mágicas**

[Probar la Alpha](#-inicio-rápido) · [Compatibilidad](#-compatibilidad) · [Seguridad](#-seguridad-y-restauración) · [Desarrollo](https://github.com/kaaaweee-hub/perseos-despear-elandroide/pull/1)

</div>

---

## 🇨🇱 Un Android más tuyo

Despear ElAndroide es una herramienta de código abierto del ecosistema PerseOS, desarrollada en Chile para recuperar el control sobre las aplicaciones preinstaladas en teléfonos Android.

Su mascota es **Perseo**, un pug digital inspirado en los videojuegos de 16 bits. Su misión: ayudar a identificar y retirar del funcionamiento cotidiano aquellos componentes que no necesitas, sin decidir por ti.

El proyecto nace de intervenciones reales sobre un Motorola Edge 40 Neo. No es un limpiador de RAM ni una aplicación que promete acelerar cualquier teléfono: utiliza Android Debug Bridge (ADB) para consultar y administrar paquetes.

> **Alpha experimental:** la detección, diagnóstico y lectura del catálogo fueron comprobados en un Motorola real. La desactivación y restauración del nuevo motor todavía requieren validación física. No existe aún un instalador ni una versión estable.

## ✨ Qué ofrece

| Función | Estado |
|---|---|
| Detección de varios dispositivos ADB | Probada en macOS |
| Diagnóstico de modelo, Android y memoria | Probado en Motorola |
| Catálogo con descripción y consecuencias | Probado en Motorola |
| Estados activo, desactivado y ausente | Probados |
| Desactivación explícita de paquetes permitidos | Implementada; validación física pendiente |
| Registro JSON de intervenciones | Implementado; validación física pendiente |
| Restauración | Implementación experimental; revisión pendiente |
| Interfaz gráfica, instaladores y landing público | Planificados |

## 🧭 Cómo funciona

```mermaid
flowchart TD
 A[Conectar Android por ADB] --> B[Seleccionar dispositivo]
 B --> C[Diagnóstico de solo lectura]
 C --> D[Consultar catálogo y consecuencias]
 D --> E{¿Deseas intervenir?}
 E -->|No| F[Finalizar sin cambios]
 E -->|Sí| G[Confirmar paquetes]
 G --> H[Registrar estado previo]
 H --> I[Desactivar y verificar]
 I --> J[Consultar resultados y respaldo]
 J --> K[Restauración si corresponde]
```

## 📱 Compatibilidad

| Fabricante | Diagnóstico | Perfil |
|---|---|---|
| Motorola Edge 40 Neo / Android 15 | Validado | Experimental |
| Otros Motorola | Por validar | Experimental |
| Samsung | Por validar | Pendiente |
| Xiaomi / Redmi / POCO | Por validar | Pendiente |
| Google Pixel | Por validar | Pendiente |
| OPPO / Realme / OnePlus | Por validar | Pendiente |
| Honor / Vivo | Por validar | Pendiente |

El motor utiliza ADB estándar, pero cada fabricante y firmware puede tener dependencias diferentes. No existe una lista universal de paquetes seguros.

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

## 🧪 Validación real

En macOS Apple Silicon, con Motorola Edge 40 Neo y Android 15 (SDK 35), el catálogo detectó ocho paquetes previamente desactivados, sin candidatos activos ni ausentes. Esto valida la clasificación, no demuestra que el nuevo motor los haya desactivado ni que exista una mejora de autonomía.

## 🛡 Seguridad y restauración

- No requiere root ni desbloquear el bootloader.
- No utiliza desinstalación de paquetes ni modifica particiones.
- No cambia tasas de refresco, animaciones ni preferencias energéticas.
- Las operaciones modificadoras requieren selección y confirmación explícitas.
- El respaldo actual registra estados habilitado/deshabilitado, no datos de aplicaciones.
- La recuperación ante interrupciones y la restauración exacta del estado original de Android requieren mejoras antes de distribuir la aplicación.

Por ahora recomendamos utilizar exclusivamente los comandos de diagnóstico en dispositivos de uso cotidiano. Consulta la [documentación de seguridad experimental](https://github.com/kaaaweee-hub/perseos-despear-elandroide/blob/feat/alpha-adb-engine/docs/SEGURIDAD.md). Desactiva la depuración USB cuando termines.

## 🗺 Hoja de ruta

- [x] Motor ADB y diagnóstico básico
- [x] Catálogo inicial y clasificación en dispositivo real
- [ ] Restauración robusta y pruebas de interrupción
- [ ] Interfaz gráfica en español con Perseo
- [ ] Perfiles adicionales por fabricante
- [ ] Auditoría de actividad y consumo
- [ ] Instaladores macOS, Windows y Linux
- [ ] Landing público y lanzamiento estable

## 🧑‍💻 Participa

¿Quieres aportar información de un fabricante, reportar un error o proponer una mejora? Abre un [issue](https://github.com/kaaaweee-hub/perseos-despear-elandroide/issues). Incluye modelo, versión Android, identificador del paquete y comportamiento observado. No compartas seriales, huellas completas de firmware ni registros personales.

El desarrollo activo está en el [Pull Request #1](https://github.com/kaaaweee-hub/perseos-despear-elandroide/pull/1).

## 📄 Licencia

[MIT](LICENSE). Proyecto independiente, sin afiliación oficial con Google ni los fabricantes de teléfonos.

---

<div align="center">

**PerseOS · Tecnología con identidad propia 🇨🇱**

*Tu Android. Tus decisiones.*

</div>
