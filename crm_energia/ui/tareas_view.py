"""Vista de tareas y recordatorios."""
import customtkinter as ctk
from datetime import date
from .theme import COLORS, FONT_TITLE, FONT_SUBTITLE, FONT_BODY, FONT_SMALL, PRIORIDADES
from .widgets import make_label, make_entry, make_button, make_combo, BadgeLabel
import database as db
import tkinter.messagebox as mb


class TareasView(ctk.CTkFrame):
    def __init__(self, parent, **kw):
        super().__init__(parent, fg_color=COLORS["bg_dark"], **kw)
        self._build()
        self.refresh()

    def _build(self):
        # Header
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(16, 8))
        ctk.CTkLabel(header, text="Tareas y Recordatorios", font=FONT_TITLE,
                     text_color=COLORS["text_main"]).pack(side="left")
        make_button(header, "+ Nueva tarea", self._new_tarea,
                    color=COLORS["primary"], width=140).pack(side="right")

        # Filtros
        filt_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=10)
        filt_frame.pack(fill="x", padx=20, pady=(0, 10))

        self._solo_pendientes = ctk.BooleanVar(value=True)
        ctk.CTkCheckBox(
            filt_frame, text="Solo pendientes", variable=self._solo_pendientes,
            command=self.refresh,
            fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
            text_color=COLORS["text_main"]
        ).pack(side="left", padx=16, pady=10)

        self._prioridad_filter = make_combo(filt_frame, ["Todas"] + PRIORIDADES, width=160)
        self._prioridad_filter.set("Todas")
        self._prioridad_filter.configure(command=lambda _: self.refresh())
        self._prioridad_filter.pack(side="left", padx=8, pady=10)

        # Lista
        self._list = ctk.CTkScrollableFrame(
            self, fg_color=COLORS["bg_card"], corner_radius=12,
            scrollbar_button_color=COLORS["border"]
        )
        self._list.pack(fill="both", expand=True, padx=20, pady=(0, 16))

    def refresh(self):
        for w in self._list.winfo_children():
            w.destroy()

        solo_pend = self._solo_pendientes.get() if hasattr(self, "_solo_pendientes") else True
        tareas = db.get_all_tareas(solo_pend)

        prioridad_filter = self._prioridad_filter.get() if hasattr(self, "_prioridad_filter") else "Todas"
        if prioridad_filter != "Todas":
            tareas = [t for t in tareas if t["prioridad"] == prioridad_filter]

        if not tareas:
            ctk.CTkLabel(self._list, text="No hay tareas que mostrar.",
                         text_color=COLORS["text_muted"], font=FONT_BODY).pack(pady=30)
            return

        today = date.today()
        for t in tareas:
            self._make_row(t, today)

    def _make_row(self, t, today):
        completada = bool(t["completada"])
        venc_str = t["fecha_vencimiento"] or ""
        vencida = False
        if venc_str and not completada:
            try:
                venc_date = date.fromisoformat(venc_str)
                vencida = venc_date < today
            except ValueError:
                pass

        row_color = COLORS["bg_input"] if not completada else "#1A1A1A"
        if vencida:
            row_color = "#3B1414"

        row = ctk.CTkFrame(self._list, fg_color=row_color, corner_radius=8)
        row.pack(fill="x", padx=8, pady=4)

        # Checkbox completar
        check_var = ctk.BooleanVar(value=completada)
        tid = t["id"]
        chk = ctk.CTkCheckBox(
            row, text="", variable=check_var,
            fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"],
            command=lambda t_id=tid: [db.toggle_tarea(t_id), self.refresh()],
            width=30,
        )
        chk.pack(side="left", padx=(10, 4), pady=10)

        content = ctk.CTkFrame(row, fg_color="transparent")
        content.pack(side="left", fill="both", expand=True, pady=8)

        top = ctk.CTkFrame(content, fg_color="transparent")
        top.pack(fill="x")
        title_color = COLORS["text_muted"] if completada else COLORS["text_main"]
        ctk.CTkLabel(top, text=t["titulo"], font=FONT_BODY,
                     text_color=title_color,
                     anchor="w").pack(side="left")
        BadgeLabel(top, t["prioridad"].upper(),
                   COLORS.get(t["prioridad"], COLORS["border"])).pack(side="left", padx=8)

        if t["cliente_nombre"]:
            BadgeLabel(top, t["cliente_nombre"], COLORS["info"]).pack(side="left", padx=4)

        bottom = ctk.CTkFrame(content, fg_color="transparent")
        bottom.pack(fill="x", pady=(2, 0))

        if t["descripcion"]:
            ctk.CTkLabel(bottom, text=t["descripcion"], font=FONT_SMALL,
                         text_color=COLORS["text_muted"], anchor="w").pack(side="left")

        if venc_str:
            try:
                venc_date = date.fromisoformat(venc_str)
                venc_display = venc_date.strftime("%d/%m/%Y")
                if vencida:
                    badge_c = COLORS["danger"]
                    venc_display += " ⚠ Vencida"
                else:
                    dias = (venc_date - today).days
                    badge_c = COLORS["warning"] if dias <= 7 else COLORS["text_muted"]
                ctk.CTkLabel(bottom, text=f"  {venc_display}", font=FONT_SMALL,
                             text_color=badge_c).pack(side="left")
            except ValueError:
                pass

        # Botones
        actions = ctk.CTkFrame(row, fg_color="transparent")
        actions.pack(side="right", padx=8, pady=8)
        make_button(actions, "Editar",
                    lambda t_id=tid: self._edit_tarea(t_id),
                    color=COLORS["info"], width=70).pack(pady=2)
        make_button(actions, "Borrar",
                    lambda t_id=tid: self._delete_tarea(t_id),
                    color=COLORS["danger"], width=70).pack(pady=2)

    def _new_tarea(self):
        TareaForm(self, on_save=self.refresh)

    def _edit_tarea(self, tarea_id):
        TareaForm(self, tarea_id=tarea_id, on_save=self.refresh)

    def _delete_tarea(self, tarea_id):
        if mb.askyesno("Confirmar", "¿Eliminar esta tarea?"):
            db.delete_tarea(tarea_id)
            self.refresh()


