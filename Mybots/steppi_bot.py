import discord
import asyncio
import os
import json
import time
from datetime import datetime

TOKEN = os.environ.get("STEPPI_TOKEN", "MTUwNTA1MDg1NTcxODc4MTAyMA.GOkBob.iKc9YpeBztYY3VKfZEVOw_M7J3n1uGtqwxKqvM")

BIENVENIDA_DM = """👋 ¡Bienvenido/a al servidor!

Nos alegra tenerte aquí. Para que te ubiques mejor, aquí tienes todo lo que necesitas saber:

━━━━━━━━━━━━━━━━━━━━━━
🌌 PRESÉNTATE
━━━━━━━━━━━━━━━━━━━━━━
Ve al canal #🌌-p-r-e-s-e-n-t-a-c-i-o-n-e-s-🌌 y cuéntanos quién eres.
Usa pre!como para ver cómo hacerlo y pre!ejemplo para ver un ejemplo.

━━━━━━━━━━━━━━━━━━━━━━
🎮 SERVIDORES PRESTADOS
━━━━━━━━━━━━━━━━━━━━━━
Dirígete al canal #🤝servidores-prestados-staff y usa estos comandos:

🔹 help!steps  — Pasos para solicitar un servidor prestado.
🔹 help!rules  — Reglas importantes del canal.
🔹 help!report — Cómo reportar un scam o mal comportamiento.
🔹 help!wait   — Información sobre tiempos de espera.
🔹 help!staff  — Cómo contactar al staff correctamente.
🔹 help!faq    — Preguntas frecuentes.
🔹 help!cancel — Cómo cancelar una solicitud.
🔹 help!thanks — Cómo cerrar correctamente tu solicitud.
🔹 help!info   — Ver el menú completo de comandos.

━━━━━━━━━━━━━━━━━━━━━━
💬 CHAT GENERAL
━━━━━━━━━━━━━━━━━━━━━━
En el canal #🌸-chat-general-🌸 también tienes comandos:

🔹 gen!server   — Información general del servidor.
🔹 gen!channels — Guía de todos los canales.
🔹 gen!rules    — Normas del chat general.
🔹 gen!faq      — Preguntas frecuentes generales.
🔹 gen!info     — Ver todos los comandos del chat.

━━━━━━━━━━━━━━━━━━━━━━
⚠️ RECUERDA SIEMPRE:
━━━━━━━━━━━━━━━━━━━━━━
• Respetar al staff y a los demás miembros.
• No hacer spam ni menciones innecesarias.
• Usar los servidores solo para lo acordado.
• Reportar cualquier comportamiento sospechoso.

¡Bienvenido/a y que la disfrutes! 🙌
"""

# ── Canales ──────────────────────────────────────────────
CANAL_SERVIDORES     = "🤝servidores-prestados-staff"
CANAL_PRESENTACIONES = "🌌-p-r-e-s-e-n-t-a-c-i-o-n-e-s-🌌"
CANAL_GENERAL        = "🌸-chat-general-🌸"
CANAL_LOGS           = "『🔒』anuncios-de-staff"
CANAL_SUGERENCIAS    = "【❓-sugerencias】"
CANAL_SOPORTE        = "🛠️-soporte-tickets"
CANAL_DUDAS          = "『❓📚』dudas-entre-lo-miembros"
CANAL_MEMES          = "『🤣』memes"

# ══════════════════════════════════════════════════════════
#  MENSAJES — Canal de servidores prestados
# ══════════════════════════════════════════════════════════
PASOS = """✅ Pasos para solicitar un servidor:
1- Escribe el juego del que necesitas servidor.
2- Explica para qué lo necesitas.
3- Espera a que un staff disponible responda.
4- El staff te enviará el enlace o las instrucciones correspondientes.
5- Usa el servidor únicamente para lo acordado.
"""

REGLAS = """⚠️ Reglas importantes:
• No hagas spam ni menciones masivas.
• No compartas links sospechosos.
• No intentes estafar a otros usuarios.
• Respeta al staff y a los demás miembros.
• Si alguien intenta hacer scam, repórtalo inmediatamente.
"""

REPORTE = """🚨 ¿Cómo reportar un scam o mal comportamiento?
1- Guarda capturas de pantalla como evidencia.
2- No respondas ni provoques al usuario.
3- Contacta a un miembro del staff directamente por mensaje privado.
4- Incluye la evidencia en tu reporte.
5- El staff tomará las medidas necesarias lo antes posible.

Tu reporte es confidencial y ayuda a mantener la comunidad segura. 🔒
"""

ESPERA = """⏳ Información sobre los tiempos de espera:
• El staff responde en cuanto esté disponible.
• Los horarios de atención pueden variar.
• Si llevas más de 24 horas sin respuesta, puedes mencionar tu solicitud con respeto.
• No hagas spam ni repitas tu mensaje múltiples veces.
• La paciencia es clave para una buena convivencia. 🙏
"""

STAFF = """👮 ¿Cómo contactar al staff correctamente?
• Escribe tu solicitud en este canal siguiendo los pasos indicados.
• No envíes mensajes directos al staff sin que ellos lo autoricen primero.
• No menciones (@) al staff sin una razón válida.
• Sé respetuoso, claro y directo en tu mensaje.
• El staff te contactará cuando esté disponible.

Recuerda: el staff trabaja de forma voluntaria. ¡Trátalo con respeto! ❤️
"""

