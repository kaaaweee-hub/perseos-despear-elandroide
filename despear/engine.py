"""Transacciones auditables y restauración por dispositivo."""
from __future__ import annotations
import json
from datetime import datetime, timezone
from pathlib import Path
from .adb import ADB, AdbError


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def sanitize_serial(serial: str) -> str:
    return "".join(c if c.isalnum() or c in "-_" else "_" for c in serial)


def backup_dir(serial: str, base: Path | None = None) -> Path:
    root = base if base is not None else Path.home() / ".despear" / "backups"
    folder = root / sanitize_serial(serial) / datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    folder.mkdir(parents=True, exist_ok=False)
    return folder


def save_json(path: Path, data: dict) -> None:
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temp.replace(path)


def collect_info(adb: ADB) -> dict:
    adb.require_device()
    return {
        "serial": adb.serial,
        "manufacturer": adb.property("ro.product.manufacturer"),
        "model": adb.property("ro.product.model"),
        "android": adb.property("ro.build.version.release"),
        "sdk": adb.property("ro.build.version.sdk"),
        "fingerprint": adb.property("ro.build.fingerprint"),
        "collected_at": utc_now(),
    }


def apply(adb: ADB, selected: list[str], catalog: list[dict], base: Path | None = None) -> tuple[Path, dict]:
    info = collect_info(adb)
    allowed = {x["id"]: x for x in catalog if x.get("risk") == "low"}
    if not selected:
        raise ValueError("No hay paquetes seleccionados")
    if len(selected) != len(set(selected)):
        raise ValueError("Hay paquetes repetidos")
    unknown = [x for x in selected if x not in allowed]
    if unknown:
        raise ValueError("Fuera del catálogo conservador: " + ", ".join(unknown))
    folder = backup_dir(info["serial"], base)
    states = {pkg: adb.package_state(pkg) for pkg in selected}
    record = {"format": 1, "device": info, "created_at": utc_now(),
              "packages": [{"id": pkg, "original": states[pkg], "result": "pending"} for pkg in selected]}
    save_json(folder / "transaction.json", record)
    for entry in record["packages"]:
        pkg = entry["id"]
        if entry["original"] != "enabled":
            entry["result"] = "skipped-" + entry["original"]
        else:
            try:
                adb.set_disabled(pkg)
                entry["result"] = "disabled"
            except (AdbError, ValueError) as exc:
                entry["result"] = "failed"
                entry["error"] = str(exc)
        save_json(folder / "transaction.json", record)
    return folder, record


def restore(adb: ADB, transaction: Path) -> dict:
    record = json.loads(transaction.read_text(encoding="utf-8"))
    if record.get("format") != 1 or not isinstance(record.get("packages"), list):
        raise ValueError("Formato de respaldo incompatible")
    adb.require_device()
    current_fingerprint = adb.property("ro.build.fingerprint")
    if record["device"]["serial"] != adb.serial or record["device"]["fingerprint"] != current_fingerprint:
        raise AdbError("Dispositivo o firmware distinto al del respaldo; restauración detenida")
    for entry in record["packages"]:
        if entry["result"] not in {"disabled", "restored", "restore-failed"}:
            continue
        if entry["original"] != "enabled":
            continue
        try:
            if adb.package_state(entry["id"]) == "absent":
                raise AdbError("Paquete ya no instalado")
            adb.restore_state(entry["id"], "enabled")
            if adb.package_state(entry["id"]) != "enabled":
                raise AdbError("Android no confirmó la restauración")
            entry["result"] = "restored"
            entry.pop("restore_error", None)
        except (AdbError, ValueError) as exc:
            entry["result"] = "restore-failed"
            entry["restore_error"] = str(exc)
        save_json(transaction, record)
    return record
