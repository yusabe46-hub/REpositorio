"""Colores y estilos centralizados — Tema Verde Energía."""

COLORS = {
    # Verde energía como color principal
    "primary": "#1B6B3A",
    "primary_hover": "#145229",
    "secondary": "#4CAF50",
    "bg_dark": "#0D1410",
    "bg_card": "#152018",
    "bg_input": "#1C2B1F",
    "text_main": "#E6F2E8",
    "text_muted": "#7FAF88",
    "success": "#2E7D32",
    "success_light": "#66BB6A",
    "warning": "#E65100",
    "warning_light": "#FFA726",
    "danger": "#B71C1C",
    "danger_light": "#EF5350",
    "info": "#00695C",
    "info_light": "#26A69A",
    "sidebar": "#0B1A0E",
    "sidebar_selected": "#1B6B3A",
    "border": "#263D2B",
    # estados pipeline
    "prospecto": "#1565C0",
    "negociacion": "#F57F17",
    "cerrado": "#2E7D32",
    "perdido": "#B71C1C",
    # tipos suministro
    "luz": "#F9A825",
    "gas": "#1565C0",
    "ambos": "#6A1B9A",
    # prioridades
    "alta": "#EF5350",
    "media": "#FFA726",
    "baja": "#66BB6A",
}

FONT_TITLE    = ("Segoe UI", 24, "bold")
FONT_SUBTITLE = ("Segoe UI", 15, "bold")
FONT_BODY     = ("Segoe UI", 13)
FONT_SMALL    = ("Segoe UI", 11)
FONT_MONO     = ("Consolas", 12)

ESTADOS_COMERCIALES = ["prospecto", "negociacion", "cerrado", "perdido"]
ESTADOS_COMERCIALES_LABEL = {
    "prospecto":  "Prospecto",
    "negociacion": "En negociación",
    "cerrado":    "Cerrado",
    "perdido":    "Perdido",
}
TIPOS_SUMINISTRO = ["luz", "gas", "ambos"]
TIPOS_SUMINISTRO_LABEL = {"luz": "Electricidad", "gas": "Gas", "ambos": "Luz + Gas"}
ESTADOS_CONTRATO = ["activo", "renovado", "cancelado"]
PRIORIDADES = ["alta", "media", "baja"]

COMPANIAS = [
    "Endesa", "Iberdrola", "Naturgy", "Repsol", "EDP", "TotalEnergies",
    "Holaluz", "Plenitude", "Octopus Energy", "Fenosa", "Otra",
]
