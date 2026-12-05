"""Instala iconos oficiales desde el paquete ZIP aprobado por el propietario."""
from pathlib import Path
import zipfile
import sys
import shutil
import tempfile

root = Path(__file__).resolve().parents[1]
with zipfile.ZipFile(sys.argv[1]) as z:
    with tempfile.TemporaryDirectory() as temp:
        stage = Path(temp)
        mapping = {
            "original.webp": root / "assets" / "branding" / "original.webp",
            "app.png": root / "assets" / "branding" / "app.png",
            "app.ico": root / "windows" / "runner" / "resources" / "app_icon.ico",
            "app.icns": root / "assets" / "branding" / "app.icns",
        }
        for density in ("mdpi", "hdpi", "xhdpi", "xxhdpi", "xxxhdpi"):
            name = f"android/mipmap-{density}/ic_launcher.png"
            mapping[name] = root / "android" / "app" / "src" / "main" / "res" / f"mipmap-{density}" / "ic_launcher.png"
        for name in mapping:
            (stage / Path(name).name).parent.mkdir(parents=True, exist_ok=True)
            if name not in z.namelist():
                raise ValueError(f"Falta {name}")
        for name, target in mapping.items():
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(z.read(name))
print("Recursos instalados. macOS requiere configurar AppIcon en el proyecto nativo.")
