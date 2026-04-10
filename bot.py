import time
from whatsapp_web_py import WhatsApp
from respuestas import generar_respuesta
from logger import registrar

# Números a ignorar (otros bots, grupos, etc.)
IGNORAR_NUMEROS = set()

# Tiempo mínimo entre respuestas al mismo número (segundos)
COOLDOWN = 3
_ultimo_mensaje = {}


def _puede_responder(numero: str) -> bool:
    ahora = time.time()
    ultimo = _ultimo_mensaje.get(numero, 0)
    if ahora - ultimo < COOLDOWN:
        return False
    _ultimo_mensaje[numero] = ahora
    return True


def iniciar_bot():
    print("\n" + "=" * 50)
    print("   Bot de WhatsApp — Ferretería Don José")
    print("=" * 50)
    print("  Iniciando... escaneá el QR con tu WhatsApp")
    print("  (WhatsApp → Dispositivos vinculados → Vincular dispositivo)\n")

    wa = WhatsApp()

    @wa.on_message
    def al_recibir_mensaje(mensaje):
        # Ignorar mensajes propios y de grupos
        if mensaje.from_me:
            return
        if mensaje.is_group:
            return
        if mensaje.sender in IGNORAR_NUMEROS:
            return
        if not _puede_responder(mensaje.sender):
            return

        texto    = mensaje.body or ""
        respuesta = generar_respuesta(texto)

        mensaje.reply(respuesta)
        registrar(mensaje.sender, texto, respuesta)
        print(f"  ✓ Respondido a {mensaje.sender[:15]}...  [{texto[:30]!r}]")

    print("  Bot activo y escuchando mensajes...\n")
    print("  Presioná Ctrl+C para detener.\n")
    wa.run()
