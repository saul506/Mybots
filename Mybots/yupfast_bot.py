import discord
from discord.ext import commands
import os
import asyncio
import json

TOKEN = os.getenv("BOT_TOKEN", "MTUwNjAyMzc3MDAxNDM1NTQ3Ng.GKFpyu.oWAINRxZ4ORAUaIzOTCZgH0jt69eh4HOHN3y9E")
CANAL_AVISOS = "『⚠』avisos"
CANAL_TICKETS_PANEL = "💰tradeos-sin-scam🤝"
CATEGORIA_TICKETS = "TICKETS"
ROL_SOPORTE = "Soporte"
ROLES_CON_ACCESO = ["Activo", "El amigo de grupo", "Amigo legendario"]
REPUTACION_ARCHIVO = "reputacion.json"

intents = discord.Intents.default()
intents.members = True
intents.guilds = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


def get_canal_avisos(guild):
    return discord.utils.get(guild.text_channels, name=CANAL_AVISOS)


# ── Reputación: cargar y guardar ──────────────────────────────────────────────
def cargar_reputacion():
    if os.path.exists(REPUTACION_ARCHIVO):
        with open(REPUTACION_ARCHIVO, "r") as f:
            return json.load(f)
    return {}

def guardar_reputacion(data):
    with open(REPUTACION_ARCHIVO, "w") as f:
        json.dump(data, f)


@bot.event
async def on_ready():
    print(f"✅ {bot.user} está en línea.")


# ═══════════════════════════════════════════════════════════════════════════════
#  SISTEMA DE TICKETS
# ═══════════════════════════════════════════════════════════════════════════════

