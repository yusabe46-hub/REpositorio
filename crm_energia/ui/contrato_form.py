"""Formulario modal para crear/editar contrato."""
import customtkinter as ctk
from .theme import COLORS, FONT_SUBTITLE, FONT_SMALL
from .theme import TIPOS_SUMINISTRO, ESTADOS_CONTRATO, COMPANIAS
from .widgets import make_label, make_entry, make_button, make_combo
import database as db


class ContratoForm(ctk.CTkToplevel):
    def __init__(self, parent, cliente_id, contrato_id=None, on_save=None):
        super().__init__(parent)
        self._cliente_id = cliente_id
        self._contrato_id = contrato_id
        self._on_save = on_save
        self.title("Nuevo contrato" if not contrato_id else "Editar contrato")
        self.geometry("480x580")
        self.resizable(False, False)
        self.configure(fg_color=COLORS["bg_dark"])
        self.grab_set()
        self._build()
        if contrato_id:
            self._load(contrato_id)

    def _build(self):
        ctk.CTkLabel(self, text=self.title(), font=FONT_SUBTITLE,
                     text_color=COLORS["text_main"]).pack(pady=(20, 12))

        form = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=12)
        form.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        # Tipo
        make_label(form, "Tipo *", FONT_SMALL, COLORS["text_muted"]).grid(
            row=0, column=0, sticky="w", padx=16, pady=(12, 0)
        )
        self._tipo = make_combo(form, ["luz", "gas"], width=280)
        self._tipo.grid(row=0, column=1, padx=16, pady=(12, 0), sticky="w")

        # Compañía
        make_label(form, "Compañía", FONT_SMALL, COLORS["text_muted"]).grid(
            row=1, column=0, sticky="w", padx=16, pady=(8, 0)
        )
        self._compania = make_combo(form, COMPANIAS, width=280)
        self._compania.grid(row=1, column=1, padx=16, pady=(8, 0), sticky="w")

        # Campos texto
        text_fields = [
            ("Tarifa", "tarifa", "2.0TD, 3.0TD..."),
            ("Potencia (kW)", "potencia", "3.45, 5.75..."),
            ("Precio €/kWh", "precio_kwh", "0.125"),
            ("Inicio (AAAA-MM-DD)", "fecha_inicio", "2024-01-01"),
            ("Vencimiento (AAAA-MM-DD) *", "fecha_vencimiento", "2025-01-01"),
        ]
        self._vars = {}
        for i, (label, key, ph) in enumerate(text_fields, start=2):
            make_label(form, label, FONT_SMALL, COLORS["text_muted"]).grid(
                row=i, column=0, sticky="w", padx=16, pady=(8, 0)
            )
            e = make_entry(form, ph, width=280)
            e.grid(row=i, column=1, padx=16, pady=(8, 0), sticky="w")
            self._vars[key] = e

        # Estado
        row = 2 + len(text_fields)
        make_label(form, "Estado", FONT_SMALL, COLORS["text_muted"]).grid(
            row=row, column=0, sticky="w", padx=16, pady=(8, 0)
        )
        self._estado = make_combo(form, ESTADOS_CONTRATO, width=280)
        self._estado.grid(row=row, column=1, padx=16, pady=(8, 0), sticky="w")

        # Notas
        row += 1
        make_label(form, "Notas", FONT_SMALL, COLORS["text_muted"]).grid(
            row=row, column=0, sticky="nw", padx=16, pady=(8, 0)
        )
        self._notas = ctk.CTkTextbox(
            form, width=280, height=60,
            fg_color=COLORS["bg_input"], border_color=COLORS["border"],
            text_color=COLORS["text_main"]
        )
        self._notas.grid(row=row, column=1, padx=16, pady=(8, 12), sticky="w")

        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=(0, 16))
        make_button(btn_frame, "Cancelar", self.destroy,
                    color=COLORS["bg_card"], width=110).pack(side="left", padx=8)
        make_button(btn_frame, "Guardar", self._save,
                    color=COLORS["primary"], width=110).pack(side="left", padx=8)

    def _load(self, contrato_id):
        conn = __import__("database").get_connection()
        c = conn.execute("SELECT * FROM contratos WHERE id=?", (contrato_id,)).fetchone()
        conn.close()
        if not c:
            return
        self._tipo.set(c["tipo"] or "luz")
        self._compania.set(c["compania"] or "")
        for key, entry in self._vars.items():
            entry.insert(0, c[key] or "")
        self._estado.set(c["estado"] or "activo")
        self._notas.insert("1.0", c["notas"] or "")

    def _save(self):
        data = {key: entry.get().strip() for key, entry in self._vars.items()}
        data["tipo"] = self._tipo.get()
        data["compania"] = self._compania.get()
        data["estado"] = self._estado.get()
        data["notas"] = self._notas.get("1.0", "end").strip()
        data["cliente_id"] = self._cliente_id

        if not data.get("fecha_vencimiento"):
            return

        try:
            if data["precio_kwh"]:
                data["precio_kwh"] = float(data["precio_kwh"])
            else:
                data["precio_kwh"] = None
        except ValueError:
            data["precio_kwh"] = None

        if self._contrato_id:
            db.update_contrato(self._contrato_id, data)
        else:
            db.insert_contrato(data)

        if self._on_save:
            self._on_save()
        self.destroy()
