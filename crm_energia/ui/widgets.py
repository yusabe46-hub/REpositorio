"""Widgets reutilizables."""
import customtkinter as ctk
from .theme import COLORS, FONT_BODY, FONT_SMALL, FONT_SUBTITLE


def make_label(parent, text, font=FONT_BODY, color=None, **kw):
    return ctk.CTkLabel(
        parent, text=text, font=font,
        text_color=color or COLORS["text_main"], **kw
    )


def make_entry(parent, placeholder="", width=220, **kw):
    return ctk.CTkEntry(
        parent,
        placeholder_text=placeholder,
        width=width,
        fg_color=COLORS["bg_input"],
        border_color=COLORS["border"],
        text_color=COLORS["text_main"],
        placeholder_text_color=COLORS["text_muted"],
        **kw,
    )


def make_button(parent, text, command=None, color=None, width=120, **kw):
    return ctk.CTkButton(
        parent,
        text=text,
        command=command,
        fg_color=color or COLORS["primary"],
        hover_color=COLORS["primary_hover"],
        width=width,
        font=FONT_BODY,
        **kw,
    )


def make_combo(parent, values, width=180, **kw):
    return ctk.CTkComboBox(
        parent,
        values=values,
        width=width,
        fg_color=COLORS["bg_input"],
        border_color=COLORS["border"],
        button_color=COLORS["primary"],
        button_hover_color=COLORS["primary_hover"],
        dropdown_fg_color=COLORS["bg_card"],
        text_color=COLORS["text_main"],
        dropdown_text_color=COLORS["text_main"],
        **kw,
    )


class StatCard(ctk.CTkFrame):
    """Tarjeta de estadística con valor grande."""

    def __init__(self, parent, title, value, color=None, **kw):
        super().__init__(
            parent,
            fg_color=COLORS["bg_card"],
            corner_radius=14,
            border_width=1,
            border_color=color or COLORS["border"],
            **kw,
        )
        self._color = color or COLORS["secondary"]
        # Franja de color superior
        ctk.CTkFrame(self, height=3, fg_color=self._color,
                     corner_radius=0).pack(fill="x")
        ctk.CTkLabel(self, text=title, font=FONT_SMALL,
                     text_color=COLORS["text_muted"]).pack(pady=(14, 2), padx=16, anchor="w")
        self._val_label = ctk.CTkLabel(
            self, text=str(value),
            font=("Segoe UI", 30, "bold"),
            text_color=self._color,
        )
        self._val_label.pack(pady=(0, 16), padx=16, anchor="w")

    def update_value(self, value):
        self._val_label.configure(text=str(value))


class SectionHeader(ctk.CTkFrame):
    def __init__(self, parent, title, **kw):
        super().__init__(parent, fg_color="transparent", **kw)
        ctk.CTkLabel(self, text=title, font=FONT_SUBTITLE,
                     text_color=COLORS["text_main"]).pack(side="left")
        ctk.CTkFrame(self, height=2, fg_color=COLORS["border"]).pack(
            side="left", fill="x", expand=True, padx=(12, 0), pady=8
        )


class BadgeLabel(ctk.CTkLabel):
    """Etiqueta con fondo de color (badge)."""

    def __init__(self, parent, text, bg_color, **kw):
        super().__init__(
            parent, text=f" {text} ",
            fg_color=bg_color, corner_radius=6,
            text_color="white", font=FONT_SMALL, **kw
        )


class ScrollableTable(ctk.CTkScrollableFrame):
    """Marco scrollable para listas."""

    def __init__(self, parent, **kw):
        super().__init__(
            parent,
            fg_color=COLORS["bg_dark"],
            scrollbar_button_color=COLORS["border"],
            **kw,
        )
