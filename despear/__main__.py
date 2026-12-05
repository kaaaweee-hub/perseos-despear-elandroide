"""Entrada CLI: python -m despear"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from . import __version__
from .adb import ADB, AdbError
from .catalog import load_profile
from .engine import apply, collect_info, restore


def main() -> int:
    parser = argparse.ArgumentParser(prog="despear", description="PerseOS Despear ElAndroide · sin root")
    parser.add_argument("--serial", help="Serial de ADB cuando hay varios dispositivos")
    parser.add_argument("--version", action="version", version=__version__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("devices", help="Listar dispositivos ADB")
    sub.add_parser("diagnose", help="Diagnóstico de solo lectura")
    sub.add_parser("list", help="Mostrar candidatos de bajo riesgo detectados")
    action = sub.add_parser("apply", help="Desactivar paquetes permitidos con respaldo")
    action.add_argument("packages", nargs="+", help="IDs exactos del catálogo")
    action.add_argument("--confirm", action="store_true", help="Confirmación explícita de cambios")
    undo = sub.add_parser("restore", help="Restaurar una transacción")
    undo.add_argument("transaction", type=Path, help="Ruta completa del transaction.json")
    undo.add_argument("--confirm", action="store_true", help="Confirmación explícita de restauración")
    args = parser.parse_args()
    try:
        adb = ADB(serial=args.serial)
        if args.command == "devices":
            for device in adb.devices():
                print(f"{device.serial}\t{device.status}")
            return 0
        info = collect_info(adb)
        if args.command == "diagnose":
            print(json.dumps(info, indent=2, ensure_ascii=False))
            print("\nMemoria (kilobytes, lectura):")
            output = adb.shell("cat", "/proc/meminfo")
            for line in output.splitlines():
                if line.startswith(("MemTotal:", "MemAvailable:", "SwapTotal:", "SwapFree:")):
                    print(line)
            return 0
        catalog = load_profile(info["manufacturer"])
        if args.command == "list":
            enabled = adb.packages()
            disabled = adb.packages(disabled=True)
            print(f"{info['manufacturer']} {info['model']} · Android {info['android']}")
            counts = {"ACTIVO": 0, "DESACTIVADO": 0, "AUSENTE": 0}
            for item in catalog:
                package = item["id"]
                state = "ACTIVO" if package in enabled else "DESACTIVADO" if package in disabled else "AUSENTE"
                counts[state] += 1
                print(f"[{state}] {item['name']} ({package})")
                print(f"  {item['impact']}")
            print("Resumen:", ", ".join(f"{k}: {v}" for k, v in counts.items()))
            return 0
        if not args.confirm:
            parser.error("Operación modificadora: agrega --confirm tras revisar los paquetes")
        if args.command == "apply":
            print("Se desactivarán SOLO los paquetes seleccionados que estén activos:")
            for package in args.packages:
                print(" -", package)
            folder, record = apply(adb, args.packages, catalog)
            for entry in record["packages"]:
                print(entry["id"], entry["result"])
            print("Respaldo:", folder / "transaction.json")
            return 1 if any(x["result"] in {"failed", "conflict", "pending", "attempting"} for x in record["packages"]) else 0
        if args.command == "restore":
            outcome = restore(adb, args.transaction)
            for entry in outcome["packages"]:
                print(entry["id"], entry["result"])
            return 1 if any(x["result"] == "restore-failed" for x in outcome["packages"]) else 0
    except (AdbError, ValueError, OSError, json.JSONDecodeError, KeyError) as exc:
        print("ERROR:", exc)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
