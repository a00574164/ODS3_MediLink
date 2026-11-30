import tkinter as tk
from app.win_home import open_win_home
from app.win_form import open_win_form
from app.win_list import open_win_list
from app.win_table import open_win_table
from app.win_canvas import open_win_canvas
from app.ui import (
    COLOR_FONDO, COLOR_PRIMARIO, COLOR_PRIMARIO_HOVER, COLOR_SECUNDARIO,
    COLOR_SECUNDARIO_HOVER, COLOR_ACENTO, FUENTE, rect_redondeado,
)

ANCHO = 440
ALTO = 76


def boton_grande(parent, icono, texto, command):
    """Botón grande, de alto contraste y letra grande, pensado para fácil lectura."""
    cv = tk.Canvas(parent, width=ANCHO, height=ALTO, bg=parent["bg"],
                   highlightthickness=0, cursor="hand2")
    fondo = rect_redondeado(cv, 2, 2, ANCHO - 2, ALTO - 2, 22,
                            fill=COLOR_PRIMARIO, outline="")
    cv.create_oval(18, 14, 18 + 48, 14 + 48, fill=COLOR_ACENTO, outline="")
    cv.create_text(42, ALTO / 2, text=icono, fill="white",
                   font=("Segoe UI Symbol", 20, "bold"))
    cv.create_text(86, ALTO / 2, text=texto, anchor="w", fill="white",
                   font=(FUENTE, 17, "bold"))

    cv.bind("<Enter>", lambda e: cv.itemconfig(fondo, fill=COLOR_PRIMARIO_HOVER))
    cv.bind("<Leave>", lambda e: cv.itemconfig(fondo, fill=COLOR_PRIMARIO))
    cv.bind("<ButtonPress-1>", lambda e: cv.itemconfig(fondo, fill=COLOR_ACENTO))
    cv.bind("<ButtonRelease-1>", lambda e: (cv.itemconfig(fondo, fill=COLOR_PRIMARIO_HOVER), command()))
    return cv


def main():
    root = tk.Tk()
    root.title("MediLink")
    root.geometry("520x720")
    root.resizable(False, False)
    root.configure(bg=COLOR_FONDO)

    tk.Label(root, text="MediLink", font=(FUENTE, 32, "bold"),
             fg=COLOR_PRIMARIO, bg=COLOR_FONDO).pack(pady=(26, 0))
    tk.Label(root, text="¿Qué desea hacer?", font=(FUENTE, 16),
             fg="#3B6EA8", bg=COLOR_FONDO).pack(pady=(2, 16))

    opciones = [
        ("✎", "Registrar medicina", lambda: open_win_form(root)),
        ("☰", "Mis síntomas", lambda: open_win_list(root)),
        ("▤", "Mi historial", lambda: open_win_table(root)),
        ("▥", "Mi progreso", lambda: open_win_canvas(root)),
        ("☺", "Bienvenida", lambda: open_win_home(root)),
    ]
    for icono, texto, cmd in opciones:
        boton_grande(root, icono, texto, cmd).pack(pady=7)

    # Salir: botón más discreto, pero igualmente grande y legible
    salir = tk.Canvas(root, width=ANCHO, height=56, bg=COLOR_FONDO,
                      highlightthickness=0, cursor="hand2")
    fondo = rect_redondeado(salir, 2, 2, ANCHO - 2, 54, 20,
                            fill=COLOR_SECUNDARIO, outline="")
    salir.create_text(ANCHO / 2, 28, text="Salir", fill=COLOR_PRIMARIO,
                      font=(FUENTE, 15, "bold"))
    salir.bind("<Enter>", lambda e: salir.itemconfig(fondo, fill=COLOR_SECUNDARIO_HOVER))
    salir.bind("<Leave>", lambda e: salir.itemconfig(fondo, fill=COLOR_SECUNDARIO))
    salir.bind("<Button-1>", lambda e: root.destroy())
    salir.pack(pady=(14, 0))

    root.mainloop()


if __name__ == "__main__":
    main()
