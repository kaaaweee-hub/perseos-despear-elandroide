<div align="center">

# 🇨🇱 PerseOS · Despear ElAndroide

### Sacándole los peos que los fabricantes le dejan a tu Android.

**Una herramienta chilena de debloat Android, sin root y con restauración.**

`ADB` · `Python` · `macOS` · `Windows` · `Linux` · `Código abierto`

**Versión experimental: `0.1.0-alpha.1`**

</div>

---

## ¿Qué es esto?

Los fabricantes instalan servicios promocionales, aplicaciones opcionales y componentes que no todas las personas necesitan. **Despear ElAndroide** permite inspeccionar el dispositivo, elegir paquetes específicos y desactivarlos para el usuario principal mediante Android Debug Bridge (ADB).

No promete milagros: desactivar una aplicación poco utilizada **no garantiza** que aumente la batería o la velocidad. Su principal objetivo es devolver el control a quien usa el teléfono.

## Lo que ya funciona en la versión Alpha

- ✅ Detectar teléfonos autorizados por ADB, incluyendo múltiples dispositivos.
- ✅ Mostrar fabricante, modelo, versión de Android y memoria disponible.
- ✅ Listar candidatos habilitados de un catálogo conservador.
- ✅ Desactivar únicamente paquetes elegidos, con confirmación explícita.
- ✅ Crear una transacción JSON de respaldo con resultado por paquete.
- ✅ Restaurar cambios y comprobar que Android los aplicó.
- ✅ Omitir paquetes inexistentes o previamente desactivados.
- ✅ No modificar preferencias de pantalla, energía ni aplicaciones personales.

**Todavía no hay interfaz gráfica, instaladores, compatibilidad universal comprobada ni análisis profundo de consumo.** El primer perfil es Motorola y está marcado como experimental.

## Preparación

1. Instala **Android SDK Platform Tools** (`adb`) desde la documentación oficial de Android.
2. Activa las opciones de desarrollador y la depuración USB de tu teléfono.
3. Conecta el teléfono y autoriza la huella del computador en su pantalla.
4. Instala Python 3.10 o superior.

En macOS con Homebrew puedes instalar ADB con `brew install android-platform-tools`.

## Ejecutar desde el código fuente

```bash
git clone https://github.com/kaaaweee-hub/perseos-despear-elandroide.git
cd perseos-despear-elandroide
python3 -m despear devices
python3 -m despear diagnose
python3 -m despear list
```

Si hay más de un dispositivo, añade `--serial IDENTIFICADOR` antes del subcomando:

```bash
python3 -m despear --serial IDENTIFICADOR list
```

### Despear un paquete

Revisa el catálogo y la funcionalidad del paquete antes de hacerlo. Este ejemplo afecta a **Google TV**, solo si aparece en el catálogo y está instalado:

```bash
python3 -m despear apply com.google.android.videos --confirm
```

La herramienta guarda un respaldo en `~/.despear/backups/<serial>/<fecha>/transaction.json` e imprime su ubicación exacta.

### Restaurar

```bash
python3 -m despear restore /RUTA/EXACTA/transaction.json --confirm
```

La restauración exige el mismo dispositivo y firmware usado durante el respaldo. La operación vuelve a habilitar los paquetes desactivados por esa transacción; no recupera datos borrados por otras herramientas.

## Filosofía PerseOS

**La persona manda.** Ninguna intervención automática, paquetes protegidos intactos, respaldos verificables y lenguaje claro sobre lo que cambia. Nada de modificar los Hz de pantalla porque sí. Nada de supuestas optimizaciones mágicas.

## Desarrollo y pruebas

```bash
python3 -m unittest discover -s tests -v
```

- [Límites de seguridad y recuperación](docs/SEGURIDAD.md)
- [Perfil experimental Motorola](profiles/motorola.json)
- [Perfil general](profiles/general.json)

## Próximas versiones

Interfaz gráfica en español, elección visual de paquetes, perfiles Samsung/Xiaomi/Pixel tras validación, informes de actividad y paquetes descargables para macOS, Windows y Linux.

## Participa

Puedes abrir *issues* para describir paquetes problemáticos, aportar pruebas por fabricante o solicitar soporte para modelos. No publiques números de serie, identificadores únicos, huellas de firmware completas ni informes con datos personales.

## Licencia

MIT. Proyecto independiente del ecosistema **PerseOS**, desarrollado en Chile 🇨🇱.
