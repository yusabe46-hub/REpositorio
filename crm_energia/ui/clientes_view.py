"""Vista de gestión de clientes + detalle con contratos."""
import customtkinter as ctk
from datetime import date
from .theme import (COLORS, FONT_TITLE, FONT_SUBTITLE, FONT_BODY, FONT_SMALL,
                    ESTADOS_COMERCIALES, TIPOS_SUMINISTRO,
                    ESTADOS_COMERCIALES_LABEL, TIPOS_SUMINISTRO_LABEL)
from .widgets import make_label, make_entry, make_button, make_combo, BadgeLabel
from .cliente_form import ClienteForm
from .contrato_form import ContratoForm
import database as db
import tkinter.messagebox as mb


class ClientesView(ctk.CTkFrame):
    def __init__(self, parent, **kw):
        super().__init__(parent, fg_color=COLORS["bg_dark"], **kw)
        self._selected_id = None
        self._build()
        self.refresh()

    def _build(self):
        # Panel izquierdo: lista
        left = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=12, width=320)
        left.pack(side="left", fill="y", padx=(16, 8), pady=16)
        left.pack_propagate(False)

        # Buscador
        search_frame = ctk.CTkFrame(left, fg_color="transparent")
        search_frame.pack(fill="x", padx=12, pady=(12, 4))
        self._search_var = ctk.StringVar()
        self._search_var.trace_add("write", lambda *_: self._filter_list())
        make_entry(left, "Buscar cliente...", width=220,
                   textvariable=self._search_var).pack(padx=12, pady=4, fill="x")

        # Filtro estado
        self._estado_filter = make_combo(left, ["Todos"] + ESTADOS_COMERCIALES, width=220)
        self._estado_filter.set("Todos")
        self._estado_filter.configure(command=lambda _: self._filter_list())
        self._estado_filter.pack(padx=12, pady=4, fill="x")

        make_button(left, "+ Nuevo cliente", self._new_cliente,
                    color=COLORS["primary"], width=220).pack(padx=12, pady=8)

        # Lista scrollable
        self._list_frame = ctk.CTkScrollableFrame(
            left, fg_color="transparent",
            scrollbar_button_color=COLORS["border"]
        )
        self._list_frame.pack(fill="both", expand=True, padx=8, pady=4)

        # Panel derecho: detalle
        self._detail = ctk.CTkFrame(self, fg_color="transparent")
        self._detail.pack(side="left", fill="both", expand=True, padx=(0, 16), pady=16)
        self._show_placeholder()

    def _show_placeholder(self):
        for w in self._detail.winfo_children():
            w.destroy()
        ctk.CTkLabel(
            self._detail,
            text="Selecciona un cliente\npara ver su ficha",
            font=FONT_SUBTITLE,
            text_color=COLORS["text_muted"],
        ).place(relx=0.5, rely=0.5, anchor="center")

    def refresh(self):
        self._filter_list()

    def _filter_list(self, *_):
        filtro = self._search_var.get() if hasattr(self, "_search_var") else ""
        estado = self._estado_filter.get() if hasattr(self, "_estado_filter") else "Todos"
        estado = "" if estado == "Todos" else estado

        for w in self._list_frame.winfo_children():
            w.destroy()

        clientes = db.get_all_clientes(filtro, estado)
        for c in clientes:
            self._make_row(c)

    def _make_row(self, c):
        color = COLORS.get(c["estado_comercial"], COLORS["border"])
        row = ctk.CTkFrame(
            self._list_frame, fg_color=COLORS["bg_input"], corner_radius=8,
            border_width=2,
            border_color=color if c["id"] == self._selected_id else "transparent",
            cursor="hand2",
        )
        row.pack(fill="x", pady=3, padx=2)

        name_frame = ctk.CTkFrame(row, fg_color="transparent")
        name_frame.pack(fill="x", padx=8, pady=(6, 2))
        ctk.CTkLabel(name_frame, text=c["nombre"], font=FONT_BODY,
                     text_color=COLORS["text_main"], anchor="w").pack(side="left")
        BadgeLabel(name_frame, c["tipo_suministro"].upper(),
                   COLORS.get(c["tipo_suministro"], COLORS["secondary"])).pack(side="right")

        sub_frame = ctk.CTkFrame(row, fg_color="transparent")
        sub_frame.pack(fill="x", padx=8, pady=(0, 6))
        empresa = c["empresa"] or ""
        ctk.CTkLabel(sub_frame, text=empresa, font=FONT_SMALL,
                     text_color=COLORS["text_muted"], anchor="w").pack(side="left")
        BadgeLabel(sub_frame, ESTADOS_COMERCIALES_LABEL.get(c["estado_comercial"], c["estado_comercial"]),
                   COLORS.get(c["estado_comercial"], COLORS["border"])).pack(side="right")

        cliente_id = c["id"]
        row.bind("<Button-1>", lambda e, cid=cliente_id: self._select(cid))
        for child in row.winfo_children():
            child.bind("<Button-1>", lambda e, cid=cliente_id: self._select(cid))
            for subchild in child.winfo_children():
                subchild.bind("<Button-1>", lambda e, cid=cliente_id: self._select(cid))

    def _select(self, cliente_id):
        self._selected_id = cliente_id
        self._show_detail(cliente_id)
        self._filter_list()

    def _new_cliente(self):
        ClienteForm(self, on_save=self.refresh)

    def _show_detail(self, cliente_id):
        for w in self._detail.winfo_children():
            w.destroy()

        c = db.get_cliente(cliente_id)
        if not c:
            return

        # Header cliente
        header = ctk.CTkFrame(self._detail, fg_color=COLORS["bg_card"], corner_radius=12)
        header.pack(fill="x", pady=(0, 10))

        color_estado = COLORS.get(c["estado_comercial"], COLORS["border"])
        ctk.CTkFrame(header, width=6, fg_color=color_estado, corner_radius=4).pack(
            side="left", fill="y", padx=(0, 12), pady=8
        )

        info = ctk.CTkFrame(header, fg_color="transparent")
        info.pack(side="left", fill="both", expand=True, pady=10)

        name_row = ctk.CTkFrame(info, fg_color="transparent")
        name_row.pack(fill="x")
        ctk.CTkLabel(name_row, text=c["nombre"], font=FONT_SUBTITLE,
                     text_color=COLORS["text_main"]).pack(side="left")
        BadgeLabel(name_row,
                   ESTADOS_COMERCIALES_LABEL.get(c["estado_comercial"], c["estado_comercial"]),
                   color_estado).pack(side="left", padx=8)
        BadgeLabel(name_row, TIPOS_SUMINISTRO_LABEL.get(c["tipo_suministro"], ""),
                   COLORS.get(c["tipo_suministro"], COLORS["secondary"])).pack(side="left", padx=4)

        if c["empresa"]:
            ctk.CTkLabel(info, text=c["empresa"], font=FONT_SMALL,
                         text_color=COLORS["text_muted"]).pack(anchor="w")

        # Botones acción
        btn_frame = ctk.CTkFrame(header, fg_color="transparent")
        btn_frame.pack(side="right", padx=12)
        make_button(btn_frame, "Editar", lambda: self._edit_cliente(cliente_id),
                    color=COLORS["info"], width=90).pack(pady=4)
        make_button(btn_frame, "Eliminar", lambda: self._delete_cliente(cliente_id),
                    color=COLORS["danger"], width=90).pack(pady=4)

        # Datos de contacto
        contact_frame = ctk.CTkFrame(self._detail, fg_color=COLORS["bg_card"], corner_radius=12)
        contact_frame.pack(fill="x", pady=(0, 10))

        ctk.CTkLabel(contact_frame, text="Datos de contacto", font=FONT_SMALL,
                     text_color=COLORS["text_muted"]).pack(anchor="w", padx=16, pady=(10, 4))

        grid = ctk.CTkFrame(contact_frame, fg_color="transparent")
        grid.pack(fill="x", padx=16, pady=(0, 10))
        fields = [
            ("Teléfono", c["telefono"]),
            ("Email", c["email"]),
            ("Dirección", c["direccion"]),
            ("CUPS", c["cups"]),
        ]
        for i, (label, val) in enumerate(fields):
            ctk.CTkLabel(grid, text=label + ":", font=FONT_SMALL,
                         text_color=COLORS["text_muted"], width=80, anchor="w").grid(
                row=i // 2, column=(i % 2) * 2, sticky="w", padx=(0, 8), pady=2
            )
            ctk.CTkLabel(grid, text=val or "-", font=FONT_SMALL,
                         text_color=COLORS["text_main"], anchor="w").grid(
                row=i // 2, column=(i % 2) * 2 + 1, sticky="w", pady=2
            )

        if c["notas"]:
            ctk.CTkLabel(contact_frame, text=f"Notas: {c['notas']}", font=FONT_SMALL,
                         text_color=COLORS["text_muted"], wraplength=400, justify="left",
                         anchor="w").pack(padx=16, pady=(0, 10), anchor="w")

        # Contratos
        cont_header = ctk.CTkFrame(self._detail, fg_color="transparent")
        cont_header.pack(fill="x", pady=(0, 4))
        ctk.CTkLabel(cont_header, text="Contratos", font=FONT_SUBTITLE,
                     text_color=COLORS["text_main"]).pack(side="left")
        make_button(cont_header, "+ Añadir contrato",
                    lambda: self._new_contrato(cliente_id),
                    color=COLORS["success"], width=140).pack(side="right")

        self._contratos_frame = ctk.CTkScrollableFrame(
            self._detail, fg_color=COLORS["bg_card"], corner_radius=12, height=220
        )
        self._contratos_frame.pack(fill="x", pady=(0, 10))
        self._load_contratos(cliente_id)

    def _load_contratos(self, cliente_id):
        for w in self._contratos_frame.winfo_children():
            w.destroy()

        contratos = db.get_contratos_by_cliente(cliente_id)
        if not contratos:
            ctk.CTkLabel(self._contratos_frame, text="Sin contratos registrados.",
                         text_color=COLORS["text_muted"]).pack(pady=12)
            return

        today = date.today()
        for ct in contratos:
            row = ctk.CTkFrame(self._contratos_frame, fg_color=COLORS["bg_input"],
                               corner_radius=8)
            row.pack(fill="x", padx=8, pady=4)

            left = ctk.CTkFrame(row, fg_color="transparent")
            left.pack(side="left", fill="both", expand=True, padx=10, pady=8)

            tipo_color = COLORS.get(ct["tipo"], COLORS["secondary"])
            top = ctk.CTkFrame(left, fg_color="transparent")
            top.pack(fill="x")
            BadgeLabel(top, ct["tipo"].upper(), tipo_color).pack(side="left")
            ctk.CTkLabel(top, text=ct["compania"] or "-", font=FONT_BODY,
                         text_color=COLORS["text_main"]).pack(side="left", padx=8)
            ctk.CTkLabel(top, text=ct["tarifa"] or "-", font=FONT_SMALL,
                         text_color=COLORS["text_muted"]).pack(side="left")

            bot = ctk.CTkFrame(left, fg_color="transparent")
            bot.pack(fill="x", pady=(2, 0))

            venc_str = ct["fecha_vencimiento"] or ""
            if venc_str:
                try:
                    venc_date = date.fromisoformat(venc_str)
                    dias = (venc_date - today).days
                    if dias < 0:
                        badge_color = COLORS["danger"]
                        venc_text = f"Vencido hace {abs(dias)}d"
                    elif dias <= 30:
                        badge_color = COLORS["warning"]
                        venc_text = f"Vence en {dias}d"
                    elif dias <= 60:
                        badge_color = COLORS["info"]
                        venc_text = f"Vence en {dias}d"
                    else:
                        badge_color = COLORS["success"]
                        venc_text = f"Vence en {dias}d"
                    ctk.CTkLabel(bot, text=f"Vencimiento: {venc_date.strftime('%d/%m/%Y')}",
                                 font=FONT_SMALL, text_color=COLORS["text_muted"]).pack(side="left")
                    BadgeLabel(bot, venc_text, badge_color).pack(side="left", padx=8)
                except ValueError:
                    ctk.CTkLabel(bot, text=f"Vencimiento: {venc_str}", font=FONT_SMALL,
                                 text_color=COLORS["text_muted"]).pack(side="left")
            else:
                ctk.CTkLabel(bot, text="Sin fecha de vencimiento", font=FONT_SMALL,
                             text_color=COLORS["text_muted"]).pack(side="left")

            if ct["potencia"]:
                ctk.CTkLabel(bot, text=f"  {ct['potencia']} kW", font=FONT_SMALL,
                             text_color=COLORS["text_muted"]).pack(side="left")
            if ct["precio_kwh"]:
                ctk.CTkLabel(bot, text=f"  {ct['precio_kwh']:.4f} €/kWh", font=FONT_SMALL,
                             text_color=COLORS["text_muted"]).pack(side="left")

            actions = ctk.CTkFrame(row, fg_color="transparent")
            actions.pack(side="right", padx=8, pady=8)
            ct_id = ct["id"]
            make_button(actions, "Editar",
                        lambda cid=ct_id: self._edit_contrato(cid, cliente_id),
                        color=COLORS["info"], width=70).pack(pady=2)
            make_button(actions, "Borrar",
                        lambda cid=ct_id: self._delete_contrato(cid, cliente_id),
                        color=COLORS["danger"], width=70).pack(pady=2)

    def _new_contrato(self, cliente_id):
        ContratoForm(self, cliente_id, on_save=lambda: self._load_contratos(cliente_id))

    def _edit_contrato(self, contrato_id, cliente_id):
        ContratoForm(self, cliente_id, contrato_id=contrato_id,
                     on_save=lambda: self._load_contratos(cliente_id))

    def _delete_contrato(self, contrato_id, cliente_id):
        if mb.askyesno("Confirmar", "¿Eliminar este contrato?"):
            db.delete_contrato(contrato_id)
            self._load_contratos(cliente_id)

    def _edit_cliente(self, cliente_id):
        ClienteForm(self, cliente_id=cliente_id,
                    on_save=lambda: [self.refresh(), self._show_detail(cliente_id)])

    def _delete_cliente(self, cliente_id):
        if mb.askyesno("Confirmar", "¿Eliminar este cliente y todos sus contratos?"):
            db.delete_cliente(cliente_id)
            self._selected_id = None
            self._show_placeholder()
            self.refresh()
