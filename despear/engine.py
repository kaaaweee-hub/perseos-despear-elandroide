"""Transacciones auditables y restauración por dispositivo."""
from __future__ import annotations
import json
import os
from .catalog import load_profile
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
    with temp.open("w", encoding="utf-8") as stream:
        stream.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        stream.flush()
        os.fsync(stream.fileno())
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
    if not all(info[k] for k in ("serial", "fingerprint", "manufacturer", "model")):
        raise AdbError("Identidad incompleta")
    allowed = {x["id"] for x in catalog if x.get("risk") == "low"}
    if not selected or len(selected) != len(set(selected)) or not set(selected) <= allowed:
        raise ValueError("Selección inválida o fuera del catálogo")
    if not set(selected) <= adb.system_packages():
        raise ValueError("Solo paquetes de sistema presentes")
    entries = []
    for pkg in selected:
        state = adb.package_state(pkg)
        setting = adb.enabled_setting(pkg) if state == "enabled" else None
        if state == "enabled" and setting not in (0, 1):
            raise AdbError("Estado inicial no admitido")
        entries.append({"id": pkg, "original": state, "setting": setting, "result": "pending" if state == "enabled" else "skipped-" + state})
    folder = backup_dir(info["serial"], base)
    path = folder / "transaction.json"
    record = {"format": 2, "device": info, "created_at": utc_now(), "packages": entries}
    save_json(path, record)
    for entry in entries:
        if entry["result"] != "pending":
            continue
        pkg = entry["id"]
        try:
            if adb.enabled_setting(pkg) != entry["setting"] or adb.package_state(pkg) != "enabled":
                raise AdbError("Estado cambiado desde el respaldo")
        except (AdbError, ValueError) as exc:
            entry["result"] = "conflict"
            entry["error"] = str(exc)
            save_json(path, record)
            break
        entry["result"] = "attempting"
        save_json(path, record)
        try:
            adb.set_disabled(pkg)
            entry["result"] = "disabled"
        except (AdbError, ValueError) as exc:
            entry["result"] = "failed"
            entry["error"] = str(exc)
        save_json(path, record)
        if entry["result"] == "failed":
            break
    return folder, record


def restore(adb: ADB, transaction: Path, catalog: list[dict] | None = None) -> dict:
    record = json.loads(transaction.read_text(encoding="utf-8"))
    if record.get("format") != 2 or not isinstance(record.get("packages"), list):
        raise ValueError("Respaldo antiguo o incompatible: requiere revisión manual")
    info = collect_info(adb)
    keys = ("serial", "fingerprint", "manufacturer", "model")
    if not all(info[k] for k in keys) or any(record["device"][k] != info[k] for k in keys):
        raise AdbError("Identidad distinta o incompleta")
    allowed = {x["id"] for x in (catalog if catalog is not None else load_profile(info["manufacturer"])) if x.get("risk") == "low"}
    system = adb.system_packages()
    entries = record["packages"]
    ids = [entry["id"] for entry in entries]
    if len(ids) != len(set(ids)) or not set(ids) <= allowed & system:
        raise ValueError("Respaldo contiene paquetes no autorizados")
    recoverable = {"attempting", "disabled", "failed", "restore-failed"}
    targets = [entry for entry in entries if entry["result"] in recoverable and entry["original"] == "enabled"]
    if any(type(entry["setting"]) is not int or entry["setting"] not in (0, 1) for entry in targets):
        raise ValueError("Estado original inválido")
    for entry in targets:
        try:
            pkg = entry["id"]
            state = adb.enabled_setting(pkg)
            if state == entry["setting"] and adb.package_state(pkg) == "enabled":
                pass
            elif state == 3 and adb.package_state(pkg) == "disabled":
                adb.restore_setting(pkg, entry["setting"])
            else:
                raise AdbError("Estado externo inesperado: no se sobrescribe")
            entry["result"] = "restored"
            entry.pop("restore_error", None)
        except (AdbError, ValueError) as exc:
            entry["result"] = "restore-failed"
            entry["restore_error"] = str(exc)
        save_json(transaction, record)
    return record