class VistaCalificacion(discord.ui.View):
    def __init__(self, canal_id: int):
        super().__init__(timeout=60)
        self.canal_id = canal_id
        self.calificado = False

    async def cerrar_canal(self, interaction: discord.Interaction):
        canal = interaction.guild.get_channel(self.canal_id)
        if canal:
            await canal.send("🔒 Cerrando ticket en 5 segundos...")
            await asyncio.sleep(5)
            await canal.delete(reason="Ticket cerrado tras calificación")

    @discord.ui.button(label="⭐", style=discord.ButtonStyle.secondary, custom_id="rep_1")
    async def rep1(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.registrar(interaction, 1)

    @discord.ui.button(label="⭐⭐", style=discord.ButtonStyle.secondary, custom_id="rep_2")
    async def rep2(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.registrar(interaction, 2)

    @discord.ui.button(label="⭐⭐⭐", style=discord.ButtonStyle.secondary, custom_id="rep_3")
    async def rep3(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.registrar(interaction, 3)

    @discord.ui.button(label="⭐⭐⭐⭐", style=discord.ButtonStyle.secondary, custom_id="rep_4")
    async def rep4(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.registrar(interaction, 4)

    @discord.ui.button(label="⭐⭐⭐⭐⭐", style=discord.ButtonStyle.success, custom_id="rep_5")
    async def rep5(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.registrar(interaction, 5)

    async def registrar(self, interaction: discord.Interaction, estrellas: int):
        if self.calificado:
            await interaction.response.send_message("Ya se registró una calificación para este ticket.", ephemeral=True)
            return
        self.calificado = True
        self.stop()

        nombre_canal = interaction.channel.name
        usuario_id = nombre_canal.replace("ticket-", "")
        miembro_calificado = discord.utils.find(
            lambda m: m.name.lower().replace(" ", "-") == usuario_id,
            interaction.guild.members
        )

        rep = cargar_reputacion()
        if miembro_calificado:
            uid = str(miembro_calificado.id)
            if uid not in rep:
                rep[uid] = {"total": 0, "cantidad": 0}
            rep[uid]["total"] += estrellas
            rep[uid]["cantidad"] += 1
            guardar_reputacion(rep)
            promedio = rep[uid]["total"] / rep[uid]["cantidad"]
            desc = f"{miembro_calificado.mention} recibió **{'⭐' * estrellas}** ({estrellas}/5)\nPromedio: **{promedio:.1f}** ⭐ con **{rep[uid]['cantidad']}** calificación(es)."
        else:
            desc = f"Se registró una calificación de **{'⭐' * estrellas}** ({estrellas}/5)."

        embed = discord.Embed(
            title="⭐ Calificación Registrada",
            description=desc,
            color=discord.Color.gold()
        )
        embed.set_footer(text="YupFast • Sistema de Reputación")
        await interaction.response.send_message(embed=embed)
        await self.cerrar_canal(interaction)


class BotonCerrarTicket(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="🔒 Cerrar Ticket", style=discord.ButtonStyle.danger, custom_id="cerrar_ticket")
    async def cerrar(self, interaction: discord.Interaction, button: discord.ui.Button):
        canal = interaction.channel
        embed = discord.Embed(
            title="⭐ Califica el trade",
            description="Antes de cerrar el ticket, ¿cómo calificarías este intercambio?",
            color=discord.Color.gold()
        )
        embed.set_footer(text="YupFast • Sistema de Reputación")
        await interaction.response.send_message(embed=embed, view=VistaCalificacion(canal.id))


class BotonAbrirTicket(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="🎫 Abrir Ticket", style=discord.ButtonStyle.primary, custom_id="abrir_ticket")
    async def abrir(self, interaction: discord.Interaction, button: discord.ui.Button):
        guild = interaction.guild
        member = interaction.user

        nombres_roles = [r.name for r in member.roles]
        es_admin = member.guild_permissions.administrator
        es_owner = guild.owner_id == member.id
        tiene_acceso = es_admin or es_owner or any(r in nombres_roles for r in ROLES_CON_ACCESO)

        if not tiene_acceso:
            await interaction.response.send_message(
                "❌ No tienes permiso para abrir un ticket. Necesitas uno de estos roles: "
                + ", ".join(f"**{r}**" for r in ROLES_CON_ACCESO),
                ephemeral=True
            )
            return

        canal_existente = discord.utils.get(
            guild.text_channels,
            name=f"ticket-{member.name.lower().replace(' ', '-')}"
        )
        if canal_existente:
            await interaction.response.send_message(
                f"Ya tienes un ticket abierto: {canal_existente.mention}",
                ephemeral=True
            )
            return

        categoria = discord.utils.get(guild.categories, name=CATEGORIA_TICKETS)
        if categoria is None:
            categoria = await guild.create_category(CATEGORIA_TICKETS)

        rol_soporte = discord.utils.get(guild.roles, name=ROL_SOPORTE)

        overwrites = {
            guild.default_role: discord.PermissionOverwrite(view_channel=False),
            member: discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True),
            guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True, manage_channels=True),
        }
        if rol_soporte:
            overwrites[rol_soporte] = discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True)

        for nombre_rol in ROLES_CON_ACCESO:
            rol = discord.utils.get(guild.roles, name=nombre_rol)
            if rol and rol not in overwrites:
                overwrites[rol] = discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True)

        canal_ticket = await guild.create_text_channel(
            name=f"ticket-{member.name.lower().replace(' ', '-')}",
            category=categoria,
            overwrites=overwrites,
            reason=f"Ticket abierto por {member}"
        )

        embed = discord.Embed(
            title="🎫 Ticket Abierto",
            description=f"Hola {member.mention}, el equipo de soporte te atenderá pronto.\n\nExplica tu problema con detalle.",
            color=discord.Color.blurple()
        )
        embed.set_footer(text="YupFast • Sistema de Tickets")

        await canal_ticket.send(embed=embed, view=BotonCerrarTicket())
        await interaction.response.send_message(
            f"✅ Tu ticket fue creado: {canal_ticket.mention}",
            ephemeral=True
        )


@bot.command(name="ticket_panel")
@commands.has_permissions(administrator=True)
async def ticket_panel(ctx):
    canal = discord.utils.get(ctx.guild.text_channels, name=CANAL_TICKETS_PANEL)
    if canal is None:
        await ctx.send(f"⚠️ No encontré el canal `{CANAL_TICKETS_PANEL}`.", ephemeral=True)
        return
    embed = discord.Embed(
        title="🎫 Sistema de Tickets",
        description="¿Necesitas ayuda? Haz clic en el botón de abajo para abrir un ticket y el equipo de soporte te atenderá.",
        color=discord.Color.blurple()
    )
    embed.set_footer(text="YupFast • Sistema de Tickets")
    await canal.send(embed=embed, view=BotonAbrirTicket())
    await ctx.message.delete()


@bot.command(name="rep")
async def ver_reputacion(ctx, usuario: discord.Member = None):
    objetivo = usuario or ctx.author
    rep = cargar_reputacion()
    uid = str(objetivo.id)
    if uid not in rep or rep[uid]["cantidad"] == 0:
        await ctx.send(f"{objetivo.mention} aún no tiene calificaciones.")
        return
    promedio = rep[uid]["total"] / rep[uid]["cantidad"]
    estrellas = "⭐" * round(promedio)
    embed = discord.Embed(
        title=f"⭐ Reputación de {objetivo.display_name}",
        color=discord.Color.gold()
    )
    embed.add_field(name="Promedio", value=f"{estrellas} **{promedio:.1f}/5**", inline=False)
    embed.add_field(name="Total de calificaciones", value=str(rep[uid]["cantidad"]), inline=True)
    embed.set_thumbnail(url=objetivo.display_avatar.url)
    embed.set_footer(text="YupFast • Sistema de Reputación")
    await ctx.send(embed=embed)


# ═══════════════════════════════════════════════════════════════════════════════
#  SISTEMA DE AVISOS
# ═══════════════════════════════════════════════════════════════════════════════

# ── Nuevo rol creado ──────────────────────────────────────────────────────────
@bot.event
async def on_guild_role_create(role):
    canal = get_canal_avisos(role.guild)
    if canal is None:
        return
    embed = discord.Embed(
        title="🆕 Nuevo Rol Creado",
        description=f"Se creó el rol **{role.name}**.",
        color=role.color if role.color.value != 0 else discord.Color.blurple()
    )
    embed.set_footer(text="YupFast • Sistema de avisos")
    await canal.send(embed=embed)


# ── Rol eliminado ─────────────────────────────────────────────────────────────
@bot.event
async def on_guild_role_delete(role):
    canal = get_canal_avisos(role.guild)
    if canal is None:
        return
    embed = discord.Embed(
        title="🗑️ Rol Eliminado",
        description=f"Se eliminó el rol **{role.name}**.",
        color=discord.Color.red()
    )
    embed.set_footer(text="YupFast • Sistema de avisos")
    await canal.send(embed=embed)


# ── Rol actualizado ───────────────────────────────────────────────────────────
@bot.event
async def on_guild_role_update(before, after):
    canal = get_canal_avisos(after.guild)
    if canal is None:
        return
    cambios = []
    if before.name != after.name:
        cambios.append(f"Nombre: **{before.name}** → **{after.name}**")
    if before.color != after.color:
        cambios.append(f"Color: `{before.color}` → `{after.color}`")
    if before.permissions != after.permissions:
        cambios.append("Permisos modificados")
    if not cambios:
        return
    embed = discord.Embed(
        title="✏️ Rol Actualizado",
        description="\n".join(cambios),
        color=discord.Color.orange()
    )
    embed.set_footer(text="YupFast • Sistema de avisos")
    await canal.send(embed=embed)


# ── Bot añadido al servidor ───────────────────────────────────────────────────
@bot.event
async def on_member_join(member):
    canal = get_canal_avisos(member.guild)
    if canal is None:
        return
    if member.bot:
        embed = discord.Embed(
            title="🤖 Bot Añadido",
            description=f"El bot **{member.mention}** (`{member.name}`) se unió al servidor.",
            color=discord.Color.teal()
        )
        embed.set_thumbnail(url=member.display_avatar.url)
        embed.set_footer(text="YupFast • Sistema de avisos")
        await canal.send(embed=embed)


# ── Miembro recibe o pierde un rol ────────────────────────────────────────────
@bot.event
async def on_member_update(before, after):
    canal = get_canal_avisos(after.guild)
    if canal is None:
        return
    roles_agregados = [r for r in after.roles if r not in before.roles]
    roles_removidos = [r for r in before.roles if r not in after.roles]

    if roles_agregados:
        roles_str = ", ".join(r.mention for r in roles_agregados)
        embed = discord.Embed(
            title="➕ Rol Asignado",
            description=f"{after.mention} recibió el rol: {roles_str}",
            color=discord.Color.green()
        )
        embed.set_footer(text="YupFast • Sistema de avisos")
        await canal.send(embed=embed)

    if roles_removidos:
        roles_str = ", ".join(r.mention for r in roles_removidos)
        embed = discord.Embed(
            title="➖ Rol Removido",
            description=f"{after.mention} perdió el rol: {roles_str}",
            color=discord.Color.orange()
        )
        embed.set_footer(text="YupFast • Sistema de avisos")
        await canal.send(embed=embed)


# ── Servidor actualizado ──────────────────────────────────────────────────────
@bot.event
async def on_guild_update(before, after):
    canal = get_canal_avisos(after)
    if canal is None:
        return
    cambios = []
    if before.name != after.name:
        cambios.append(f"Nombre del servidor: **{before.name}** → **{after.name}**")
    if before.icon != after.icon:
        cambios.append("El ícono del servidor fue cambiado.")
    if before.owner != after.owner:
        cambios.append(f"Dueño: {before.owner.mention} → {after.owner.mention}")
    if not cambios:
        return
    embed = discord.Embed(
        title="🔄 Servidor Actualizado",
        description="\n".join(cambios),
        color=discord.Color.blurple()
    )
    embed.set_footer(text="YupFast • Sistema de avisos")
    await canal.send(embed=embed)


@bot.command(name="ayuda")
async def ayuda(ctx):
    embed = discord.Embed(
        title="📖 Comandos de YupFast",
        color=discord.Color.blurple()
    )
    embed.add_field(
        name="🎫 Tickets",
        value=(
            "`!ticket_panel` — Envía el panel de tickets al canal de tradeos *(solo admins)*\n"
            "🔒 Cerrar Ticket — Botón dentro del ticket para cerrarlo y calificar el trade"
        ),
        inline=False
    )
    embed.add_field(
        name="⭐ Reputación",
        value=(
            "`!rep @usuario` — Muestra la reputación de un usuario\n"
            "`!rep` — Muestra tu propia reputación"
        ),
        inline=False
    )
    embed.add_field(
        name="⚠️ Avisos automáticos",
        value=(
            "El bot avisa en `『⚠』avisos` cuando:\n"
            "• Se crea, edita o elimina un rol\n"
            "• Un miembro recibe o pierde un rol\n"
            "• Se añade un bot al servidor\n"
            "• El servidor es actualizado"
        ),
        inline=False
    )
    embed.add_field(
        name="🔐 Roles con acceso a tickets",
        value="`Activo` • `El amigo de grupo` • `Amigo legendario` • Admins • Owner",
        inline=False
    )
    embed.set_footer(text="YupFast • Bot del servidor")
    await ctx.send(embed=embed)


# ═══════════════════════════════════════════════════════════════════════════════
#  TOP REPUTACIÓN
# ═══════════════════════════════════════════════════════════════════════════════

@bot.command(name="toprep")
async def top_reputacion(ctx):
    rep = cargar_reputacion()
    if not rep:
        await ctx.send("Aún no hay calificaciones registradas.")
        return

    ranking = sorted(
        [(uid, datos) for uid, datos in rep.items() if datos["cantidad"] > 0],
        key=lambda x: x[1]["total"] / x[1]["cantidad"],
        reverse=True
    )[:10]

    embed = discord.Embed(
        title="🏆 Top Reputación del Servidor",
        color=discord.Color.gold()
    )
    medallas = ["🥇", "🥈", "🥉"]
    for i, (uid, datos) in enumerate(ranking):
        miembro = ctx.guild.get_member(int(uid))
        nombre = miembro.display_name if miembro else f"Usuario ({uid})"
        promedio = datos["total"] / datos["cantidad"]
        medalla = medallas[i] if i < 3 else f"**#{i+1}**"
        embed.add_field(
            name=f"{medalla} {nombre}",
            value=f"{'⭐' * round(promedio)} **{promedio:.1f}/5** — {datos['cantidad']} calificación(es)",
            inline=False
        )
    embed.set_footer(text="YupFast • Sistema de Reputación")
    await ctx.send(embed=embed)


# ═══════════════════════════════════════════════════════════════════════════════
#  CONTADOR DE MIEMBROS
# ═══════════════════════════════════════════════════════════════════════════════

@bot.command(name="members")
async def ver_miembros(ctx):
    guild = ctx.guild
    total = guild.member_count
    bots = sum(1 for m in guild.members if m.bot)
    humanos = total - bots
    embed = discord.Embed(
        title=f"👥 Miembros de {guild.name}",
        color=discord.Color.blurple()
    )
    embed.add_field(name="Total", value=str(total), inline=True)
    embed.add_field(name="Humanos", value=str(humanos), inline=True)
    embed.add_field(name="Bots", value=str(bots), inline=True)
    embed.set_thumbnail(url=guild.icon.url if guild.icon else None)
    embed.set_footer(text="YupFast • Info del servidor")
    await ctx.send(embed=embed)


# ═══════════════════════════════════════════════════════════════════════════════
#  SISTEMA DE ADVERTENCIAS (STAFF)
# ═══════════════════════════════════════════════════════════════════════════════

advertencias = {}
ROLES_STAFF = ["『🛠️』Administradores Tecnicos", "『Owner』Teto Kasane 🔻🔴🔻"]


def es_staff(member: discord.Member) -> bool:
    if member.guild_permissions.administrator or member.guild.owner_id == member.id:
        return True
    return any(r.name in ROLES_STAFF for r in member.roles)


MAX_ADVERTENCIAS = 20


@bot.command(name="warn")
async def advertir(ctx, usuario: discord.Member, *, razon: str = "No se especificó una razón."):
    if not es_staff(ctx.author):
        await ctx.send("❌ No tienes permiso para usar este comando.")
        return

    uid = str(usuario.id)
    if uid not in advertencias:
        advertencias[uid] = []
    advertencias[uid].append(razon)
    total = len(advertencias[uid])

    embed_usuario = discord.Embed(
        title="⚠️ Has recibido una advertencia",
        description=f"**Razón:** {razon}\n**Total de advertencias:** {total}/{MAX_ADVERTENCIAS}",
        color=discord.Color.orange()
    )
    embed_usuario.set_footer(text=f"Servidor: {ctx.guild.name} • YupFast")
    try:
        await usuario.send(embed=embed_usuario)
    except discord.Forbidden:
        pass

    embed_canal = discord.Embed(
        title="⚠️ Advertencia Emitida",
        description=(
            f"{usuario.mention} recibió una advertencia de {ctx.author.mention}.\n"
            f"**Razón:** {razon}\n"
            f"**Total de advertencias:** {total}/{MAX_ADVERTENCIAS}"
        ),
        color=discord.Color.orange()
    )
    embed_canal.set_footer(text="YupFast • Sistema de Advertencias")
    await ctx.send(embed=embed_canal)

    if total >= MAX_ADVERTENCIAS:
        try:
            try:
                await usuario.send(discord.Embed(
                    title="🔨 Has sido expulsado",
                    description=f"Alcanzaste el máximo de **{MAX_ADVERTENCIAS} advertencias** en **{ctx.guild.name}**.",
                    color=discord.Color.red()
                ))
            except Exception:
                pass
            await usuario.kick(reason=f"Alcanzó el máximo de {MAX_ADVERTENCIAS} advertencias.")
            advertencias[uid] = []
            embed_sancion = discord.Embed(
                title="🔨 Expulsión Automática",
                description=f"{usuario.mention} fue **expulsado** por acumular **{MAX_ADVERTENCIAS} advertencias**.",
                color=discord.Color.red()
            )
            embed_sancion.set_footer(text="YupFast • Sistema de Sanciones")
            await ctx.send(embed=embed_sancion)
        except discord.Forbidden:
            await ctx.send("⚠️ No tengo permisos para expulsar a ese usuario.")

    elif total == 15:
        try:
            silencio = discord.utils.get(ctx.guild.roles, name="Muted") or await ctx.guild.create_role(name="Muted")
            for canal in ctx.guild.channels:
                await canal.set_permissions(silencio, send_messages=False, speak=False)
            await usuario.add_roles(silencio, reason="15 advertencias acumuladas")
            await asyncio.sleep(7200)
            await usuario.remove_roles(silencio, reason="Fin del silencio de 2 horas")
            embed_silencio = discord.Embed(
                title="🔇 Silencio Temporal (2 horas)",
                description=f"{usuario.mention} fue silenciado por **2 horas** por acumular **15 advertencias**.",
                color=discord.Color.dark_orange()
            )
            embed_silencio.set_footer(text="YupFast • Sistema de Sanciones")
            await ctx.send(embed=embed_silencio)
            try:
                await usuario.send(
                    embed=discord.Embed(
                        title="🔇 Fuiste silenciado",
                        description=f"Acumulaste **15 advertencias** en **{ctx.guild.name}**. Silencio de **2 horas**. Próxima sanción a las 20 advertencias: **expulsión**.",
                        color=discord.Color.dark_orange()
                    )
                )
            except discord.Forbidden:
                pass
        except discord.Forbidden:
            await ctx.send("⚠️ No tengo permisos para silenciar a ese usuario.")

    elif total == 10:
        try:
            silencio = discord.utils.get(ctx.guild.roles, name="Muted") or await ctx.guild.create_role(name="Muted")
            for canal in ctx.guild.channels:
                await canal.set_permissions(silencio, send_messages=False, speak=False)
            await usuario.add_roles(silencio, reason="10 advertencias acumuladas")
            await asyncio.sleep(1800)
            await usuario.remove_roles(silencio, reason="Fin del silencio de 30 minutos")
            embed_silencio = discord.Embed(
                title="🔇 Silencio Temporal (30 minutos)",
                description=f"{usuario.mention} fue silenciado por **30 minutos** por acumular **10 advertencias**.",
                color=discord.Color.orange()
            )
            embed_silencio.set_footer(text="YupFast • Sistema de Sanciones")
            await ctx.send(embed=embed_silencio)
            try:
                await usuario.send(
                    embed=discord.Embed(
                        title="🔇 Fuiste silenciado",
                        description=f"Acumulaste **10 advertencias** en **{ctx.guild.name}**. Silencio de **30 minutos**. Próximas sanciones: silencio de 2h a las 15, expulsión a las 20.",
                        color=discord.Color.orange()
                    )
                )
            except discord.Forbidden:
                pass
        except discord.Forbidden:
            await ctx.send("⚠️ No tengo permisos para silenciar a ese usuario.")


@bot.command(name="warns")
async def ver_advertencias(ctx, usuario: discord.Member):
    if not es_staff(ctx.author):
        await ctx.send("❌ No tienes permiso para usar este comando.")
        return
    uid = str(usuario.id)
    lista = advertencias.get(uid, [])
    total = len(lista)
    embed = discord.Embed(
        title=f"⚠️ Advertencias de {usuario.display_name}",
        description=f"Total: **{total}/{MAX_ADVERTENCIAS}** advertencias",
        color=discord.Color.orange()
    )
    if lista:
        for i, razon in enumerate(lista, 1):
            embed.add_field(name=f"Advertencia #{i}", value=razon, inline=False)
    else:
        embed.add_field(name="Sin advertencias", value="Este usuario no tiene advertencias registradas.", inline=False)
    embed.set_thumbnail(url=usuario.display_avatar.url)
    embed.set_footer(text="YupFast • Sistema de Advertencias")
    await ctx.send(embed=embed)


@bot.command(name="clearwarns")
async def limpiar_advertencias(ctx, usuario: discord.Member):
    if not ctx.author.guild_permissions.administrator and ctx.guild.owner_id != ctx.author.id:
        await ctx.send("❌ Solo los administradores pueden limpiar advertencias.")
        return
    uid = str(usuario.id)
    advertencias[uid] = []
    await ctx.send(f"✅ Se limpiaron todas las advertencias de {usuario.mention}.")


@bot.command(name="unmute")
async def quitar_silencio(ctx, usuario: discord.Member):
    if not es_staff(ctx.author):
        await ctx.send("❌ No tienes permiso para usar este comando.")
        return
    silencio = discord.utils.get(ctx.guild.roles, name="Muted")
    if silencio is None or silencio not in usuario.roles:
        await ctx.send(f"{usuario.mention} no está silenciado.")
        return
    await usuario.remove_roles(silencio, reason=f"Silencio removido manualmente por {ctx.author}")
    embed = discord.Embed(
        title="🔊 Silencio Removido",
        description=f"{usuario.mention} fue **des-silenciado** por {ctx.author.mention}.",
        color=discord.Color.green()
    )
    embed.set_footer(text="YupFast • Sistema de Sanciones")
    await ctx.send(embed=embed)
    try:
        await usuario.send(
            embed=discord.Embed(
                title="🔊 Tu silencio fue removido",
                description=f"El staff de **{ctx.guild.name}** removió tu silencio. Ya puedes hablar de nuevo.",
                color=discord.Color.green()
            )
        )
    except discord.Forbidden:
        pass


# ═══════════════════════════════════════════════════════════════════════════════
#  MODERACIÓN EXTRA
# ═══════════════════════════════════════════════════════════════════════════════

@bot.command(name="mute")
async def silenciar(ctx, usuario: discord.Member, minutos: int = 10, *, razon: str = "No se especificó razón."):
    if not es_staff(ctx.author):
        await ctx.send("❌ No tienes permiso para usar este comando.")
        return
    silencio = discord.utils.get(ctx.guild.roles, name="Muted") or await ctx.guild.create_role(name="Muted")
    for canal in ctx.guild.channels:
        await canal.set_permissions(silencio, send_messages=False, speak=False)
    await usuario.add_roles(silencio, reason=razon)
    embed = discord.Embed(
        title="🔇 Usuario Silenciado",
        description=f"{usuario.mention} fue silenciado por **{minutos} minuto(s)**.\n**Razón:** {razon}",
        color=discord.Color.orange()
    )
    embed.set_footer(text="YupFast • Moderación")
    await ctx.send(embed=embed)
    try:
        await usuario.send(embed=discord.Embed(
            title="🔇 Fuiste silenciado",
            description=f"**Servidor:** {ctx.guild.name}\n**Duración:** {minutos} minuto(s)\n**Razón:** {razon}",
            color=discord.Color.orange()
        ))
    except discord.Forbidden:
        pass
    await asyncio.sleep(minutos * 60)
    await usuario.remove_roles(silencio, reason="Fin del silencio")


@bot.command(name="kick")
async def expulsar(ctx, usuario: discord.Member, *, razon: str = "No se especificó razón."):
    if not es_staff(ctx.author):
        await ctx.send("❌ No tienes permiso para usar este comando.")
        return
    try:
        await usuario.send(embed=discord.Embed(
            title="👢 Fuiste expulsado",
            description=f"**Servidor:** {ctx.guild.name}\n**Razón:** {razon}",
            color=discord.Color.red()
        ))
    except discord.Forbidden:
        pass
    await usuario.kick(reason=razon)
    embed = discord.Embed(
        title="👢 Usuario Expulsado",
        description=f"{usuario.mention} fue expulsado por {ctx.author.mention}.\n**Razón:** {razon}",
        color=discord.Color.red()
    )
    embed.set_footer(text="YupFast • Moderación")
    await ctx.send(embed=embed)


@bot.command(name="ban")
@commands.has_permissions(ban_members=True)
async def banear(ctx, usuario: discord.Member, *, razon: str = "No se especificó razón."):
    if not es_staff(ctx.author):
        await ctx.send("❌ No tienes permiso para usar este comando.")
        return
    try:
        await usuario.send(embed=discord.Embed(
            title="🔨 Fuiste baneado",
            description=f"**Servidor:** {ctx.guild.name}\n**Razón:** {razon}",
            color=discord.Color.dark_red()
        ))
    except discord.Forbidden:
        pass
    await usuario.ban(reason=razon)
    embed = discord.Embed(
        title="🔨 Usuario Baneado",
        description=f"{usuario.mention} fue baneado por {ctx.author.mention}.\n**Razón:** {razon}",
        color=discord.Color.dark_red()
    )
    embed.set_footer(text="YupFast • Moderación")
    await ctx.send(embed=embed)


@bot.command(name="unban")
@commands.has_permissions(ban_members=True)
async def desbanear(ctx, *, nombre_usuario: str):
    baneados = [entry async for entry in ctx.guild.bans()]
    objetivo = discord.utils.find(lambda b: str(b.user) == nombre_usuario or b.user.name == nombre_usuario, baneados)
    if objetivo is None:
        await ctx.send(f"No encontré a `{nombre_usuario}` en la lista de baneados.")
        return
    await ctx.guild.unban(objetivo.user)
    await ctx.send(embed=discord.Embed(
        title="✅ Usuario Desbaneado",
        description=f"**{objetivo.user}** fue desbaneado por {ctx.author.mention}.",
        color=discord.Color.green()
    ))


@bot.command(name="clear")
async def limpiar_mensajes(ctx, cantidad: int = 5):
    if not es_staff(ctx.author):
        await ctx.send("❌ No tienes permiso para usar este comando.")
        return
    if cantidad > 100:
        await ctx.send("❌ Solo puedes eliminar hasta 100 mensajes a la vez.")
        return
    await ctx.channel.purge(limit=cantidad + 1)
    msg = await ctx.send(f"✅ Se eliminaron **{cantidad}** mensajes.")
    await asyncio.sleep(3)
    await msg.delete()


# ═══════════════════════════════════════════════════════════════════════════════
#  UTILIDADES
# ═══════════════════════════════════════════════════════════════════════════════

@bot.command(name="ping")
async def ping(ctx):
    latencia = round(bot.latency * 1000)
    color = discord.Color.green() if latencia < 100 else discord.Color.orange() if latencia < 200 else discord.Color.red()
    embed = discord.Embed(
        title="🏓 Pong!",
        description=f"Latencia: **{latencia}ms**",
        color=color
    )
    embed.set_footer(text="YupFast • Sistema")
    await ctx.send(embed=embed)


@bot.command(name="userinfo")
async def info_usuario(ctx, usuario: discord.Member = None):
    objetivo = usuario or ctx.author
    roles = [r.mention for r in objetivo.roles if r.name != "@everyone"]
    embed = discord.Embed(
        title=f"👤 Info de {objetivo.display_name}",
        color=objetivo.color if objetivo.color.value != 0 else discord.Color.blurple()
    )
    embed.set_thumbnail(url=objetivo.display_avatar.url)
    embed.add_field(name="Usuario", value=str(objetivo), inline=True)
    embed.add_field(name="ID", value=str(objetivo.id), inline=True)
    embed.add_field(name="Bot", value="Sí" if objetivo.bot else "No", inline=True)
    embed.add_field(name="Se unió el", value=objetivo.joined_at.strftime("%d/%m/%Y"), inline=True)
    embed.add_field(name="Cuenta creada", value=objetivo.created_at.strftime("%d/%m/%Y"), inline=True)
    embed.add_field(name=f"Roles ({len(roles)})", value=" ".join(roles) if roles else "Ninguno", inline=False)
    embed.set_footer(text="YupFast • Info")
    await ctx.send(embed=embed)


@bot.command(name="serverinfo")
async def info_servidor(ctx):
    guild = ctx.guild
    bots = sum(1 for m in guild.members if m.bot)
    embed = discord.Embed(title=f"🏠 {guild.name}", color=discord.Color.blurple())
    if guild.icon:
        embed.set_thumbnail(url=guild.icon.url)
    embed.add_field(name="Owner", value=guild.owner.mention, inline=True)
    embed.add_field(name="Miembros", value=str(guild.member_count), inline=True)
    embed.add_field(name="Bots", value=str(bots), inline=True)
    embed.add_field(name="Canales", value=str(len(guild.text_channels)), inline=True)
    embed.add_field(name="Roles", value=str(len(guild.roles)), inline=True)
    embed.add_field(name="Creado el", value=guild.created_at.strftime("%d/%m/%Y"), inline=True)
    embed.set_footer(text="YupFast • Info")
    await ctx.send(embed=embed)


@bot.command(name="say")
async def decir(ctx, *, mensaje: str):
    if not es_staff(ctx.author):
        await ctx.send("❌ No tienes permiso para usar este comando.")
        return
    await ctx.message.delete()
    await ctx.send(mensaje)


@bot.command(name="slowmode")
async def modo_lento(ctx, segundos: int = 0):
    if not es_staff(ctx.author):
        await ctx.send("❌ No tienes permiso para usar este comando.")
        return
    await ctx.channel.edit(slowmode_delay=segundos)
    if segundos == 0:
        await ctx.send("✅ Modo lento **desactivado** en este canal.")
    else:
        await ctx.send(f"✅ Modo lento establecido en **{segundos} segundo(s)** en este canal.")


@bot.command(name="avatar")
async def ver_avatar(ctx, usuario: discord.Member = None):
    objetivo = usuario or ctx.author
    embed = discord.Embed(title=f"🖼️ Avatar de {objetivo.display_name}", color=discord.Color.blurple())
    embed.set_image(url=objetivo.display_avatar.url)
    embed.set_footer(text="YupFast • Info")
    await ctx.send(embed=embed)


if __name__ == "__main__":
    bot.run(TOKEN)