class TareaForm(ctk.CTkToplevel):
    def __init__(self, parent, tarea_id=None, on_save=None):
        super().__init__(parent)
        self._tarea_id = tarea_id
        self._on_save = on_save
        self.title("Nueva tarea" if not tarea_id else "Editar tarea")
        self.geometry("440x460")
        self.resizable(False, False)
        self.configure(fg_color=COLORS["bg_dark"])
        self.grab_set()
        self._build()
        if tarea_id:
            self._load(tarea_id)

    def _build(self):
        ctk.CTkLabel(self, text=self.title(), font=(FONT_SUBTITLE[0], 15, "bold"),
                     text_color=COLORS["text_main"]).pack(pady=(20, 12))

        form = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=12)
        form.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        def row(label, widget_fn, key, r):
            make_label(form, label, FONT_SMALL, COLORS["text_muted"]).grid(
                row=r, column=0, sticky="w", padx=16, pady=(10, 0)
            )
            w = widget_fn()
            w.grid(row=r, column=1, padx=16, pady=(10, 0), sticky="w")
            return w

        self._titulo = make_entry(form, "Título de la tarea", width=260)
        make_label(form, "Título *", FONT_SMALL, COLORS["text_muted"]).grid(
            row=0, column=0, sticky="w", padx=16, pady=(14, 0)
        )
        self._titulo.grid(row=0, column=1, padx=16, pady=(14, 0), sticky="w")

        make_label(form, "Descripción", FONT_SMALL, COLORS["text_muted"]).grid(
            row=1, column=0, sticky="nw", padx=16, pady=(10, 0)
        )
        self._desc = ctk.CTkTextbox(
            form, width=260, height=65,
            fg_color=COLORS["bg_input"], border_color=COLORS["border"],
            text_color=COLORS["text_main"]
        )
        self._desc.grid(row=1, column=1, padx=16, pady=(10, 0), sticky="w")

        make_label(form, "Fecha límite", FONT_SMALL, COLORS["text_muted"]).grid(
            row=2, column=0, sticky="w", padx=16, pady=(10, 0)
        )
        self._fecha = make_entry(form, "AAAA-MM-DD", width=260)
        self._fecha.grid(row=2, column=1, padx=16, pady=(10, 0), sticky="w")

        make_label(form, "Prioridad", FONT_SMALL, COLORS["text_muted"]).grid(
            row=3, column=0, sticky="w", padx=16, pady=(10, 0)
        )
        self._prioridad = make_combo(form, PRIORIDADES, width=260)
        self._prioridad.set("media")
        self._prioridad.grid(row=3, column=1, padx=16, pady=(10, 0), sticky="w")

        # Cliente (opcional)
        make_label(form, "Cliente (opcional)", FONT_SMALL, COLORS["text_muted"]).grid(
            row=4, column=0, sticky="w", padx=16, pady=(10, 0)
        )
        clientes = db.get_all_clientes()
        opciones = ["(ninguno)"] + [f"{c['id']}:{c['nombre']}" for c in clientes]
        self._cliente_combo = make_combo(form, opciones, width=260)
        self._cliente_combo.set("(ninguno)")
        self._cliente_combo.grid(row=4, column=1, padx=16, pady=(10, 14), sticky="w")

        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=(0, 16))
        make_button(btn_frame, "Cancelar", self.destroy,
                    color=COLORS["bg_card"], width=110).pack(side="left", padx=8)
        make_button(btn_frame, "Guardar", self._save,
                    color=COLORS["primary"], width=110).pack(side="left", padx=8)

    def _load(self, tarea_id):
        conn = __import__("database").get_connection()
        t = conn.execute("SELECT * FROM tareas WHERE id=?", (tarea_id,)).fetchone()
        conn.close()
        if not t:
            return
        self._titulo.insert(0, t["titulo"] or "")
        self._desc.insert("1.0", t["descripcion"] or "")
        self._fecha.insert(0, t["fecha_vencimiento"] or "")
        self._prioridad.set(t["prioridad"] or "media")
        if t["cliente_id"]:
            clientes = db.get_all_clientes()
            for c in clientes:
                if c["id"] == t["cliente_id"]:
                    self._cliente_combo.set(f"{c['id']}:{c['nombre']}")
                    break

    def _save(self):
        titulo = self._titulo.get().strip()
        if not titulo:
            return
        cliente_val = self._cliente_combo.get()
        cliente_id = None
        if cliente_val and cliente_val != "(ninguno)":
            try:
                cliente_id = int(cliente_val.split(":")[0])
            except (ValueError, IndexError):
                pass

        data = {
            "titulo": titulo,
            "descripcion": self._desc.get("1.0", "end").strip(),
            "fecha_vencimiento": self._fecha.get().strip() or None,
            "prioridad": self._prioridad.get(),
            "cliente_id": cliente_id,
            "completada": 0,
        }
        if self._tarea_id:
            db.update_tarea(self._tarea_id, data)
        else:
            db.insert_tarea(data)

        if self._on_save:
            self._on_save()
        self.destroy()
