"""Vista principal: Dashboard con vencimientos y estadísticas."""
import customtkinter as ctk
from datetime import date
from .theme import COLORS, FONT_TITLE, FONT_BODY, FONT_SMALL, FONT_SUBTITLE
from .widgets import StatCard, BadgeLabel, make_label
import database as db


class DashboardView(ctk.CTkFrame):
    def __init__(self, parent, **kw):
        super().__init__(parent, fg_color=COLORS["bg_dark"], **kw)
        self._build()

    def _build(self):
        # ── Cabecera ──────────────────────────────────────────────────────────
        top = ctk.CTkFrame(self, fg_color="transparent")
        top.pack(fill="x", padx=28, pady=(18, 12))
        ctk.CTkLabel(top, text="Dashboard", font=FONT_TITLE,
                     text_color=COLORS["text_main"]).pack(side="left")
        ctk.CTkLabel(top,
                     text=f"📅  {date.today().strftime('%A, %d de %B de %Y').capitalize()}",
                     font=FONT_SMALL, text_color=COLORS["text_muted"]).pack(side="right")

        # Separador con acento verde
        sep = ctk.CTkFrame(self, height=2, fg_color=COLORS["border"], corner_radius=0)
        sep.pack(fill="x", padx=28, pady=(0, 14))
        ctk.CTkFrame(sep, width=80, height=2,
                     fg_color=COLORS["secondary"], corner_radius=0).pack(side="left")

        # ── Tarjetas ──────────────────────────────────────────────────────────
        self._cards_frame = ctk.CTkFrame(self, fg_color="transparent")
        self._cards_frame.pack(fill="x", padx=28, pady=(0, 14))

        # ── Vencimientos ─────────────────────────────────────────────────────
        def section_label(text):
            f = ctk.CTkFrame(self, fg_color="transparent")
            f.pack(fill="x", padx=28, pady=(0, 6))
            ctk.CTkFrame(f, width=3, height=18, fg_color=COLORS["secondary"],
                         corner_radius=2).pack(side="left", padx=(0, 10))
            ctk.CTkLabel(f, text=text, font=FONT_SUBTITLE,
                         text_color=COLORS["text_main"]).pack(side="left")

        section_label("Contratos próximos a vencer")
        self._venc_frame = ctk.CTkScrollableFrame(
            self, fg_color=COLORS["bg_card"], corner_radius=12,
            border_width=1, border_color=COLORS["border"], height=230,
            scrollbar_button_color=COLORS["border"],
        )
        self._venc_frame.pack(fill="x", padx=28, pady=(0, 14))

        # ── Pipeline ─────────────────────────────────────────────────────────
        section_label("Pipeline comercial")
        self._pipeline_frame = ctk.CTkFrame(self, fg_color="transparent")
        self._pipeline_frame.pack(fill="x", padx=28, pady=(0, 20))

        self.refresh()

    def refresh(self):
        stats = db.get_stats()

        # ── Cards ─────────────────────────────────────────────────────────────
        for w in self._cards_frame.winfo_children():
            w.destroy()

        card_data = [
            ("Clientes totales",   stats["total_clientes"],        COLORS["secondary"]),
            ("Contratos activos",  stats["contratos_activos"],     COLORS["success_light"]),
            ("Vencidos",           stats["contratos_vencidos"],    COLORS["danger_light"]),
            ("Vencen ≤ 30 días",   stats["vencen_30"],             COLORS["warning_light"]),
            ("Vencen ≤ 60 días",   stats["vencen_60"],             COLORS["info_light"]),
            ("Tareas pendientes",  stats["tareas_pendientes"],     COLORS["warning"]),
        ]
        for i, (title, val, color) in enumerate(card_data):
            card = StatCard(self._cards_frame, title, val, color)
            card.grid(row=0, column=i, padx=6, pady=0, sticky="nsew")
            self._cards_frame.columnconfigure(i, weight=1)

        # ── Tabla vencimientos ────────────────────────────────────────────────
        for w in self._venc_frame.winfo_children():
            w.destroy()

        contratos = db.get_contratos_proximos()
        today = date.today()

        # Fila cabecera
        hrow = ctk.CTkFrame(self._venc_frame, fg_color=COLORS["bg_input"], corner_radius=8)
        hrow.pack(fill="x", padx=10, pady=(8, 4))
        for txt, w in [("Cliente", 150), ("Compañía", 110), ("Tarifa", 80),
                       ("Tipo", 55), ("Vencimiento", 110), ("", 1)]:
            ctk.CTkLabel(hrow, text=txt, width=w, anchor="w",
                         font=(FONT_SMALL[0], FONT_SMALL[1], "bold"),
                         text_color=COLORS["text_muted"]).pack(side="left", padx=10, pady=7)

        if not contratos:
            ctk.CTkLabel(self._venc_frame, text="No hay contratos activos registrados.",
                         text_color=COLORS["text_muted"], font=FONT_BODY).pack(pady=24)
        else:
            for ct in contratos:
                venc_str = ct["fecha_vencimiento"] or ""
                if venc_str:
                    try:
                        vd = date.fromisoformat(venc_str)
                        dias = (vd - today).days
                        if dias < 0:
                            row_bg    = "#2E1010"
                            dias_text = f"⚠ Vencido hace {abs(dias)}d"
                            badge_c   = COLORS["danger"]
                        elif dias <= 30:
                            row_bg    = "#2E1E00"
                            dias_text = f"🔶 {dias} días"
                            badge_c   = COLORS["warning_light"]
                        elif dias <= 60:
                            row_bg    = "#0D1E1C"
                            dias_text = f"🔵 {dias} días"
                            badge_c   = COLORS["info_light"]
                        else:
                            row_bg    = COLORS["bg_card"]
                            dias_text = f"✅ {dias} días"
                            badge_c   = COLORS["success_light"]
                        venc_display = vd.strftime("%d/%m/%Y")
                    except ValueError:
                        row_bg = COLORS["bg_card"]
                        venc_display = venc_str
                        dias_text = "-"
                        badge_c = COLORS["border"]
                else:
                    row_bg = COLORS["bg_card"]
                    venc_display = "—"
                    dias_text = "Sin fecha"
                    badge_c = COLORS["border"]

                row = ctk.CTkFrame(self._venc_frame, fg_color=row_bg, corner_radius=8)
                row.pack(fill="x", padx=10, pady=3)

                tipo_c = COLORS.get(ct["tipo"], COLORS["secondary"])
                for txt, w in [
                    (ct["cliente_nombre"], 150),
                    (ct["compania"] or "—", 110),
                    (ct["tarifa"] or "—", 80),
                ]:
                    ctk.CTkLabel(row, text=txt, width=w, anchor="w",
                                 font=FONT_SMALL, text_color=COLORS["text_main"]).pack(
                        side="left", padx=10, pady=9
                    )

                BadgeLabel(row, ct["tipo"].upper(), tipo_c).pack(side="left", padx=4, pady=9)
                ctk.CTkLabel(row, text=venc_display, width=100, anchor="w",
                             font=FONT_SMALL, text_color=COLORS["text_muted"]).pack(
                    side="left", padx=10, pady=9
                )
                BadgeLabel(row, dias_text, badge_c).pack(side="right", padx=14, pady=9)

        # ── Pipeline ─────────────────────────────────────────────────────────
        for w in self._pipeline_frame.winfo_children():
            w.destroy()

        pipeline_items = [
            ("🔵  Prospectos",  stats["pipeline_prospecto"],  "prospecto"),
            ("🟡  Negociación", stats["pipeline_negociacion"], "negociacion"),
            ("🟢  Cerrados",    stats["pipeline_cerrado"],    "cerrado"),
            ("🔴  Perdidos",    stats["pipeline_perdido"],    "perdido"),
        ]
        for i, (label, count, key) in enumerate(pipeline_items):
            col = ctk.CTkFrame(
                self._pipeline_frame,
                fg_color=COLORS["bg_card"],
                corner_radius=12,
                border_width=2,
                border_color=COLORS.get(key, COLORS["border"]),
            )
            col.grid(row=0, column=i, padx=8, pady=0, sticky="nsew")
            self._pipeline_frame.columnconfigure(i, weight=1)
            ctk.CTkLabel(col, text=label, font=FONT_BODY,
                         text_color=COLORS["text_muted"]).pack(pady=(16, 4), padx=16, anchor="w")
            ctk.CTkLabel(col, text=str(count), font=("Segoe UI", 32, "bold"),
                         text_color=COLORS.get(key, COLORS["secondary"])).pack(
                pady=(0, 16), padx=16, anchor="w"
            )
