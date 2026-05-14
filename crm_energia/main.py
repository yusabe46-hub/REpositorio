"""Punto de entrada del CRM Energía."""
import sys
import os

# Asegurar que el paquete raíz esté en el path
sys.path.insert(0, os.path.dirname(__file__))

import customtkinter as ctk
from ui.theme import COLORS, FONT_BODY, FONT_SMALL
import database as db

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


class Sidebar(ctk.CTkFrame):
    ITEMS = [
        ("⚡ Dashboard", "dashboard"),
        ("👥 Clientes", "clientes"),
        ("📄 Contratos", "contratos"),
        ("✅ Tareas", "tareas"),
    ]

    def __init__(self, parent, on_select, **kw):
        super().__init__(parent, fg_color=COLORS["sidebar"], width=200, corner_radius=0, **kw)
        self._on_select = on_select
        self._buttons = {}
        self._active = None
        self._build()

    def _build(self):
        # Logo con icono de hoja/rayo
        logo_frame = ctk.CTkFrame(self, fg_color="transparent")
        logo_frame.pack(pady=(32, 8), padx=16, fill="x")
        ctk.CTkLabel(
            logo_frame, text="🌿",
            font=("Segoe UI", 32),
            text_color=COLORS["secondary"],
        ).pack()
        ctk.CTkLabel(
            logo_frame, text="CRM Energía",
            font=("Segoe UI", 15, "bold"),
            text_color=COLORS["text_main"],
        ).pack()
        ctk.CTkLabel(
            logo_frame, text="Asesoría Energética",
            font=FONT_SMALL,
            text_color=COLORS["text_muted"],
        ).pack()

        ctk.CTkFrame(self, height=1, fg_color=COLORS["border"]).pack(
            fill="x", padx=20, pady=(16, 14)
        )

        for label, key in self.ITEMS:
            btn = ctk.CTkButton(
                self, text=label,
                fg_color="transparent",
                hover_color=COLORS["primary"],
                text_color=COLORS["text_muted"],
                anchor="w",
                font=FONT_BODY,
                corner_radius=8,
                height=40,
                command=lambda k=key: self._select(k),
            )
            btn.pack(fill="x", padx=12, pady=2)
            self._buttons[key] = btn

        ctk.CTkFrame(self, height=1, fg_color=COLORS["border"]).pack(
            fill="x", padx=20, pady=(14, 0), side="bottom"
        )
        ctk.CTkLabel(
            self, text="v1.0",
            font=FONT_SMALL, text_color=COLORS["text_muted"]
        ).pack(side="bottom", pady=(6, 14))

    def _select(self, key):
        if self._active:
            self._buttons[self._active].configure(
                fg_color="transparent",
                text_color=COLORS["text_muted"]
            )
        self._buttons[key].configure(
            fg_color=COLORS["sidebar_selected"],
            text_color="white"
        )
        self._active = key
        self._on_select(key)

    def select(self, key):
        self._select(key)


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("CRM Asesoría Energética")
        self.geometry("1200x760")
        self.minsize(900, 600)
        self.configure(fg_color=COLORS["bg_dark"])

        db.init_db()
        self._views = {}
        self._build()

    def _build(self):
        self._sidebar = Sidebar(self, on_select=self._show_view)
        self._sidebar.pack(side="left", fill="y")

        self._content = ctk.CTkFrame(self, fg_color=COLORS["bg_dark"], corner_radius=0)
        self._content.pack(side="left", fill="both", expand=True)

        self._sidebar.select("dashboard")

    def _get_view(self, key):
        if key not in self._views:
            if key == "dashboard":
                from ui.dashboard_view import DashboardView
                self._views[key] = DashboardView(self._content)
            elif key == "clientes":
                from ui.clientes_view import ClientesView
                self._views[key] = ClientesView(self._content)
            elif key == "contratos":
                from ui.contratos_view import ContratosView
                self._views[key] = ContratosView(self._content)
            elif key == "tareas":
                from ui.tareas_view import TareasView
                self._views[key] = TareasView(self._content)
        return self._views[key]

    def _show_view(self, key):
        for view in self._views.values():
            view.pack_forget()

        view = self._get_view(key)
        view.pack(fill="both", expand=True)

        if hasattr(view, "refresh"):
            view.refresh()


if __name__ == "__main__":
    app = App()
    app.mainloop()
