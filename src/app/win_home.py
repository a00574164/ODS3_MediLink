import tkinter as tk
from tkinter import messagebox

from app.ui import (
    COLOR_FONDO, COLOR_TARJETA, COLOR_PRIMARIO, COLOR_PRIMARIO_HOVER,
    COLOR_SECUNDARIO, COLOR_SECUNDARIO_HOVER, COLOR_ACENTO, COLOR_TEXTO_SUAVE,
    FUENTE, boton_redondeado, tarjeta_redondeada, linea_decorativa,
)


def open_win_home(parent: tk.Tk):
    win = tk.Toplevel(parent)
    win.title("MediLink - Bienvenida")
    win.geometry("460x440")
    win.resizable(False, False)
    win.configure(bg=COLOR_FONDO)

    # Banda superior con el nombre de la app
    banda = tk.Frame(win, bg=COLOR_PRIMARIO, height=110)
    banda.pack(fill="x")
    banda.pack_propagate(False)
    tk.Label(banda, text="✚", font=(FUENTE, 26, "bold"),
             fg=COLOR_ACENTO, bg=COLOR_PRIMARIO).pack(pady=(14, 0))
    tk.Label(banda, text="MediLink", font=(FUENTE, 20, "bold"),
             fg="white", bg=COLOR_PRIMARIO).pack()

    # Tarjeta de bienvenida
    cuerpo = tk.Frame(win, bg=COLOR_FONDO)
    cuerpo.pack(expand=True, fill="both", padx=30, pady=(22, 22))

    tarjeta, interior = tarjeta_redondeada(cuerpo, 400, 190, radius=20,
                                           color=COLOR_TARJETA)
    tarjeta.pack()

    tk.Label(interior, text="¡Bienvenid@!", font=(FUENTE, 20, "bold"),
             fg=COLOR_PRIMARIO, bg=COLOR_TARJETA).pack(pady=(10, 2))
    linea_decorativa(interior, COLOR_TARJETA).pack(pady=(0, 10))
    tk.Label(interior,
             text="Explora las ventanas desde la\npantalla principal para gestionar\ntu salud en un solo lugar.",
             font=(FUENTE, 11), fg=COLOR_TEXTO_SUAVE, bg=COLOR_TARJETA,
             justify="center").pack()

    # Botones
    botones = tk.Frame(cuerpo, bg=COLOR_FONDO)
    botones.pack(pady=(18, 0))
    boton_redondeado(
        botones, 180, 46, 16, COLOR_PRIMARIO, COLOR_PRIMARIO_HOVER,
        "Mostrar mensaje", "white", (FUENTE, 11, "bold"),
        lambda: messagebox.showinfo("Info", "¡Equipo listo!", parent=win),
    ).grid(row=0, column=0, padx=8)
    boton_redondeado(
        botones, 180, 46, 16, COLOR_SECUNDARIO, COLOR_SECUNDARIO_HOVER,
        "Cerrar", COLOR_PRIMARIO, (FUENTE, 11, "bold"), win.destroy,
    ).grid(row=0, column=1, padx=8)

    return win