FAQ_SERVIDORES = """❓ Preguntas frecuentes (servidores):

🔸 ¿Cuánto tiempo tardan en responder?
→ Depende de la disponibilidad del staff. Normalmente en pocas horas.

🔸 ¿Puedo pedir cualquier tipo de servidor?
→ Solo servidores relacionados con juegos y para uso legítimo.

🔸 ¿El servidor prestado es permanente?
→ No, es temporal y debe usarse solo para lo acordado.

🔸 ¿Qué pasa si no cumplo las reglas?
→ Puedes ser sancionado o baneado del servidor.

🔸 ¿Puedo pedir más de un servidor a la vez?
→ Consulta primero con el staff antes de hacer múltiples solicitudes.
"""

CANCELAR = """❌ ¿Cómo cancelar una solicitud?
1- Responde a tu mensaje original en el canal indicando que deseas cancelar.
2- Escribe algo como: "Cancelo mi solicitud, ya no lo necesito."
3- El staff tomará nota y cerrará tu caso.

Por favor no abandones tu solicitud sin avisar. Ayuda a mantener el canal organizado. 🗂️
"""

GRACIAS = """🙏 ¿Cómo cerrar correctamente tu solicitud?
• Una vez que el staff te ayudó, avisa en el canal que tu solicitud fue resuelta.
• Agradece al staff por su tiempo y ayuda.
• No uses el servidor prestado para fines distintos a los acordados.
• Si ya no lo necesitas, devuélvelo o avisa al staff.

¡Una comunidad respetuosa empieza con un simple "gracias"! 😊
"""

INFO_SERVIDORES = """📋 Comandos disponibles en este canal:

🔹 help!steps  — Pasos para solicitar un servidor prestado.
🔹 help!rules  — Reglas importantes del canal.
🔹 help!report — Cómo reportar un scam o mal comportamiento.
🔹 help!wait   — Información sobre tiempos de espera.
🔹 help!staff  — Cómo contactar al staff correctamente.
🔹 help!faq    — Preguntas frecuentes.
🔹 help!cancel — Cómo cancelar una solicitud.
🔹 help!thanks — Cómo cerrar correctamente tu solicitud.
🔹 help!info   — Muestra este menú de comandos.

Todos los mensajes (excepto este) se envían por mensaje directo (MD). 📩
"""

# ══════════════════════════════════════════════════════════
#  MENSAJES — Canal de presentaciones
# ══════════════════════════════════════════════════════════
INFO_PRESENTACIONES = """📋 Comandos disponibles en este canal:

🔹 pre!info    — Muestra este menú de comandos.
🔹 pre!como    — ¿Cómo presentarte correctamente?
🔹 pre!ejemplo — Ver un ejemplo de presentación.
🔹 hi!new      — Obtén el formato de presentación para rellenarlo y publicarlo.

Todos los mensajes (excepto este) se envían por mensaje directo (MD). 📩
"""

COMO_PRESENTARSE = """✍️ ¿Cómo presentarte en el servidor?
Para que la comunidad te conozca mejor, intenta incluir:

1- Tu nombre o apodo.
2- Tu edad (opcional).
3- Los juegos que juegas.
4- De dónde eres.
5- Algo interesante sobre ti.

¡No hay formato obligatorio, sé tú mismo/a! 😊
"""

EJEMPLO_PRESENTACION = """📝 Ejemplo de presentación:

¡Hola a todos! Me llamo Alex, tengo 20 años y soy de México 🇲🇽.
Juego principalmente Minecraft, Valorant y Fortnite.
Entré al servidor porque busco servidores para jugar con amigos.
¡Espero llevarme con todos! 🎮
"""

FORMATO_NUEVO = """📋 **Formato de presentación — rellénalo y publícalo en el canal**

━━━━━━━━━━━━━━━━━━━━━━
👤 **Nombre o apodo:** (escribe aquí)
🎂 **Edad:** (escribe aquí)
🌍 **País / Ciudad:** (escribe aquí)
🎮 **Juegos favoritos:** (escribe aquí)
🎭 **Personaje que rolearas/usaras:** (escribe aquí)
💬 **¿Por qué entraste al servidor?:** (escribe aquí)
🌟 **Algo curioso sobre ti:** (escribe aquí)
━━━━━━━━━━━━━━━━━━━━━━

📌 **Pasos para publicar tu presentación:**
1️⃣ Copia el texto de arriba.
2️⃣ Rellena cada campo con tu información (borra los paréntesis).
3️⃣ Ve al canal de presentaciones.
4️⃣ Pega el texto completo y envíalo.

¡La comunidad estará feliz de conocerte! 🎉
"""

# ══════════════════════════════════════════════════════════
#  MENSAJES — Canal general
# ══════════════════════════════════════════════════════════
SERVIDOR_INFO = """🌐 Información general del servidor:
• Somos una comunidad dedicada a prestar y compartir servidores de juegos.
• Contamos con staff activo dispuesto a ayudarte.
• El respeto y la buena convivencia son nuestra prioridad.
• Cualquier abuso o scam es sancionado de inmediato.

¡Gracias por ser parte de esta comunidad! 🎮
"""

