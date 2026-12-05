"""Perfiles conservadores. La presencia de un paquete no implica que sea seguro desactivarlo."""
from __future__ import annotations
import json
from pathlib import Path


def load_profile(manufacturer: str) -> list[dict]:
    base = Path(__file__).resolve().parent.parent / "profiles"
    result: list[dict] = []
    for name in ("general", "motorola" if "motorola" in manufacturer.lower() else ""):
        if not name:
            continue
        path = base / f"{name}.json"
        if path.exists():
            content = json.loads(path.read_text(encoding="utf-8"))
            result.extend(content["packages"])
    return list({p["id"]: p for p in result}.values())
