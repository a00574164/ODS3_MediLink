"""Paleta y utilidades de interfaz compartidas por las ventanas de MediLink."""
import tkinter as tk

COLOR_FONDO = "#EEF4FA"
COLOR_TARJETA = "#FFFFFF"
COLOR_PRIMARIO = "#0E3156"
COLOR_PRIMARIO_HOVER = "#174678"
COLOR_SECUNDARIO = "#D4E4F7"
COLOR_SECUNDARIO_HOVER = "#C0D7F2"
COLOR_ACENTO = "#4A90D9"
COLOR_LINEA = "#63A4E8"
COLOR_TEXTO = "#1F2D3D"
COLOR_TEXTO_SUAVE = "#5B6B7C"

FUENTE = "Segoe UI"


def boton_redondeado(parent, width, height, radius, bg_color, hover_color,
                     text, text_color, font, command):
    """Botón con esquinas redondeadas dibujado sobre un Canvas."""
    canvas = tk.Canvas(
        parent, width=width, height=height,
        bg=parent["bg"], highlightthickness=0, cursor="hand2",
    )
    puntos = [
        radius, 0, width - radius, 0, width, 0,
        width, radius, width, height - radius, width, height,
        width - radius, height, radius, height, 0, height,
        0, height - radius, 0, radius, 0, 0,
    ]
    fondo = canvas.create_polygon(puntos, smooth=True, fill=bg_color, outline="")
    canvas.create_text(width / 2, height / 2, text=text, fill=text_color, font=font)

    canvas.bind("<Button-1>", lambda e: command())
    canvas.bind("<Enter>", lambda e: canvas.itemconfig(fondo, fill=hover_color))
    canvas.bind("<Leave>", lambda e: canvas.itemconfig(fondo, fill=bg_color))
    return canvas


def tarjeta_redondeada(parent, width, height, radius=18, color=COLOR_TARJETA):
    """Canvas con un rectángulo blanco redondeado; devuelve (canvas, frame_interior)."""
    canvas = tk.Canvas(parent, width=width, height=height,
                       bg=parent["bg"], highlightthickness=0)
    puntos = [
        radius, 0, width - radius, 0, width, 0,
        width, radius, width, height - radius, width, height,
        width - radius, height, radius, height, 0, height,
        0, height - radius, 0, radius, 0, 0,
    ]
    canvas.create_polygon(puntos, smooth=True, fill=color, outline="")
    interior = tk.Frame(canvas, bg=color)
    canvas.create_window(width / 2, height / 2, window=interior,
                         width=width - 2 * radius, height=height - 2 * radius)
    return canvas, interior


def linea_decorativa(parent, bg):
    c = tk.Canvas(parent, width=65, height=4, bg=bg, highlightthickness=0)
    c.create_line(2, 2, 63, 2, fill=COLOR_LINEA, width=3, capstyle=tk.ROUND)
    return c


def rect_redondeado(canvas, x1, y1, x2, y2, r, **kw):
    """Rectángulo redondeado como polígono suavizado; devuelve el id del item."""
    pts = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2,
           x2 - r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
    return canvas.create_polygon(pts, smooth=True, **kw)
