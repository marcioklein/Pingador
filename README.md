# Ping Subred

Herramienta en Python para escanear una subred y listar los hosts que responden a ping. Permite solicitar la cantidad de IPs que desea encontrar y detiene la búsqueda al alcanzar ese número (o al finalizar la subred).

## Características
- Solicita la subred en formato CIDR (ej.: `192.168.1.0/24`).
- Solicita cuántas IPs que respondan desea obtener.
- Muestra el progreso IP por IP.
- Compatible con Windows, macOS y Linux (ajusta los parámetros de `ping` por sistema operativo).

## Requisitos
- Python 3.8+
- Permisos para ejecutar `ping` en el sistema operativo.

## Instalación
No requiere instalación de dependencias externas. Solo asegúrese de tener Python 3 instalado.

Opcional: crear y activar un entorno virtual.

```bash
# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate

# Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## Uso
Ejecute el script desde la terminal:

```bash
python ping_subrede.py
```

Siga las instrucciones interactivas:
1. Ingrese la subred (ej.: `192.168.1.0/24`).
2. Ingrese el número de IPs que desea encontrar que respondan.

Ejemplo de sesión:

```
Ingrese la subred (ej: 192.168.1.0/24) o 'salir' para terminar: 192.168.1.0/24
¿Cuántas IPs que respondan desea obtener? (número entero > 0): 3
Probando 192.168.1.1 ... ✅ ¡Respondió!
Probando 192.168.1.2 ... ❌ Sin respuesta
...
IPs que respondieron:
- 192.168.1.1
- 192.168.1.10
- 192.168.1.50
```

Si la subred no tiene suficientes hosts que respondan, el script informará cuántos encontró.

## Notas sobre compatibilidad
- En Windows se usa: `ping -n 1 -w 1000 <IP>` (timeout ~1s)
- En Unix (macOS/Linux) se usa: `ping -c 1 -W 1 <IP>` (timeout ~1s)

## Estructura del proyecto
```
/
├── ping_subrede.py
└── README.md
```

## Ideas de mejora
- Ejecutar pings en paralelo para acelerar el escaneo.
- Guardar resultados en CSV/JSON.
- Ajustar timeouts y reintentos configurables.
- Filtrar IPs específicas o rangos.

## Licencia
Este proyecto no define una licencia específica. Si planea usarlo o distribuirlo, considere agregar una licencia (por ejemplo, MIT, Apache-2.0).

## Proyecto creado por:
Marcio Klein
https://github.com/marcioklein
Proyecto creado con IA ChatGPT i Windsurf