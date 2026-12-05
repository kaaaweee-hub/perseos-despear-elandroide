<div align="center">

<img src="docs/assets/logo.webp" alt="PerseOS Despear ElAndroide" width="440">

**Sacándole los peos que los fabricantes le dejan a tu Android.**

![Alpha](https://img.shields.io/badge/estado-ALPHA-e4a34b?style=flat-square)
![MIT](https://img.shields.io/badge/licencia-MIT-3DDC84?style=flat-square)
![Chile](https://img.shields.io/badge/hecho_en-Chile-244c91?style=flat-square)

[Inicio rápido](#inicio-rápido) · [Manual](docs/manuales/instalacion.md) · [FAQ](docs/manuales/preguntas-frecuentes.md) · [Código Alpha](https://github.com/kaaaweee-hub/perseos-despear-elandroide/tree/feat/alpha-adb-engine)

</div>

---

## Tu Android. Tus decisiones.

Herramienta chilena de código abierto para identificar aplicaciones preinstaladas y administrar paquetes Android mediante ADB. Perseo, nuestro pug digital, representa una filosofía simple: **tú eliges qué conservar**.

| Sin root | Sin trucos | Con control |
| :---: | :---: | :---: |
| ADB estándar | Sin cambios arbitrarios de pantalla o energía | Selección explícita de paquetes |

> [!IMPORTANT]
> Alpha experimental. Diagnóstico y catálogo comprobados en un Motorola real. Intervención y restauración todavía pendientes de validación física. Usa únicamente diagnóstico en tu teléfono cotidiano.

## Conoce a Perseo

<img src="docs/assets/logo.webp" alt="Perseo, mascota oficial" width="180" align="right">

Perseo es nuestro pug digital, inspirado en un perrito real de diez años, regalón, mañoso y con sus características canitas. Su identidad visual pertenece al universo retro de PerseOS.

En la futura aplicación, Perseo acompañará al usuario con mensajes contextuales:

| Momento | Mensaje de Perseo |
|---|---|
| Diagnóstico | Olfateando los paquetes de tu Android… |
| Selección | Tú decides qué se queda. |
| Advertencia | ¡Ojo! Este paquete puede afectar una función que utilizas. |
| Respaldo | Guardemos el estado antes de cambiar algo. |
| Restauración | Revisemos qué cambios podemos revertir. |

Estos mensajes son una propuesta de interfaz; el asistente aún no está implementado.

<br clear="all">

## Inicio rápido

Requisitos: Git, Python 3.10+, [ADB](https://developer.android.com/tools/releases/platform-tools) y depuración USB autorizada.

```bash
git clone -b feat/alpha-adb-engine https://github.com/kaaaweee-hub/perseos-despear-elandroide.git
cd perseos-despear-elandroide
python3 -m despear devices
python3 -m despear diagnose
python3 -m despear list
```

<details>
<summary>Instalar ADB en macOS, Windows o Linux</summary>

- macOS: `brew install android-platform-tools`
- Windows: descarga Platform Tools y añade su carpeta a PATH; usa `py -3` si corresponde.
- Linux Mint / Ubuntu: `sudo apt install adb`

[Manual completo](docs/manuales/instalacion.md)

</details>

## Compatibilidad

| Dispositivo | Estado |
|---|---|
| Motorola Edge 40 Neo · Android 15 | Diagnóstico y catálogo validados |
| Otros Motorola | Perfil experimental |
| Samsung, Xiaomi, Pixel y otros | Pendientes de validación |

## Cómo funciona

```mermaid
flowchart LR
 A[Conectar] --> B[Diagnosticar] --> C[Consultar catálogo]
 C --> D[Seleccionar y confirmar] --> E[Registrar e intervenir] --> F[Verificar]
```

Las últimas tres etapas son experimentales. No se garantiza una mejora de rendimiento o autonomía.

## Desarrollo

| Etapa | Estado |
|---|---|
| Motor ADB y catálogo | Implementados |
| Restauración robusta | Pendiente |
| Interfaz gráfica con Perseo | Planificada |
| Perfiles adicionales | Planificados |
| Instaladores multiplataforma | Planificados |

[Historial](CHANGELOG.md) · [Seguridad](SECURITY.md) · [Contribuir](CONTRIBUTING.md) · [Reportar un problema](https://github.com/kaaaweee-hub/perseos-despear-elandroide/issues)

---

<div align="center">

**PerseOS · Tecnología con identidad propia 🇨🇱**

[Licencia MIT](LICENSE)

</div>
