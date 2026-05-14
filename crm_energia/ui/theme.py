"""Colores y estilos centralizados."""

COLORS = {
    "primary": "#1565C0",
    "primary_hover": "#0D47A1",
    "secondary": "#42A5F5",
    "bg_dark": "#0F1923",
    "bg_card": "#1A2535",
    "bg_input": "#1E2D40",
    "text_main": "#E8EFF7",
    "text_muted": "#8BA3BF",
    "success": "#2E7D32",
    "success_light": "#4CAF50",
    "warning": "#E65100",
    "warning_light": "#FF9800",
    "danger": "#B71C1C",
    "danger_light": "#F44336",
    "info": "#0277BD",
    "info_light": "#29B6F6",
    "sidebar": "#111D2C",
    "sidebar_selected": "#1565C0",
    "border": "#2A3F58",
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
    "alta": "#F44336",
    "media": "#FF9800",
    "baja": "#4CAF50",
}

FONT_TITLE = ("Segoe UI", 22, "bold")
FONT_SUBTITLE = ("Segoe UI", 14, "bold")
FONT_BODY = ("Segoe UI", 12)
FONT_SMALL = ("Segoe UI", 10)
FONT_MONO = ("Consolas", 11)

ESTADOS_COMERCIALES = ["prospecto", "negociacion", "cerrado", "perdido"]
ESTADOS_COMERCIALES_LABEL = {
    "prospecto": "Prospecto",
    "negociacion": "En negociación",
    "cerrado": "Cerrado",
    "perdido": "Perdido",
}
TIPOS_SUMINISTRO = ["luz", "gas", "ambos"]
TIPOS_SUMINISTRO_LABEL = {"luz": "Electricidad", "gas": "Gas", "ambos": "Luz + Gas"}
ESTADOS_CONTRATO = ["activo", "renovado", "cancelado"]
PRIORIDADES = ["alta", "media", "baja"]

COMPANIAS = [
    "Endesa", "Iberdrola", "Naturgy", "Repsol", "EDP", "TotalEnergies",
    "Holaluz", "Plenitude", "Octopus Energy", "Fenosa", "Otra",
]
