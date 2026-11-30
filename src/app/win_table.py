import tkinter as tk
from tkinter import ttk
import random
from datetime import date, timedelta

from app.ui import (
    COLOR_FONDO, COLOR_TARJETA, COLOR_PRIMARIO, COLOR_PRIMARIO_HOVER,
    COLOR_ACENTO, COLOR_TEXTO, COLOR_TEXTO_SUAVE, FUENTE,
    boton_redondeado, linea_decorativa,
)

# Colores por estado: (texto, fondo de la fila)
ESTILO_ESTADO = {
    "Tomado": ("#1E7B4A", "#E6F6EC"),
    "Pendiente": ("#A66A00", "#FFF4DC"),
    "No tomado": ("#B3261E", "#FDE8E6"),
}
ICONO_ESTADO = {"Tomado": "●  Tomado", "Pendiente": "●  Pendiente", "No tomado": "●  No tomado"}


def _configurar_estilo(win):
    """Aplica un estilo claro al Treeview. 'clam' permite colorear los encabezados;
    se restaura el tema original al cerrar la ventana."""
    style = ttk.Style(win)
    tema_previo = style.theme_use()
    style.theme_use("clam")

    style.configure(
        "Medi.Treeview",
        background=COLOR_TARJETA, fieldbackground=COLOR_TARJETA,
        foreground=COLOR_TEXTO, rowheight=36, borderwidth=0,
        font=(FUENTE, 10),
    )
    style.map("Medi.Treeview",
              background=[("selected", COLOR_PRIMARIO)],
              foreground=[("selected", "white")])
    style.configure(
        "Medi.Treeview.Heading",
        background=COLOR_PRIMARIO, foreground="white",
        font=(FUENTE, 10, "bold"), relief="flat", padding=(8, 10),
    )
    style.map("Medi.Treeview.Heading",
              background=[("active", COLOR_PRIMARIO_HOVER)])
    style.configure(
        "Medi.Vertical.TScrollbar",
        background="#C0D7F2", troughcolor=COLOR_FONDO,
        bordercolor=COLOR_FONDO, arrowcolor=COLOR_PRIMARIO, relief="flat",
    )

    def restaurar(event):
        if event.widget is win:
            try:
                style.theme_use(tema_previo)
            except tk.TclError:
                pass
    win.bind("<Destroy>", restaurar, add="+")


def _chip(parent, texto, valor, color_texto, color_fondo):
    f = tk.Frame(parent, bg=color_fondo, padx=14, pady=6)
    tk.Label(f, text=str(valor), font=(FUENTE, 14, "bold"),
             fg=color_texto, bg=color_fondo).pack(side="left")
    tk.Label(f, text=f"  {texto}", font=(FUENTE, 10),
             fg=color_texto, bg=color_fondo).pack(side="left")
    return f


def open_win_table(parent: tk.Tk):
    win = tk.Toplevel(parent)
    win.title("MediLink - Historial médico")
    win.geometry("820x600")
    win.minsize(700, 480)
    win.configure(bg=COLOR_FONDO)
    _configurar_estilo(win)

    # ---------- Encabezado ----------
    encabezado = tk.Frame(win, bg=COLOR_FONDO)
    encabezado.pack(fill="x", padx=30, pady=(22, 0))
    tk.Label(encabezado, text="Historial médico", font=(FUENTE, 22, "bold"),
             fg=COLOR_PRIMARIO, bg=COLOR_FONDO).pack(anchor="w")
    tk.Label(encabezado, text="Registro de medicamentos de los últimos 7 días",
             font=(FUENTE, 11), fg=COLOR_ACENTO, bg=COLOR_FONDO).pack(anchor="w")
    linea_decorativa(encabezado, COLOR_FONDO).pack(anchor="w", pady=(8, 0))

    # ---------- Datos de ejemplo ----------
    medicamentos = ["Paracetamol", "Ibuprofeno", "Amoxicilina", "Metformina"]
    dosis_opciones = ["500 mg", "1 g", "250 mg", "2 g", "5 mg"]
    estados = list(ESTILO_ESTADO)
    registros = []
    for _ in range(10):
        dias_atras = random.randint(0, 7)
        fecha = (date.today() - timedelta(days=dias_atras)).strftime("%Y-%m-%d")
        registros.append((fecha, random.choice(medicamentos),
                          random.choice(dosis_opciones), random.choice(estados)))
    registros.sort(reverse=True)

    # ---------- Resumen por estado ----------
    resumen = tk.Frame(win, bg=COLOR_FONDO)
    resumen.pack(fill="x", padx=30, pady=(14, 10))
    for estado in estados:
        cant = sum(1 for r in registros if r[3] == estado)
        txt, fondo = ESTILO_ESTADO[estado]
        _chip(resumen, estado, cant, txt, fondo).pack(side="left", padx=(0, 10))

    # ---------- Botón cerrar (se empaqueta primero para quedar abajo) ----------
    pie = tk.Frame(win, bg=COLOR_FONDO)
    pie.pack(side="bottom", fill="x", pady=(8, 20))
    boton_redondeado(
        pie, 160, 42, 14, COLOR_PRIMARIO, COLOR_PRIMARIO_HOVER,
        "Cerrar", "white", (FUENTE, 11, "bold"), win.destroy,
    ).pack()

    # ---------- Tabla ----------
    contenedor = tk.Frame(win, bg=COLOR_TARJETA, highlightthickness=1,
                          highlightbackground="#D4E4F7")
    contenedor.pack(expand=True, fill="both", padx=30, pady=(0, 4))

    columnas = ("Fecha", "Medicamento", "Dosis", "Estado")
    tv = ttk.Treeview(contenedor, columns=columnas, show="headings",
                      style="Medi.Treeview", selectmode="browse")
    sb = ttk.Scrollbar(contenedor, orient="vertical", command=tv.yview,
                       style="Medi.Vertical.TScrollbar")
    tv.configure(yscrollcommand=sb.set)

    anchos = {"Fecha": 130, "Medicamento": 220, "Dosis": 120, "Estado": 150}
    orden_asc = {c: True for c in columnas}

    def ordenar(col):
        filas = [(tv.set(i, col), i) for i in tv.get_children("")]
        filas.sort(reverse=not orden_asc[col])
        for pos, (_, iid) in enumerate(filas):
            tv.move(iid, "", pos)
        orden_asc[col] = not orden_asc[col]
        recolorear()

    def recolorear():
        # Fondo alternado para facilitar la lectura; el estado se colorea en su texto.
        for pos, iid in enumerate(tv.get_children("")):
            base = "par" if pos % 2 == 0 else "impar"
            estado = tv.set(iid, "Estado").replace("●  ", "")
            tv.item(iid, tags=(base, estado))

    for col in columnas:
        tv.heading(col, text=col + "  ↕", command=lambda c=col: ordenar(c))
        tv.column(col, width=anchos[col], anchor="center")

    tv.tag_configure("par", background=COLOR_TARJETA)
    tv.tag_configure("impar", background="#F5F9FD")
    for estado, (txt, _) in ESTILO_ESTADO.items():
        tv.tag_configure(estado, foreground=txt)

    for fecha, med, dosis, estado in registros:
        tv.insert("", "end", values=(fecha, med, dosis, ICONO_ESTADO[estado]))
    recolorear()

    tv.pack(side="left", expand=True, fill="both")
    sb.pack(side="right", fill="y")

    return win
