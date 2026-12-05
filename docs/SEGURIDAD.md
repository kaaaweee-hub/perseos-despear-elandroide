# Seguridad y límites

**Estado: alpha experimental.** No todos los paquetes preinstalados son prescindibles y los fabricantes pueden modificar dependencias entre versiones. En este proyecto, “riesgo bajo” no significa riesgo cero.

- El motor no ejecuta `pm uninstall`, no modifica particiones ni requiere root.
- Ningún cambio se realiza sin `apply ... --confirm` o `restore ... --confirm`.
- Solo se desactivan paquetes presentes en un catálogo de allowlist y elegidos explícitamente.
- Si un paquete está protegido o falta, se documenta el resultado; no se fuerza.
- Cada intervención genera `transaction.json` con estado original, dispositivo y resultado por paquete.
- La restauración exige mismo serial y misma huella de firmware; no es un respaldo de aplicaciones/datos.
- Si se interrumpe el proceso, consultar la transacción e intentar restaurar desde ella.
- No cambiar tasas de refresco, animaciones, potencia, procesos en segundo plano o ajustes personales.
- No se recogen datos ni se contactan servicios externos desde la herramienta.
- No se garantiza aumento de velocidad, autonomía o memoria libre.

## Recuperación

En terminal, desde la raíz del repositorio:

```bash
python3 -m despear --serial SERIAL restore /ruta/a/transaction.json --confirm
```

Para un paquete protegido, la herramienta informa del fallo sin recurrir a root ni manipulación de permisos.