CANALES_GUIA = """🗺️ Guía de canales del servidor:

📌 #🤝servidores-prestados-staff
→ Canal principal para solicitar servidores prestados. Usa help!info para ver los comandos.

📌 #🌌-p-r-e-s-e-n-t-a-c-i-o-n-e-s-🌌
→ Preséntate al entrar. Usa pre!info para ver los comandos disponibles.

📌 #🌸-chat-general-🌸
→ Charla libre con la comunidad. Usa gen!info para ver los comandos disponibles.

Respeta las temáticas de cada canal. 🙏
"""

NORMAS_GENERAL = """📜 Normas del chat general:
• Sé respetuoso con todos los miembros.
• No hagas spam ni floods de mensajes.
• Evita temas ofensivos, políticos o religiosos.
• No compartas contenido explícito o inapropiado.
• No menciones (@) a miembros sin razón válida.
• Mantén las conversaciones en el canal adecuado.

El incumplimiento puede resultar en silencio o baneo. ⚠️
"""

FAQ_GENERAL = """❓ Preguntas frecuentes (generales):

🔸 ¿Cómo puedo pedir un servidor prestado?
→ Ve al canal #🤝servidores-prestados-staff y escribe help!steps.

🔸 ¿Cómo me presento en el servidor?
→ Ve al canal #🌌-p-r-e-s-e-n-t-a-c-i-o-n-e-s-🌌 y usa pre!como para ver las instrucciones.

🔸 ¿Cómo contacto al staff?
→ Ve a #🤝servidores-prestados-staff y usa help!staff.

🔸 ¿Cómo reporto a alguien?
→ Ve a #🤝servidores-prestados-staff y usa help!report.

🔸 ¿Dónde veo todas las reglas?
→ Usa gen!rules aquí mismo para recibirlas por MD.
"""

INFO_GENERAL = """📋 Comandos disponibles en el chat general:

🔹 gen!info     — Muestra este menú de comandos.
🔹 gen!server   — Información general del servidor.
🔹 gen!channels — Guía de todos los canales.
🔹 gen!rules    — Normas del chat general.
🔹 gen!faq      — Preguntas frecuentes generales.

Todos los mensajes (excepto este) se envían por mensaje directo (MD). 📩
"""

# ══════════════════════════════════════════════════════════
#  CONFIGURACIÓN DEL BOT
# ══════════════════════════════════════════════════════════
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

client = discord.Client(intents=intents)

COMANDOS_SERVIDORES = {
    "help!steps":  (PASOS,           "✅ Te envié los pasos por mensaje directo."),
    "help!rules":  (REGLAS,          "✅ Te envié las reglas por mensaje directo."),
    "help!report": (REPORTE,         "✅ Te envié las instrucciones para reportar por mensaje directo."),
    "help!wait":   (ESPERA,          "✅ Te envié la información sobre tiempos de espera por mensaje directo."),
    "help!staff":  (STAFF,           "✅ Te envié la información sobre el staff por mensaje directo."),
    "help!faq":    (FAQ_SERVIDORES,  "✅ Te envié las preguntas frecuentes por mensaje directo."),
    "help!cancel": (CANCELAR,        "✅ Te envié las instrucciones para cancelar tu solicitud por mensaje directo."),
    "help!thanks": (GRACIAS,         "✅ Te envié la información para cerrar tu solicitud por mensaje directo."),
}

COMANDOS_PRESENTACIONES = {
    "pre!como":    (COMO_PRESENTARSE,    "✅ Te envié las instrucciones para presentarte por mensaje directo."),
    "pre!ejemplo": (EJEMPLO_PRESENTACION,"✅ Te envié un ejemplo de presentación por mensaje directo."),
}

COMANDOS_GENERAL = {
    "gen!server":   (SERVIDOR_INFO,  "✅ Te envié la información del servidor por mensaje directo."),
    "gen!channels": (CANALES_GUIA,   "✅ Te envié la guía de canales por mensaje directo."),
    "gen!rules":    (NORMAS_GENERAL, "✅ Te envié las normas del chat general por mensaje directo."),
    "gen!faq":      (FAQ_GENERAL,    "✅ Te envié las preguntas frecuentes por mensaje directo."),
}


async def registrar_log(guild, usuario, canal, comando):
    log_canal = discord.utils.get(guild.text_channels, name=CANAL_LOGS)
    if log_canal:
        hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        await log_canal.send(
            f"📋 **Log de comando**\n"
            f"👤 Usuario: {usuario.mention} (`{usuario.name}` | ID: `{usuario.id}`)\n"
            f"📌 Canal: #{canal}\n"
            f"🔹 Comando: `{comando}`\n"
            f"🕐 Hora: `{hora}`"
        )


async def enviar_y_limpiar(message, contenido, confirmacion, delay=8):
    try:
        await message.author.send(contenido)
        respuesta = await message.reply(confirmacion)
    except discord.Forbidden:
        respuesta = await message.reply(
            "❌ No pude enviarte un mensaje directo. "
            "Asegúrate de tener los mensajes directos activados."
        )
    try:
        await message.delete()
    except discord.Forbidden:
        pass
    await registrar_log(message.guild, message.author, message.channel.name, message.content.strip())
    await asyncio.sleep(delay)
    try:
        await respuesta.delete()
    except discord.NotFound:
        pass


# ══════════════════════════════════════════════════════════
#  EVENTOS
# ══════════════════════════════════════════════════════════
@client.event
async def on_ready():
    print(f"Bot conectado como {client.user}")


