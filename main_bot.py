import sys
from respuestas import generar_respuesta
from logger import mostrar_ultimas


def modo_demo():
    """Probá el bot en la terminal sin necesitar WhatsApp."""
    print()
    print("=" * 50)
    print("   Bot WhatsApp — Ferretería Don José")
    print("   MODO DEMO (terminal)")
    print("=" * 50)
    print("  Escribí mensajes como si fueras un cliente.")
    print("  Escribí 'salir' para terminar.\n")

    while True:
        try:
            entrada = input("  Vos: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n  Bot detenido.")
            break

        if not entrada:
            continue
        if entrada.lower() == "salir":
            print("\n  Bot detenido.")
            break

        respuesta = generar_respuesta(entrada)
        print()
        print("  Bot:")
        for linea in respuesta.split("\n"):
            print(f"    {linea}")
        print()


def modo_whatsapp():
    """Conecta con WhatsApp real via QR."""
    try:
        from bot import iniciar_bot
        iniciar_bot()
    except ImportError as e:
        print(f"\n  ERROR de importación: {e}\n")
        sys.exit(1)
    except Exception as e:
        print(f"\n  ERROR inesperado: {e}\n")
        sys.exit(1)


def modo_logs():
    mostrar_ultimas(20)


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "demo"

    if arg == "demo":
        modo_demo()
    elif arg == "whatsapp":
        modo_whatsapp()
    elif arg == "logs":
        modo_logs()
    else:
        print("\n  Uso:")
        print("    python main.py demo       <- probar en terminal (sin WhatsApp)")
        print("    python main.py whatsapp   <- conectar WhatsApp real via QR")
        print("    python main.py logs       <- ver ultimas conversaciones\n")
