"""Vista principal: Dashboard con vencimientos y estadísticas."""
import customtkinter as ctk
from datetime import date, timedelta
from .theme import COLORS, FONT_TITLE, FONT_BODY, FONT_SMALL, FONT_SUBTITLE
from .widgets import StatCard, BadgeLabel, make_label
import database as db


class DashboardView(ctk.CTkFrame):
    def __init__(self, parent, **kw):
        super().__init__(parent, fg_color=COLORS["bg_dark"], **kw)
        self._build()

    def _build(self):
        # Título
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=24, pady=(20, 8))
        ctk.CTkLabel(header, text="⚡ Dashboard", font=FONT_TITLE,
                     text_color=COLORS["text_main"]).pack(side="left")
        ctk.CTkLabel(header, text=f"Hoy: {date.today().strftime('%d/%m/%Y')}",
                     font=FONT_SMALL, text_color=COLORS["text_muted"]).pack(side="right", pady=8)

        # Cards de estadísticas
        self._cards_frame = ctk.CTkFrame(self, fg_color="transparent")
        self._cards_frame.pack(fill="x", padx=24, pady=8)

        # Tabla vencimientos próximos
        ctk.CTkLabel(self, text="Contratos próximos a vencer",
                     font=FONT_SUBTITLE, text_color=COLORS["text_main"]).pack(
            anchor="w", padx=24, pady=(16, 4)
        )

        self._venc_frame = ctk.CTkScrollableFrame(
            self, fg_color=COLORS["bg_card"], corner_radius=12, height=280
        )
        self._venc_frame.pack(fill="x", padx=24, pady=(0, 12))

        # Pipeline visual
        ctk.CTkLabel(self, text="Pipeline comercial",
                     font=FONT_SUBTITLE, text_color=COLORS["text_main"]).pack(
            anchor="w", padx=24, pady=(8, 4)
        )
        self._pipeline_frame = ctk.CTkFrame(self, fg_color="transparent")
        self._pipeline_frame.pack(fill="x", padx=24, pady=(0, 16))

        self.refresh()

    def refresh(self):
        stats = db.get_stats()

        # Limpiar cards
        for w in self._cards_frame.winfo_children():
            w.destroy()

        card_data = [
            ("Clientes totales", stats["total_clientes"], COLORS["secondary"]),
            ("Contratos activos", stats["contratos_activos"], COLORS["success_light"]),
            ("Vencidos", stats["contratos_vencidos"], COLORS["danger_light"]),
            ("Vencen en 30 días", stats["vencen_30"], COLORS["warning_light"]),
            ("Vencen en 60 días", stats["vencen_60"], COLORS["info_light"]),
            ("Tareas pendientes", stats["tareas_pendientes"], COLORS["warning"]),
        ]
        for i, (title, val, color) in enumerate(card_data):
            card = StatCard(self._cards_frame, title, val, color, width=155)
            card.grid(row=0, column=i, padx=6, pady=4, sticky="nsew")
            self._cards_frame.columnconfigure(i, weight=1)

        # Vencimientos
        for w in self._venc_frame.winfo_children():
            w.destroy()

        contratos = db.get_contratos_proximos()
        today = date.today()

        # Cabecera tabla
        headers = ["Cliente", "Compañía", "Tarifa", "Tipo", "Vencimiento", "Estado", "Días"]
        cols = [0.22, 0.16, 0.12, 0.08, 0.14, 0.14, 0.08]
        hrow = ctk.CTkFrame(self._venc_frame, fg_color=COLORS["bg_input"], corner_radius=6)
        hrow.pack(fill="x", padx=8, pady=(6, 2))
        for j, (h, w) in enumerate(zip(headers, cols)):
            ctk.CTkLabel(hrow, text=h, font=(FONT_SMALL[0], FONT_SMALL[1], "bold"),
                         text_color=COLORS["text_muted"]).pack(side="left", padx=8, pady=4)

        if not contratos:
            ctk.CTkLabel(self._venc_frame, text="No hay contratos activos registrados.",
                         text_color=COLORS["text_muted"]).pack(pady=20)
        else:
            for contrato in contratos:
                venc_str = contrato["fecha_vencimiento"] or ""
                if venc_str:
                    try:
                        venc_date = date.fromisoformat(venc_str)
                        dias = (venc_date - today).days
                        if dias < 0:
                            row_color = "#3B1414"
                            dias_text = f"Vencido {abs(dias)}d"
                            badge_color = COLORS["danger"]
                        elif dias <= 30:
                            row_color = "#3B2A0A"
                            dias_text = f"{dias} días"
                            badge_color = COLORS["warning"]
                        elif dias <= 60:
                            row_color = "#1A2A1A"
                            dias_text = f"{dias} días"
                            badge_color = COLORS["info"]
                        else:
                            row_color = COLORS["bg_card"]
                            dias_text = f"{dias} días"
                            badge_color = COLORS["success"]
                        venc_display = venc_date.strftime("%d/%m/%Y")
                    except ValueError:
                        dias = 9999
                        dias_text = "-"
                        badge_color = COLORS["border"]
                        row_color = COLORS["bg_card"]
                        venc_display = venc_str
                else:
                    dias = 9999
                    dias_text = "Sin fecha"
                    badge_color = COLORS["border"]
                    row_color = COLORS["bg_card"]
                    venc_display = "-"

                row = ctk.CTkFrame(self._venc_frame, fg_color=row_color, corner_radius=6)
                row.pack(fill="x", padx=8, pady=2)

                tipo_color = COLORS.get(contrato["tipo"], COLORS["secondary"])
                cells = [
                    contrato["cliente_nombre"],
                    contrato["compania"] or "-",
                    contrato["tarifa"] or "-",
                ]
                for cell_text in cells:
                    ctk.CTkLabel(row, text=cell_text, font=FONT_SMALL,
                                 text_color=COLORS["text_main"], anchor="w",
                                 width=120).pack(side="left", padx=8, pady=5)

                BadgeLabel(row, contrato["tipo"].upper(), tipo_color).pack(
                    side="left", padx=4, pady=5
                )
                ctk.CTkLabel(row, text=venc_display, font=FONT_SMALL,
                             text_color=COLORS["text_muted"]).pack(side="left", padx=12, pady=5)
                BadgeLabel(row, contrato["estado"].capitalize(), COLORS["success"]).pack(
                    side="left", padx=4, pady=5
                )
                BadgeLabel(row, dias_text, badge_color).pack(
                    side="right", padx=12, pady=5
                )

        # Pipeline
        for w in self._pipeline_frame.winfo_children():
            w.destroy()

        pipeline_items = [
            ("Prospectos", stats["pipeline_prospecto"], "prospecto"),
            ("Negociación", stats["pipeline_negociacion"], "negociacion"),
            ("Cerrados", stats["pipeline_cerrado"], "cerrado"),
            ("Perdidos", stats["pipeline_perdido"], "perdido"),
        ]
        for i, (label, count, key) in enumerate(pipeline_items):
            col = ctk.CTkFrame(self._pipeline_frame, fg_color=COLORS["bg_card"],
                               corner_radius=10, border_width=2,
                               border_color=COLORS.get(key, COLORS["border"]))
            col.grid(row=0, column=i, padx=8, pady=4, sticky="nsew")
            self._pipeline_frame.columnconfigure(i, weight=1)
            ctk.CTkLabel(col, text=label, font=FONT_SMALL,
                         text_color=COLORS["text_muted"]).pack(pady=(10, 2))
            ctk.CTkLabel(col, text=str(count), font=("Segoe UI", 26, "bold"),
                         text_color=COLORS.get(key, COLORS["secondary"])).pack(pady=(0, 10))