@client.event
async def on_member_join(member):
    # ── DM de bienvenida ──────────────────────────────────
    try:
        await member.send(BIENVENIDA_DM)
        print(f"MD de bienvenida enviado a {member.name}")
    except discord.Forbidden:
        print(f"No se pudo enviar MD a {member.name} (MD desactivados)")

    # ── Log de staff ──────────────────────────────────────
    log_canal = discord.utils.get(member.guild.text_channels, name=CANAL_LOGS)
    if log_canal:
        hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        await log_canal.send(
            f"🟢 **Nuevo miembro**\n"
            f"👤 {member.mention} (`{member.name}` | ID: `{member.id}`)\n"
            f"🕐 Hora: `{hora}`"
        )


@client.event
async def on_member_remove(member):
    log_canal = discord.utils.get(member.guild.text_channels, name=CANAL_LOGS)
    if log_canal:
        hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        tiempo_en_server = datetime.now() - member.joined_at.replace(tzinfo=None) if member.joined_at else None
        if tiempo_en_server:
            dias = tiempo_en_server.days
            horas = tiempo_en_server.seconds // 3600
            minutos = (tiempo_en_server.seconds % 3600) // 60
            if dias > 0:
                duracion = f"{dias} día(s), {horas} hora(s)"
            elif horas > 0:
                duracion = f"{horas} hora(s), {minutos} minuto(s)"
            else:
                duracion = f"{minutos} minuto(s)"
        else:
            duracion = "Desconocido"
        await log_canal.send(
            f"🔴 **Miembro salió del servidor**\n"
            f"👤 `{member.name}` (ID: `{member.id}`)\n"
            f"⏱️ Tiempo en el servidor: **{duracion}**\n"
            f"🕐 Hora: `{hora}`"
        )


INFO_STAFF = """🛡️ Comandos de moderación del staff:

🔸 staff!info              — Muestra este menú (solo staff).
🔸 staff!warn @user [razón] — Advierte a un usuario por MD y registra en logs.
🔸 staff!mute @user [mins] [razón] — Silencia a un usuario (timeout).
🔸 staff!kick @user [razón] — Expulsa a un usuario del servidor.
🔸 staff!ban @user [razón]  — Banea permanentemente a un usuario.
🔸 staff!clear [N]          — Borra N mensajes del canal (máx. 100).

⚠️ Estos comandos solo funcionan si tienes los permisos necesarios.
"""


async def log_moderacion(guild, staff, accion, objetivo, razon):
    log_canal = discord.utils.get(guild.text_channels, name=CANAL_LOGS)
    if log_canal:
        hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        await log_canal.send(
            f"🔨 **Acción de moderación: {accion}**\n"
            f"👮 Staff: {staff.mention} (`{staff.name}`)\n"
            f"🎯 Objetivo: {objetivo.mention} (`{objetivo.name}` | ID: `{objetivo.id}`)\n"
            f"📝 Razón: {razon}\n"
            f"🕐 Hora: `{hora}`"
        )


