import os
from datetime import datetime

LOG_PATH = "conversaciones.log"


def registrar(numero: str, mensaje_recibido: str, respuesta_enviada: str):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linea = (
        f"[{timestamp}] "
        f"DE: {numero} | "
        f"RECIBIDO: {mensaje_recibido.strip()!r} | "
        f"RESPONDIDO: {respuesta_enviada[:60].strip()!r}...\n"
    )
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(linea)


def mostrar_ultimas(n: int = 10):
    if not os.path.exists(LOG_PATH):
        print("  No hay conversaciones registradas aún.")
        return
    with open(LOG_PATH, "r", encoding="utf-8") as f:
        lineas = f.readlines()
    ultimas = lineas[-n:]
    print(f"\n  Últimas {len(ultimas)} conversaciones:\n")
    for l in ultimas:
        print(f"  {l.rstrip()}")
