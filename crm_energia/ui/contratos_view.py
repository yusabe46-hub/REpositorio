"""Vista global de contratos con alertas de vencimiento."""
import customtkinter as ctk
from datetime import date, timedelta
from .theme import COLORS, FONT_TITLE, FONT_SUBTITLE, FONT_BODY, FONT_SMALL
from .widgets import make_label, make_button, make_combo, BadgeLabel
from .contrato_form import ContratoForm
import database as db
import tkinter.messagebox as mb


class ContratosView(ctk.CTkFrame):
    def __init__(self, parent, **kw):
        super().__init__(parent, fg_color=COLORS["bg_dark"], **kw)
        self._build()
        self.refresh()

    def _build(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(16, 8))
        ctk.CTkLabel(header, text="Contratos Activos", font=FONT_TITLE,
                     text_color=COLORS["text_main"]).pack(side="left")

        # Filtro de alertas
        filt = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=10)
        filt.pack(fill="x", padx=20, pady=(0, 8))
        ctk.CTkLabel(filt, text="Ver vencimientos:", font=FONT_SMALL,
                     text_color=COLORS["text_muted"]).pack(side="left", padx=12, pady=10)

        self._alert_filter = ctk.StringVar(value="todos")
        opciones = [
            ("Todos", "todos"),
            ("Vencidos", "vencidos"),
            ("≤ 30 días", "30"),
            ("≤ 60 días", "60"),
            ("≤ 90 días", "90"),
        ]
        for label, val in opciones:
            ctk.CTkRadioButton(
                filt, text=label, variable=self._alert_filter, value=val,
                command=self.refresh,
                fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
                text_color=COLORS["text_main"]
            ).pack(side="left", padx=8)

        # Tabla
        self._table = ctk.CTkScrollableFrame(
            self, fg_color=COLORS["bg_card"], corner_radius=12,
            scrollbar_button_color=COLORS["border"]
        )
        self._table.pack(fill="both", expand=True, padx=20, pady=(0, 16))

    def refresh(self):
        for w in self._table.winfo_children():
            w.destroy()

        today = date.today()
        filtro = self._alert_filter.get() if hasattr(self, "_alert_filter") else "todos"
        contratos = db.get_contratos_proximos()

        # Aplicar filtro
        def pasa_filtro(ct):
            venc = ct["fecha_vencimiento"]
            if not venc:
                return filtro == "todos"
            try:
                vd = date.fromisoformat(venc)
            except ValueError:
                return filtro == "todos"
            dias = (vd - today).days
            if filtro == "vencidos":
                return dias < 0
            if filtro in ("30", "60", "90"):
                return dias <= int(filtro)
            return True

        contratos = [c for c in contratos if pasa_filtro(c)]

        if not contratos:
            ctk.CTkLabel(self._table, text="No hay contratos que coincidan con el filtro.",
                         text_color=COLORS["text_muted"], font=FONT_BODY).pack(pady=30)
            return

        # Cabecera
        hrow = ctk.CTkFrame(self._table, fg_color=COLORS["bg_input"], corner_radius=6)
        hrow.pack(fill="x", padx=8, pady=(6, 2))
        headers = ["Cliente", "Tipo", "Compañía", "Tarifa", "Potencia", "€/kWh", "Vencimiento", "Días", ""]
        widths = [140, 60, 100, 80, 70, 70, 100, 90, 80]
        for h, w in zip(headers, widths):
            ctk.CTkLabel(hrow, text=h, font=(FONT_SMALL[0], FONT_SMALL[1], "bold"),
                         text_color=COLORS["text_muted"], width=w, anchor="w").pack(
                side="left", padx=4, pady=5
            )

        for ct in contratos:
            venc_str = ct["fecha_vencimiento"] or ""
            if venc_str:
                try:
                    vd = date.fromisoformat(venc_str)
                    dias = (vd - today).days
                    venc_display = vd.strftime("%d/%m/%Y")
                    if dias < 0:
                        row_bg = "#3B1414"
                        dias_text = f"Vencido {abs(dias)}d"
                        badge_c = COLORS["danger"]
                    elif dias <= 30:
                        row_bg = "#3B2A0A"
                        dias_text = f"{dias} días"
                        badge_c = COLORS["warning"]
                    elif dias <= 60:
                        row_bg = "#0A2030"
                        dias_text = f"{dias} días"
                        badge_c = COLORS["info"]
                    else:
                        row_bg = COLORS["bg_input"]
                        dias_text = f"{dias} días"
                        badge_c = COLORS["success"]
                except ValueError:
                    row_bg = COLORS["bg_input"]
                    venc_display = venc_str
                    dias_text = "-"
                    badge_c = COLORS["border"]
            else:
                row_bg = COLORS["bg_input"]
                venc_display = "Sin fecha"
                dias_text = "-"
                badge_c = COLORS["border"]

            row = ctk.CTkFrame(self._table, fg_color=row_bg, corner_radius=6)
            row.pack(fill="x", padx=8, pady=2)

            tipo_c = COLORS.get(ct["tipo"], COLORS["secondary"])
            precio = f"{ct['precio_kwh']:.4f}" if ct["precio_kwh"] else "-"

            cells = [
                (ct["cliente_nombre"], 140),
                (None, 60),  # badge tipo
                (ct["compania"] or "-", 100),
                (ct["tarifa"] or "-", 80),
                (ct["potencia"] or "-", 70),
                (precio, 70),
                (venc_display, 100),
                (None, 90),  # badge días
            ]
            for j, (txt, w) in enumerate(cells):
                if j == 1:
                    BadgeLabel(row, ct["tipo"].upper(), tipo_c).pack(
                        side="left", padx=4, pady=6
                    )
                elif j == 7:
                    BadgeLabel(row, dias_text, badge_c).pack(
                        side="left", padx=4, pady=6
                    )
                else:
                    ctk.CTkLabel(row, text=txt or "-", font=FONT_SMALL,
                                 text_color=COLORS["text_main"], width=w, anchor="w").pack(
                        side="left", padx=4, pady=6
                    )

            ct_id = ct["id"]
            cl_id = ct["cliente_id"]
            make_button(row, "Renovar",
                        lambda cid=ct_id, clid=cl_id: self._renovar(cid, clid),
                        color=COLORS["success"], width=80).pack(
                side="right", padx=6, pady=4
            )

    def _renovar(self, contrato_id, cliente_id):
        ContratoForm(self, cliente_id, contrato_id=contrato_id,
                     on_save=self.refresh)