async def manejar_staff(message):
    partes = message.content.strip().split()
    comando = partes[0].lower()
    autor = message.author

    if comando == "staff!info":
        if not autor.guild_permissions.manage_messages:
            return
        respuesta = await message.reply(INFO_STAFF)
        try:
            await message.delete()
        except discord.Forbidden:
            pass
        await asyncio.sleep(20)
        try:
            await respuesta.delete()
        except discord.NotFound:
            pass
        return True

    if comando == "staff!warn":
        if not autor.guild_permissions.manage_messages:
            await message.reply("❌ No tienes permiso para usar este comando.", delete_after=5)
            return True
        if not message.mentions:
            await message.reply("❌ Uso: `staff!warn @usuario razón`", delete_after=5)
            return True
        objetivo = message.mentions[0]
        razon = " ".join(partes[2:]) if len(partes) > 2 else "Sin razón especificada."
        try:
            await objetivo.send(
                f"⚠️ Has recibido una advertencia en el servidor.\n"
                f"📝 Razón: {razon}\n"
                f"Por favor respeta las normas de la comunidad."
            )
            await message.reply(f"✅ {objetivo.mention} fue advertido/a por MD.", delete_after=8)
        except discord.Forbidden:
            await message.reply(f"⚠️ {objetivo.mention} fue advertido/a, pero tiene los MD desactivados.", delete_after=8)
        await log_moderacion(message.guild, autor, "ADVERTENCIA", objetivo, razon)
        try:
            await message.delete()
        except discord.Forbidden:
            pass
        return True

    if comando == "staff!mute":
        if not autor.guild_permissions.moderate_members:
            await message.reply("❌ No tienes permiso para usar este comando.", delete_after=5)
            return True
        if not message.mentions or len(partes) < 3:
            await message.reply("❌ Uso: `staff!mute @usuario minutos razón`", delete_after=5)
            return True
        objetivo = message.mentions[0]
        try:
            minutos = int(partes[2])
        except ValueError:
            await message.reply("❌ Los minutos deben ser un número.", delete_after=5)
            return True
        razon = " ".join(partes[3:]) if len(partes) > 3 else "Sin razón especificada."
        import datetime as dt
        duracion = dt.timedelta(minutes=minutos)
        try:
            await objetivo.timeout(duracion, reason=razon)
            await message.reply(f"✅ {objetivo.mention} silenciado/a por {minutos} minutos.", delete_after=8)
            await log_moderacion(message.guild, autor, f"SILENCIO ({minutos} min)", objetivo, razon)
        except discord.Forbidden:
            await message.reply("❌ No tengo permisos suficientes.", delete_after=5)
        try:
            await message.delete()
        except discord.Forbidden:
            pass
        return True

    if comando == "staff!kick":
        if not autor.guild_permissions.kick_members:
            await message.reply("❌ No tienes permiso para usar este comando.", delete_after=5)
            return True
        if not message.mentions:
            await message.reply("❌ Uso: `staff!kick @usuario razón`", delete_after=5)
            return True
        objetivo = message.mentions[0]
        razon = " ".join(partes[2:]) if len(partes) > 2 else "Sin razón especificada."
        try:
            await objetivo.send(f"👢 Fuiste expulsado/a del servidor.\n📝 Razón: {razon}")
        except discord.Forbidden:
            pass
        try:
            await objetivo.kick(reason=razon)
            await message.reply(f"✅ {objetivo.name} fue expulsado/a.", delete_after=8)
            await log_moderacion(message.guild, autor, "EXPULSIÓN (KICK)", objetivo, razon)
        except discord.Forbidden:
            await message.reply("❌ No tengo permisos suficientes.", delete_after=5)
        try:
            await message.delete()
        except discord.Forbidden:
            pass
        return True

    if comando == "staff!ban":
        if not autor.guild_permissions.ban_members:
            await message.reply("❌ No tienes permiso para usar este comando.", delete_after=5)
            return True
        if not message.mentions:
            await message.reply("❌ Uso: `staff!ban @usuario razón`", delete_after=5)
            return True
        objetivo = message.mentions[0]
        razon = " ".join(partes[2:]) if len(partes) > 2 else "Sin razón especificada."
        try:
            await objetivo.send(f"🔨 Fuiste baneado/a permanentemente.\n📝 Razón: {razon}")
        except discord.Forbidden:
            pass
        try:
            await objetivo.ban(reason=razon, delete_message_days=0)
            await message.reply(f"✅ {objetivo.name} fue baneado/a permanentemente.", delete_after=8)
            await log_moderacion(message.guild, autor, "BANEO PERMANENTE", objetivo, razon)
        except discord.Forbidden:
            await message.reply("❌ No tengo permisos suficientes.", delete_after=5)
        try:
            await message.delete()
        except discord.Forbidden:
            pass
        return True

    if comando == "staff!nivel":
        if not autor.guild_permissions.manage_messages:
            await message.reply("❌ No tienes permiso para usar este comando.", delete_after=5)
            return True
        if not message.mentions or len(partes) < 3:
            await message.reply("❌ Uso: `staff!nivel @usuario <número>`", delete_after=5)
            return True
        try:
            nuevo_nivel = int(partes[2])
            if nuevo_nivel < 1:
                raise ValueError
        except ValueError:
            await message.reply("❌ El nivel debe ser un número mayor a 0.", delete_after=5)
            return True
        objetivo = message.mentions[0]
        uid = str(objetivo.id)
        datos = cargar_niveles()
        if uid not in datos:
            datos[uid] = {"xp": 0, "nivel": 1, "nombre": objetivo.name}
        datos[uid]["nivel"] = nuevo_nivel
        datos[uid]["xp"] = xp_para_nivel(nuevo_nivel)
        datos[uid]["nombre"] = objetivo.name
        guardar_niveles(datos)
        await actualizar_rol_nivel(objetivo, nuevo_nivel)
        nombre_rol = ROLES_POR_NIVEL.get(nuevo_nivel if nuevo_nivel <= 6 else 6, "Amigo legendario")
        await message.reply(
            f"✅ El nivel de {objetivo.mention} fue ajustado a **{nuevo_nivel}**.\n"
            f"🎖️ Rol asignado: **{nombre_rol}**",
            delete_after=10
        )
        hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        log_canal = discord.utils.get(message.guild.text_channels, name=CANAL_LOGS)
        if log_canal:
            await log_canal.send(
                f"🔧 **Ajuste manual de nivel**\n"
                f"👮 Staff: {autor.mention} (`{autor.name}`)\n"
                f"👤 Miembro: {objetivo.mention} (`{objetivo.name}`)\n"
                f"🏆 Nuevo nivel: **{nuevo_nivel}**\n"
                f"🎖️ Rol: **{nombre_rol}**\n"
                f"🕐 Hora: `{hora}`"
            )
        try:
            await message.delete()
        except discord.Forbidden:
            pass
        return True

    if comando == "staff!clear":
        if not autor.guild_permissions.manage_messages:
            await message.reply("❌ No tienes permiso para usar este comando.", delete_after=5)
            return True
        try:
            cantidad = int(partes[1]) if len(partes) > 1 else 10
            cantidad = min(cantidad, 100)
        except ValueError:
            await message.reply("❌ Uso: `staff!clear N` (máx. 100)", delete_after=5)
            return True
        await message.delete()
        eliminados = await message.channel.purge(limit=cantidad)
        await message.channel.send(f"✅ Se eliminaron {len(eliminados)} mensajes.", delete_after=5)
        log_canal = discord.utils.get(message.guild.text_channels, name=CANAL_LOGS)
        if log_canal:
            hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            await log_canal.send(
                f"🗑️ **Limpieza de mensajes**\n"
                f"👮 Staff: {autor.mention} (`{autor.name}`)\n"
                f"📌 Canal: #{message.channel.name}\n"
                f"🔢 Mensajes eliminados: {len(eliminados)}\n"
                f"🕐 Hora: `{hora}`"
            )
        return True

    return False


