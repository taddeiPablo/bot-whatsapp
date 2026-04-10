# 🤖 Bot de WhatsApp para PyMEs

Bot de atención automática por WhatsApp desarrollado en Python. Responde preguntas frecuentes de clientes las 24 horas sin intervención humana — horarios, precios, ubicación y contacto.

> Desarrollado como demostración de automatización para PyMEs con Python.

---

## 🎯 ¿Qué problema resuelve?

Los dueños de PyMEs reciben todos los días los mismos mensajes de WhatsApp:
*"¿A qué hora abren?"*, *"¿Cuánto sale X?"*, *"¿Dónde están?"*

Responder eso manualmente todos los días es tiempo perdido. Este bot lo hace automáticamente, al instante, las 24 horas.

**Sin el bot:** responder los mismos mensajes a mano, todos los días  
**Con el bot:** respuesta automática en segundos, sin tocar el teléfono

---

## ✨ Funcionalidades

- Responde saludos y muestra un menú de opciones
- Informa horarios de atención
- Explica cómo consultar precios
- Comparte dirección y link a Google Maps
- Brinda datos de contacto
- Detecta palabras clave sin importar mayúsculas ni tildes
- Guarda un log de todas las conversaciones
- **Todo configurable desde `config.json` sin tocar el código**

---

## 📁 Estructura del proyecto

```
bot-whatsapp/
│
├── config.json         ← info del negocio (editá esto para adaptar a otro cliente)
├── respuestas.py       ← lógica de detección y generación de respuestas
├── bot.py              ← conexión con WhatsApp via whatsapp-web-py
├── logger.py           ← registro de conversaciones
├── main.py             ← punto de entrada (modo demo o WhatsApp real)
├── requirements.txt    ← dependencias
└── conversaciones.log  ← generado automáticamente al correr el bot
```

---

## 🚀 Instalación y uso

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/bot-whatsapp.git
cd bot-whatsapp
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Probar en modo demo (sin WhatsApp)

```bash
python main.py demo
```

Esto abre una terminal interactiva donde podés simular la conversación como si fueras un cliente. Ideal para probar antes de conectar WhatsApp real.

```
  Vos: hola
  Bot:
    👋 ¡Hola! Bienvenido/a a Ferretería Don José.
    ...
```

### 4. Conectar WhatsApp real

```bash
pip install whatsapp-web-py
python main.py whatsapp
```

Escaneá el código QR con tu WhatsApp:  
**WhatsApp → ⋮ → Dispositivos vinculados → Vincular dispositivo**

### 5. Ver log de conversaciones

```bash
python main.py logs
```

---

## ⚙️ Configuración

Todo el comportamiento del bot se controla desde `config.json`. **No necesitás saber programar para editarlo.**

```json
{
  "negocio": {
    "nombre": "Tu Negocio",
    "direccion": "Tu dirección",
    "telefono": "+54 11 ...",
    "horarios": {
      "lunes_viernes": "09:00 a 18:00",
      "sabado": "09:00 a 13:00",
      "domingo": "Cerrado"
    }
  }
}
```

Guardás el archivo y el bot ya responde con los datos nuevos.

---

## 💬 Ejemplos de conversación

| Cliente escribe | Bot responde |
|---|---|
| "hola" | Saludo + menú de opciones |
| "1" o "horarios" | Horarios de lunes a domingo |
| "2" o "precios" | Cómo consultar precios |
| "3" o "ubicación" | Dirección + link a Maps |
| "4" o "contacto" | Teléfono y email |
| "chau" | Mensaje de despedida |
| cualquier otra cosa | Mensaje de ayuda + menú |

---

## 🛠️ Tecnologías utilizadas

| Librería | Uso |
|---|---|
| `whatsapp-web-py` | Conexión con WhatsApp via QR |
| `json` | Lectura de configuración (stdlib) |
| `unicodedata` | Normalización de texto (stdlib) |

Sin dependencias de pago. Sin API externa. Solo Python.

---

## 🔧 Adaptación a otro negocio

Solo editás `config.json` con los datos del nuevo cliente:
- Nombre del negocio
- Dirección y link a Maps
- Teléfono y email
- Horarios de atención
- Mensajes personalizados

En menos de 5 minutos el bot ya está respondiendo con la identidad del nuevo negocio.

---

## 👨‍💻 Autor

Desarrollado por **[Tu Nombre]**  
Fullstack Developer — Python · .NET · Angular · Flutter  
[LinkedIn](https://linkedin.com/in/tu-perfil) · [Portfolio](https://tu-portfolio.com)

---

## 📬 ¿Necesitás este bot para tu negocio?

Puedo adaptarlo a tus productos, tu tono de comunicación y tus procesos en pocas horas.  
Escribime por LinkedIn o al correo **tu@email.com**

---

> *Este proyecto es parte de mi portfolio de automatizaciones con Python para PyMEs.*
