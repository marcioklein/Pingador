import ipaddress
import platform
import subprocess

def ping(ip):
    """
    Hace ping a una IP. Devuelve True si responde.
    """
    sistema = platform.system().lower()

    if sistema == "windows":
        comando = ["ping", "-n", "1", "-w", "1000", str(ip)]
    else:
        comando = ["ping", "-c", "1", "-W", "1", str(ip)]

    try:
        resultado = subprocess.run(
            comando,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        return resultado.returncode == 0
    except Exception:
        return False


def probar_subred(subred, cantidad):
    """
    Prueba las IPs de una subred hasta encontrar alguna que responda al ping.
    """
    red = ipaddress.ip_network(subred, strict=False)
    sistema = platform.system().lower()

    usa_emoji = sistema != "windows"

    encontrados = []
    for ip in red.hosts():
        print(f"Probando {ip} ...", end=" ")
        if ping(ip):
            if usa_emoji:
                print("✅ ¡Respondió!")
            else:
                print("OK - ¡Respondió!")
            encontrados.append(ip)
            if len(encontrados) >= cantidad:
                break
        else:
            if usa_emoji:
                print("❌ Sin respuesta")
            else:
                print("Falló - Sin respuesta")

    if not encontrados:
        print("Ningún host respondió.")
    return encontrados


if __name__ == "__main__":
    while True:
        subred = input("\nIngrese la subred (ej: 192.168.1.0/24) o 'salir' para terminar: ").strip()
        if subred.lower() in ["salir", "exit", "quit"]:
            print("Cerrando el programa...")
            break

        try:
            while True:
                entrada = input("¿Cuántas IPs que respondan desea obtener? (número entero > 0): ").strip()
                try:
                    cantidad = int(entrada)
                    if cantidad > 0:
                        break
                    else:
                        print("Por favor, ingrese un número mayor que cero.")
                except ValueError:
                    print("Entrada inválida. Ingrese un número entero.")

            ips_respondieron = probar_subred(subred, cantidad)
            if ips_respondieron:
                print("\nIPs que respondieron:")
                for ip in ips_respondieron:
                    print(f"- {ip}")
                if len(ips_respondieron) < cantidad:
                    print(f"\nSolo {len(ips_respondieron)} IP(s) respondieron dentro de la subred indicada.")
            else:
                print("\nNingún host de la subred respondió al ping.")
        except ValueError:
            print("❌ Subred inválida, intente de nuevo.")