# ══════════════════════════════════════════════════════════
#  SISTEMA DE NIVELES
# ══════════════════════════════════════════════════════════
NIVELES_ARCHIVO = "bot/niveles.json"
XP_POR_MENSAJE  = 15
XP_COOLDOWN     = 60
cooldowns_xp    = {}

ROLES_POR_NIVEL = {
    1: "Nuevesito",
    2: "buen camino",
    3: "social",
    4: "Activo",
    5: "El amigo de grupo",
    6: "Amigo legendario",
}


def xp_para_nivel(nivel):
    return 100 * (nivel ** 2)


def cargar_niveles():
    if os.path.exists(NIVELES_ARCHIVO):
        with open(NIVELES_ARCHIVO, "r") as f:
            return json.load(f)
    return {}


def guardar_niveles(datos):
    with open(NIVELES_ARCHIVO, "w") as f:
        json.dump(datos, f, indent=2)


async def actualizar_rol_nivel(member, nivel):
    nivel_rol = nivel if nivel <= 6 else 6
    nombre_rol_nuevo = ROLES_POR_NIVEL.get(nivel_rol)
    if not nombre_rol_nuevo:
        return
    roles_a_quitar = [r for r in member.roles if r.name in ROLES_POR_NIVEL.values()]
    for rol in roles_a_quitar:
        try:
            await member.remove_roles(rol)
        except discord.Forbidden:
            pass
    rol_nuevo = discord.utils.get(member.guild.roles, name=nombre_rol_nuevo)
    if rol_nuevo:
        try:
            await member.add_roles(rol_nuevo)
        except discord.Forbidden:
            pass


async def agregar_xp(message):
    uid = str(message.author.id)
    ahora = time.time()
    if uid in cooldowns_xp and ahora - cooldowns_xp[uid] < XP_COOLDOWN:
        return False
    cooldowns_xp[uid] = ahora

    datos = cargar_niveles()
    if uid not in datos:
        datos[uid] = {"xp": 0, "nivel": 1, "nombre": message.author.name}
        await actualizar_rol_nivel(message.author, 1)

    datos[uid]["nombre"] = message.author.name
    datos[uid]["xp"] += XP_POR_MENSAJE
    nivel_actual = datos[uid]["nivel"]
    subio = False

    while datos[uid]["xp"] >= xp_para_nivel(nivel_actual + 1):
        nivel_actual += 1
        datos[uid]["nivel"] = nivel_actual
        subio = True

    guardar_niveles(datos)

    if subio:
        nombre_rol = ROLES_POR_NIVEL.get(nivel_actual if nivel_actual <= 6 else 6, "Amigo legendario")
        await actualizar_rol_nivel(message.author, nivel_actual)
        await message.channel.send(
            f"🎉 ¡Felicidades {message.author.mention}! Subiste al **nivel {nivel_actual}** 🏆\n"
            f"🎖️ Nuevo rol: **{nombre_rol}**",
            delete_after=15
        )
        log_canal = discord.utils.get(message.guild.text_channels, name=CANAL_LOGS)
        if log_canal:
            hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            await log_canal.send(
                f"⬆️ **Subida de nivel**\n"
                f"👤 {message.author.mention} (`{message.author.name}`)\n"
                f"🏆 Nuevo nivel: **{nivel_actual}**\n"
                f"🎖️ Nuevo rol: **{nombre_rol}**\n"
                f"🕐 Hora: `{hora}`"
            )
    return subio


async def manejar_rank(message):
    partes = message.content.strip().split()
    comando = partes[0].lower()

    if comando == "rank!check":
        datos = cargar_niveles()
        if message.mentions:
            objetivo = message.mentions[0]
            uid = str(objetivo.id)
            nombre_display = objetivo.display_name
        else:
            uid = str(message.author.id)
            nombre_display = message.author.display_name

        if uid not in datos:
            await message.reply(
                f"**{nombre_display}** aún no tiene XP registrado. ¡Necesita chatear primero! 💬"
                if message.mentions else
                "Aún no tienes XP. ¡Empieza a chatear para ganar puntos! 💬",
                delete_after=8
            )
            try:
                await message.delete()
            except discord.Forbidden:
                pass
            return True

        u = datos[uid]
        nivel = u["nivel"]
        xp = u["xp"]
        xp_siguiente = xp_para_nivel(nivel + 1)
        progreso = int((xp / xp_siguiente) * 20)
        barra = "█" * progreso + "░" * (20 - progreso)
        nombre_rol = ROLES_POR_NIVEL.get(nivel if nivel <= 6 else 6, "Amigo legendario")
        await message.reply(
            f"📊 **Rango de {nombre_display}**\n"
            f"🏆 Nivel: **{nivel}**\n"
            f"🎖️ Rol: **{nombre_rol}**\n"
            f"✨ XP: `{xp}` / `{xp_siguiente}`\n"
            f"`[{barra}]`",
            delete_after=15
        )
        try:
            await message.delete()
        except discord.Forbidden:
            pass
        return True

    if comando == "rank!top":
        datos = cargar_niveles()
        if not datos:
            await message.reply("Aún nadie tiene XP. ¡Sé el primero en chatear! 💬", delete_after=8)
            return True
        top = sorted(datos.values(), key=lambda x: x["xp"], reverse=True)[:5]
        medallas = ["🥇", "🥈", "🥉", "4️⃣", "5️⃣"]
        lineas = ["🏆 **Top 5 del servidor:**\n"]
        for i, u in enumerate(top):
            lineas.append(f"{medallas[i]} **{u['nombre']}** — Nivel {u['nivel']} | {u['xp']} XP")
        await message.reply("\n".join(lineas), delete_after=20)
        try:
            await message.delete()
        except discord.Forbidden:
            pass
        return True

    return False


