"""Acceso limitado a Android Debug Bridge sin intérprete de shell local."""
from __future__ import annotations
import re
import shutil
import subprocess
from dataclasses import dataclass

PACKAGE_RE = re.compile(r"^[a-zA-Z_][\w]*(?:\.[a-zA-Z_][\w]*)+$")


class AdbError(RuntimeError):
    """ADB devolvió un error o la conexión no está disponible."""


@dataclass(frozen=True)
class Device:
    serial: str
    status: str


class ADB:
    def __init__(self, serial: str | None = None, executable: str = "adb"):
        self.executable = shutil.which(executable)
        if not self.executable:
            raise AdbError("ADB no está instalado o no aparece en PATH.")
        self.serial = serial

    def run(self, *args: str, timeout: int = 25) -> str:
        cmd = [self.executable]
        if self.serial:
            cmd += ["-s", self.serial]
        cmd.extend(args)
        try:
            completed = subprocess.run(cmd, stdin=subprocess.DEVNULL,
                                       stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                       text=True, timeout=timeout, check=False)
        except subprocess.TimeoutExpired as exc:
            raise AdbError(f"Tiempo de espera agotado: {args[0] if args else 'adb'}") from exc
        if completed.returncode:
            raise AdbError((completed.stderr or completed.stdout).strip() or "ADB falló")
        return completed.stdout.strip()

    def devices(self) -> list[Device]:
        raw = self.run("devices")
        result = []
        for line in raw.splitlines()[1:]:
            fields = line.strip().split()
            if len(fields) >= 2:
                result.append(Device(fields[0], fields[1]))
        return result

    def require_device(self) -> str:
        devices = self.devices()
        authorized = [d for d in devices if d.status == "device"]
        if not self.serial:
            if len(authorized) != 1:
                raise AdbError("Conecta un único Android autorizado o indica --serial. Dispositivos: " +
                               ", ".join(f"{d.serial} ({d.status})" for d in devices))
            self.serial = authorized[0].serial
        if not any(d.serial == self.serial and d.status == "device" for d in devices):
            raise AdbError("El dispositivo seleccionado no está autorizado o está desconectado.")
        return self.serial

    def shell(self, *args: str) -> str:
        return self.run("shell", *args)

    def property(self, name: str) -> str:
        return self.shell("getprop", name)

    def packages(self, disabled: bool = False) -> set[str]:
        flag = "-d" if disabled else "-e"
        raw = self.shell("pm", "list", "packages", flag, "--user", "0")
        return {line.removeprefix("package:").strip()
                for line in raw.splitlines() if line.startswith("package:")}

    def package_state(self, package: str) -> str:
        if not PACKAGE_RE.fullmatch(package):
            raise ValueError(f"Nombre de paquete inválido: {package}")
        enabled = self.packages()
        disabled = self.packages(disabled=True)
        if package in enabled:
            return "enabled"
        if package in disabled:
            return "disabled"
        return "absent"

    def set_disabled(self, package: str) -> str:
        if not PACKAGE_RE.fullmatch(package):
            raise ValueError("Nombre de paquete inválido")
        result = self.shell("pm", "disable-user", "--user", "0", package)
        if self.package_state(package) != "disabled":
            raise AdbError(f"Android no confirmó la desactivación de {package}: {result}")
        return result

    def restore_state(self, package: str, original: str) -> str:
        if not PACKAGE_RE.fullmatch(package):
            raise ValueError("Nombre de paquete inválido")
        action = "enable" if original == "enabled" else "disable-user"
        if original not in {"enabled", "disabled"}:
            raise ValueError("Estado original inválido")
        args = ["pm", action, "--user", "0", package]
        return self.shell(*args)

    def system_packages(self) -> set[str]:
        raw = self.shell("pm", "list", "packages", "-s", "--user", "0")
        return {line.removeprefix("package:").strip() for line in raw.splitlines() if line.startswith("package:")}

    def enabled_setting(self, package: str) -> int:
        if not PACKAGE_RE.fullmatch(package):
            raise ValueError("Nombre de paquete inválido")
        raw = self.shell("dumpsys", "package", package)
        matches = re.findall(r"(?m)^\s*User 0:.*?\benabled=(\d+)\b", raw)
        if len(matches) != 1:
            raise AdbError("Estado original indeterminado")
        return int(matches[0])

    def restore_setting(self, package: str, original: int) -> None:
        if not PACKAGE_RE.fullmatch(package) or type(original) is not int or original not in (0, 1):
            raise ValueError("Estado original no admitido")
        self.shell("pm", "default-state" if original == 0 else "enable", "--user", "0", package)
        if self.enabled_setting(package) != original or self.package_state(package) != "enabled":
            raise AdbError("Android no confirmó la restauración exacta")
