import json
import unicodedata


def _cargar_config(path: str = "config.json") -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _normalizar(texto: str) -> str:
    """Minúsculas y sin tildes para comparar palabras clave."""
    texto = texto.lower().strip()
    return "".join(
        c for c in unicodedata.normalize("NFD", texto)
        if unicodedata.category(c) != "Mn"
    )


def _detectar_intencion(texto: str, palabras_clave: dict) -> str:
    texto_norm = _normalizar(texto)
    for intencion, palabras in palabras_clave.items():
        for palabra in palabras:
            if _normalizar(palabra) in texto_norm:
                return intencion
    # Detectar opciones numéricas del menú
    if texto.strip() == "1": return "horarios"
    if texto.strip() == "2": return "precios"
    if texto.strip() == "3": return "ubicacion"
    if texto.strip() == "4": return "contacto"
    if texto.strip() == "0": return "despedida"
    return "desconocido"


def generar_respuesta(mensaje: str, config_path: str = "config.json") -> str:
    cfg      = _cargar_config(config_path)
    negocio  = cfg["negocio"]
    mensajes = cfg["mensajes"]
    menu     = mensajes["menu"]

    intencion = _detectar_intencion(mensaje, cfg["palabras_clave"])

    if intencion == "saludo":
        return mensajes["bienvenida"].format(
            nombre=negocio["nombre"], menu=menu
        )

    elif intencion == "horarios":
        h = negocio["horarios"]
        return (
            f"🕐 *Horarios de atención — {negocio['nombre']}*\n\n"
            f"📅 Lunes a viernes: {h['lunes_viernes']}\n"
            f"📅 Sábados: {h['sabado']}\n"
            f"📅 Domingos: {h['domingo']}\n\n"
            f"¿En qué más te puedo ayudar?\n\n{menu}"
        )

    elif intencion == "precios":
        return cfg["precios"]["info"].format(
            telefono=negocio["telefono"]
        ) + f"\n\n¿En qué más te puedo ayudar?\n\n{menu}"

    elif intencion == "ubicacion":
        return (
            f"📍 *¿Cómo llegar a {negocio['nombre']}?*\n\n"
            f"🏠 {negocio['direccion']}\n\n"
            f"🗺️ Ver en Google Maps:\n{negocio['maps_url']}\n\n"
            f"¿En qué más te puedo ayudar?\n\n{menu}"
        )

    elif intencion == "contacto":
        return (
            f"📞 *Datos de contacto — {negocio['nombre']}*\n\n"
            f"📱 Teléfono: {negocio['telefono']}\n"
            f"📧 Email: {negocio['email']}\n\n"
            f"¿En qué más te puedo ayudar?\n\n{menu}"
        )

    elif intencion == "despedida":
        return mensajes["despedida"]

    else:
        return mensajes["no_entiendo"].format(menu=menu)