# ══════════════════════════════════════════════════════════
#  SUGERENCIAS — Hey!Sug <sugerencia>
# ══════════════════════════════════════════════════════════
async def manejar_sugerencia(message):
    contenido = message.content.strip()
    prefijo = "hey!sug"
    if not contenido.lower().startswith(prefijo):
        return False
    texto = contenido[len(prefijo):].strip()
    if not texto:
        await message.reply("⚠️ Debes escribir tu sugerencia así:\n`Hey!Sug aquí tu sugerencia`", delete_after=8)
        try:
            await message.delete()
        except discord.Forbidden:
            pass
        return True
    hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    log_canal = discord.utils.get(message.guild.text_channels, name=CANAL_LOGS)
    if log_canal:
        await log_canal.send(
            f"💡 **Nueva sugerencia recibida**\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n"
            f"👤 **Miembro:** {message.author.mention} (`{message.author.name}`)\n"
            f"📋 **Sugerencia:**\n> {texto}\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n"
            f"🕐 Hora: `{hora}`"
        )
    await message.reply(
        f"✅ ¡Gracias por tu sugerencia, {message.author.mention}! El staff la revisará pronto. 💡",
        delete_after=10
    )
    try:
        await message.delete()
    except discord.Forbidden:
        pass
    return True


# ══════════════════════════════════════════════════════════
#  SOPORTE — Supp!Hey <ticket>
# ══════════════════════════════════════════════════════════
async def manejar_soporte(message):
    contenido = message.content.strip()
    prefijo = "supp!hey"
    if not contenido.lower().startswith(prefijo):
        return False
    texto = contenido[len(prefijo):].strip()
    if not texto:
        await message.reply("⚠️ Debes escribir tu problema así:\n`Supp!Hey aquí tu problema`", delete_after=8)
        try:
            await message.delete()
        except discord.Forbidden:
            pass
        return True
    hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    dueno = message.guild.owner
    ticket_texto = (
        f"🎫 **Nuevo ticket de soporte**\n"
        f"━━━━━━━━━━━━━━━━━━━━━━\n"
        f"👤 **Usuario:** {message.author.mention} (`{message.author.name}`)\n"
        f"📝 **Problema:**\n> {texto}\n"
        f"📍 **Canal:** #{message.channel.name}\n"
        f"━━━━━━━━━━━━━━━━━━━━━━\n"
        f"🕐 Hora: `{hora}`"
    )
    if dueno:
        try:
            await dueno.send(ticket_texto)
        except discord.Forbidden:
            pass
    log_canal = discord.utils.get(message.guild.text_channels, name=CANAL_LOGS)
    if log_canal:
        await log_canal.send(ticket_texto)
    await message.reply(
        f"✅ Tu ticket fue enviado, {message.author.mention}. El dueño del servidor lo revisará pronto. 🛠️",
        delete_after=10
    )
    try:
        await message.delete()
    except discord.Forbidden:
        pass
    return True


# ══════════════════════════════════════════════════════════
#  DUDAS — Confuse!Help <duda>
# ══════════════════════════════════════════════════════════
async def manejar_duda(message):
    contenido = message.content.strip()
    prefijo = "confuse!help"
    if not contenido.lower().startswith(prefijo):
        return False
    texto = contenido[len(prefijo):].strip()
    if not texto:
        await message.reply("⚠️ Debes escribir tu duda así:\n`Confuse!Help aquí tu duda`", delete_after=8)
        try:
            await message.delete()
        except discord.Forbidden:
            pass
        return True
    await message.channel.send(
        f"@everyone\n"
        f"❓ **¡Alguien necesita ayuda!**\n"
        f"━━━━━━━━━━━━━━━━━━━━━━\n"
        f"👤 **{message.author.display_name}** tiene una duda:\n"
        f"> {texto}\n"
        f"━━━━━━━━━━━━━━━━━━━━━━\n"
        f"💬 Si puedes ayudar, ¡respóndele! 🙌"
    )
    try:
        await message.delete()
    except discord.Forbidden:
        pass
    return True


