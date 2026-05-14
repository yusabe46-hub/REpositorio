"""Formulario modal para crear/editar cliente."""
import customtkinter as ctk
from .theme import COLORS, FONT_SUBTITLE, FONT_BODY, FONT_SMALL
from .theme import TIPOS_SUMINISTRO, ESTADOS_COMERCIALES, COMPANIAS
from .widgets import make_label, make_entry, make_button, make_combo
import database as db


class ClienteForm(ctk.CTkToplevel):
    def __init__(self, parent, cliente_id=None, on_save=None):
        super().__init__(parent)
        self._cliente_id = cliente_id
        self._on_save = on_save
        self.title("Nuevo cliente" if not cliente_id else "Editar cliente")
        self.geometry("520x620")
        self.resizable(False, False)
        self.configure(fg_color=COLORS["bg_dark"])
        self.grab_set()
        self._build()
        if cliente_id:
            self._load(cliente_id)

    def _build(self):
        ctk.CTkLabel(self, text=self.title(), font=FONT_SUBTITLE,
                     text_color=COLORS["text_main"]).pack(pady=(20, 12))

        form = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=12)
        form.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        fields = [
            ("Nombre *", "nombre", "Nombre completo"),
            ("Empresa", "empresa", "Nombre de empresa"),
            ("Teléfono", "telefono", "612 345 678"),
            ("Email", "email", "correo@ejemplo.com"),
            ("Dirección", "direccion", "Calle, nº, ciudad"),
            ("CUPS", "cups", "ES0031..."),
        ]

        self._vars = {}
        for i, (label, key, placeholder) in enumerate(fields):
            make_label(form, label, FONT_SMALL, COLORS["text_muted"]).grid(
                row=i, column=0, sticky="w", padx=16, pady=(8, 0)
            )
            entry = make_entry(form, placeholder, width=300)
            entry.grid(row=i, column=1, padx=16, pady=(8, 0), sticky="w")
            self._vars[key] = entry

        # Tipo suministro
        row = len(fields)
        make_label(form, "Tipo suministro", FONT_SMALL, COLORS["text_muted"]).grid(
            row=row, column=0, sticky="w", padx=16, pady=(8, 0)
        )
        self._tipo_combo = make_combo(form, TIPOS_SUMINISTRO, width=300)
        self._tipo_combo.grid(row=row, column=1, padx=16, pady=(8, 0), sticky="w")

        # Estado comercial
        row += 1
        make_label(form, "Estado comercial", FONT_SMALL, COLORS["text_muted"]).grid(
            row=row, column=0, sticky="w", padx=16, pady=(8, 0)
        )
        self._estado_combo = make_combo(form, ESTADOS_COMERCIALES, width=300)
        self._estado_combo.grid(row=row, column=1, padx=16, pady=(8, 0), sticky="w")

        # Notas
        row += 1
        make_label(form, "Notas", FONT_SMALL, COLORS["text_muted"]).grid(
            row=row, column=0, sticky="nw", padx=16, pady=(8, 0)
        )
        self._notas = ctk.CTkTextbox(
            form, width=300, height=70,
            fg_color=COLORS["bg_input"], border_color=COLORS["border"],
            text_color=COLORS["text_main"]
        )
        self._notas.grid(row=row, column=1, padx=16, pady=(8, 8), sticky="w")

        # Botones
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=(0, 16))
        make_button(btn_frame, "Cancelar", self.destroy,
                    color=COLORS["bg_card"], width=110).pack(side="left", padx=8)
        make_button(btn_frame, "Guardar", self._save,
                    color=COLORS["primary"], width=110).pack(side="left", padx=8)

    def _load(self, cliente_id):
        c = db.get_cliente(cliente_id)
        if not c:
            return
        for key, entry in self._vars.items():
            entry.insert(0, c[key] or "")
        self._tipo_combo.set(c["tipo_suministro"] or "luz")
        self._estado_combo.set(c["estado_comercial"] or "prospecto")
        self._notas.insert("1.0", c["notas"] or "")

    def _save(self):
        data = {key: entry.get().strip() for key, entry in self._vars.items()}
        if not data["nombre"]:
            ctk.CTkLabel(self, text="El nombre es obligatorio.",
                         text_color=COLORS["danger_light"]).pack()
            return
        data["tipo_suministro"] = self._tipo_combo.get()
        data["estado_comercial"] = self._estado_combo.get()
        data["notas"] = self._notas.get("1.0", "end").strip()

        if self._cliente_id:
            db.update_cliente(self._cliente_id, data)
        else:
            db.insert_cliente(data)

        if self._on_save:
            self._on_save()
        self.destroy()