@client.event
async def on_message(message):
    if message.author.bot:
        return

    canal = message.channel.name
    comando = message.content.strip().lower()

    if message.content.strip().lower().startswith("staff!"):
        await manejar_staff(message)
        return

    if message.content.strip().lower().startswith("rank!"):
        await manejar_rank(message)
        return

    if canal == CANAL_SUGERENCIAS:
        await manejar_sugerencia(message)
        return

    if canal == CANAL_SOPORTE:
        await manejar_soporte(message)
        return

    if canal == CANAL_DUDAS:
        await manejar_duda(message)
        return

    await agregar_xp(message)

    if canal == CANAL_SERVIDORES:
        if comando == "help!info":
            respuesta = await message.reply(INFO_SERVIDORES)
            try:
                await message.delete()
            except discord.Forbidden:
                pass
            await registrar_log(message.guild, message.author, canal, comando)
            await asyncio.sleep(20)
            try:
                await respuesta.delete()
            except discord.NotFound:
                pass
            return
        if comando in COMANDOS_SERVIDORES:
            contenido, confirmacion = COMANDOS_SERVIDORES[comando]
            await enviar_y_limpiar(message, contenido, confirmacion)

    elif canal == CANAL_PRESENTACIONES:
        if comando == "pre!info":
            respuesta = await message.reply(INFO_PRESENTACIONES)
            try:
                await message.delete()
            except discord.Forbidden:
                pass
            await registrar_log(message.guild, message.author, canal, comando)
            await asyncio.sleep(20)
            try:
                await respuesta.delete()
            except discord.NotFound:
                pass
            return
        if comando == "hi!new":
            try:
                await message.author.send(FORMATO_NUEVO)
                respuesta = await message.reply(
                    f"📩 {message.author.mention} Te envié el formato por mensaje directo. "
                    f"Rellénalo y publícalo aquí cuando estés listo/a. 🌟",
                    delete_after=15
                )
            except discord.Forbidden:
                respuesta = await message.reply(FORMATO_NUEVO, delete_after=60)
            try:
                await message.delete()
            except discord.Forbidden:
                pass
            await registrar_log(message.guild, message.author, canal, "hi!new")
            return
        if comando in COMANDOS_PRESENTACIONES:
            contenido, confirmacion = COMANDOS_PRESENTACIONES[comando]
            await enviar_y_limpiar(message, contenido, confirmacion)
            return
        es_comando = any(message.content.strip().lower().startswith(p) for p in ["pre!", "hi!"])
        if not es_comando:
            for emoji in ["⭐", "👋", "🎉", "❤️"]:
                try:
                    await message.add_reaction(emoji)
                except discord.Forbidden:
                    pass
            await message.channel.send(
                f"🎉 ¡Bienvenido/a {message.author.mention}! Gracias por presentarte. "
                f"¡Salúdalo/a en los comentarios y hazlo/a sentir en casa! 👋🌟",
                delete_after=30
            )

    elif canal == CANAL_GENERAL:
        if comando == "gen!info":
            respuesta = await message.reply(INFO_GENERAL)
            try:
                await message.delete()
            except discord.Forbidden:
                pass
            await registrar_log(message.guild, message.author, canal, comando)
            await asyncio.sleep(20)
            try:
                await respuesta.delete()
            except discord.NotFound:
                pass
            return
        if comando in COMANDOS_GENERAL:
            contenido, confirmacion = COMANDOS_GENERAL[comando]
            await enviar_y_limpiar(message, contenido, confirmacion)

    elif canal == CANAL_MEMES:
        if message.content.strip().lower().startswith("warn!meme"):
            if not message.author.guild_permissions.manage_messages:
                await message.reply("❌ No tienes permiso para usar este comando.", delete_after=5)
                try:
                    await message.delete()
                except discord.Forbidden:
                    pass
                return
            if not message.mentions:
                await message.reply("❌ Uso: `warn!meme @usuario`", delete_after=5)
                try:
                    await message.delete()
                except discord.Forbidden:
                    pass
                return
            objetivo = message.mentions[0]
            try:
                await objetivo.send(
                    f"⚠️ **Advertencia del staff**\n"
                    f"Has publicado un meme inapropiado en el servidor.\n"
                    f"Por favor revisa las normas antes de publicar contenido. ¡Gracias!"
                )
            except discord.Forbidden:
                pass
            await message.channel.send(
                f"✅ {objetivo.mention} fue advertido/a por publicar contenido inapropiado.",
                delete_after=10
            )
            hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            log_canal = discord.utils.get(message.guild.text_channels, name=CANAL_LOGS)
            if log_canal:
                await log_canal.send(
                    f"🚨 **Advertencia en memes**\n"
                    f"👮 Staff: {message.author.mention} (`{message.author.name}`)\n"
                    f"👤 Usuario: {objetivo.mention} (`{objetivo.name}`)\n"
                    f"📌 Canal: #{canal}\n"
                    f"🕐 Hora: `{hora}`"
                )
            try:
                await message.delete()
            except discord.Forbidden:
                pass
            return

        if message.content.strip().lower().startswith("report!meme"):
            partes_rep = message.content.strip().split(maxsplit=1)
            detalle = partes_rep[1] if len(partes_rep) > 1 else "Sin descripción."
            hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            log_canal = discord.utils.get(message.guild.text_channels, name=CANAL_LOGS)
            if log_canal:
                await log_canal.send(
                    f"🚩 **Reporte de meme inapropiado**\n"
                    f"👤 Reportado por: {message.author.mention} (`{message.author.name}`)\n"
                    f"📝 Descripción: {detalle}\n"
                    f"📌 Canal: #{canal}\n"
                    f"🕐 Hora: `{hora}`\n"
                    f"🔍 Revisa el canal para tomar acción."
                )
            await message.reply(
                f"✅ Tu reporte fue enviado al staff, {message.author.mention}. Lo revisaremos pronto. 🔍",
                delete_after=10
            )
            try:
                await message.delete()
            except discord.Forbidden:
                pass
            return


if __name__ == "__main__":
    if not TOKEN or TOKEN == "TU_TOKEN_AQUI":
        print("ERROR: Falta el token. Agrega STEPPI_TOKEN como variable de entorno.")
    else:
        client.run(TOKEN)
