import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

from app.ui import (
    COLOR_FONDO, COLOR_TARJETA, COLOR_PRIMARIO, COLOR_PRIMARIO_HOVER,
    COLOR_SECUNDARIO, COLOR_SECUNDARIO_HOVER, COLOR_ACENTO, COLOR_TEXTO,
    COLOR_TEXTO_SUAVE, FUENTE, rect_redondeado,
)

BORDE = "#9DB9D9"
CAMPO = "#FFFFFF"
MEDICAMENTOS = ["Metformina", "Losartán", "Aspirina", "Omeprazol"]
HORARIOS = ["08:00", "12:00", "16:00", "20:00"]


def _boton(parent, ancho, alto, texto, primario, comando):
    """Botón grande y redondeado (primario = relleno azul oscuro)."""
    base = COLOR_PRIMARIO if primario else COLOR_SECUNDARIO
    hover = COLOR_PRIMARIO_HOVER if primario else COLOR_SECUNDARIO_HOVER
    cv = tk.Canvas(parent, width=ancho, height=alto, bg=parent["bg"],
                   highlightthickness=0, cursor="hand2")
    fondo = rect_redondeado(cv, 2, 2, ancho - 2, alto - 2, 18, fill=base, outline="")
    cv.create_text(ancho / 2, alto / 2, text=texto,
                   fill="white" if primario else COLOR_PRIMARIO,
                   font=(FUENTE, 14, "bold"))
    cv.bind("<Enter>", lambda e: cv.itemconfig(fondo, fill=hover))
    cv.bind("<Leave>", lambda e: cv.itemconfig(fondo, fill=base))
    cv.bind("<Button-1>", lambda e: comando())
    return cv


class _Selector:
    """Fila de botones grandes: se toca uno para elegir el horario."""

    def __init__(self, parent, opciones):
        self.valor = ""
        self.cvs = {}
        fila = tk.Frame(parent, bg=COLOR_TARJETA)
        fila.pack(fill="x")
        for op in opciones:
            cv = tk.Canvas(fila, width=104, height=48, bg=COLOR_TARJETA,
                           highlightthickness=0, cursor="hand2")
            fondo = rect_redondeado(cv, 2, 2, 102, 46, 14,
                                    fill=COLOR_SECUNDARIO, outline="")
            txt = cv.create_text(52, 24, text=op, fill=COLOR_PRIMARIO,
                                 font=(FUENTE, 14, "bold"))
            cv.bind("<Button-1>", lambda e, o=op: self.elegir(o))
            cv.pack(side="left", padx=(0, 10))
            self.cvs[op] = (cv, fondo, txt)
        self.frame = fila

    def elegir(self, op):
        self.valor = "" if self.valor == op else op      # tocar de nuevo = quitar
        for o, (cv, fondo, txt) in self.cvs.items():
            sel = (o == self.valor)
            cv.itemconfig(fondo, fill=COLOR_PRIMARIO if sel else COLOR_SECUNDARIO)
            cv.itemconfig(txt, fill="white" if sel else COLOR_PRIMARIO)

    def get(self):
        return self.valor


def open_win_form(parent: tk.Tk):
    win = tk.Toplevel(parent)
    win.title("MediLink - Registrar medicina")
    win.geometry("720x760")
    win.minsize(680, 700)
    win.configure(bg=COLOR_FONDO)

    # Letra grande también en la lista desplegable del combo
    win.option_add("*TCombobox*Listbox.font", (FUENTE, 14))
    estilo = ttk.Style(win)
    estilo.configure("Grande.TCombobox", padding=8)

    # ---------- Encabezado ----------
    banda = tk.Frame(win, bg=COLOR_PRIMARIO)
    banda.pack(fill="x")
    tk.Label(banda, text="Registrar medicina", bg=COLOR_PRIMARIO, fg="white",
             font=(FUENTE, 22, "bold")).pack(pady=(14, 0))
    tk.Label(banda, text="Llene los datos y presione Guardar", bg=COLOR_PRIMARIO,
             fg="#A9C7EA", font=(FUENTE, 12)).pack(pady=(0, 14))

    # El pie se empaqueta antes que el contenido para que los botones siempre se vean
    pie = tk.Frame(win, bg=COLOR_FONDO)
    pie.pack(side="bottom", fill="x", padx=26, pady=(0, 20))

    contenido = tk.Frame(win, bg=COLOR_FONDO)
    contenido.pack(fill="both", expand=True, padx=26, pady=(14, 0))

    def tarjeta(titulo):
        marco = tk.Frame(contenido, bg=COLOR_TARJETA, highlightthickness=1,
                         highlightbackground="#D4E4F7")
        marco.pack(fill="x", pady=(0, 12))
        tk.Label(marco, text=titulo, bg=COLOR_TARJETA, fg=COLOR_PRIMARIO,
                 font=(FUENTE, 15, "bold")).pack(anchor="w", padx=18, pady=(12, 4))
        cuerpo = tk.Frame(marco, bg=COLOR_TARJETA)
        cuerpo.pack(fill="x", padx=18, pady=(0, 14))
        return cuerpo

    def etiqueta(parent, texto):
        return tk.Label(parent, text=texto, bg=COLOR_TARJETA, fg=COLOR_TEXTO,
                        font=(FUENTE, 12, "bold"), anchor="w")

    def campo(parent):
        return tk.Entry(parent, font=(FUENTE, 15), bg=CAMPO, fg=COLOR_TEXTO,
                        relief="flat", highlightthickness=2,
                        highlightbackground=BORDE, highlightcolor=COLOR_ACENTO,
                        insertbackground=COLOR_TEXTO)

    # ---------- Datos del paciente ----------
    t1 = tarjeta("1. Sus datos")
    t1.columnconfigure(0, weight=1)
    t1.columnconfigure(1, weight=1)
    etiqueta(t1, "Nombre").grid(row=0, column=0, columnspan=2, sticky="w")
    entNombre = campo(t1)
    entNombre.grid(row=1, column=0, columnspan=2, sticky="ew", ipady=7, pady=(2, 10))

    etiqueta(t1, "Edad").grid(row=2, column=0, sticky="w")
    etiqueta(t1, "Fecha de hoy").grid(row=2, column=1, sticky="w", padx=(14, 0))
    entEdad = campo(t1)
    entEdad.grid(row=3, column=0, sticky="ew", ipady=7, pady=(2, 0))
    entFecha = campo(t1)
    entFecha.grid(row=3, column=1, sticky="ew", ipady=7, pady=(2, 0), padx=(14, 0))

    # ---------- Medicamento ----------
    t2 = tarjeta("2. Su medicina")
    t2.columnconfigure(0, weight=3)
    t2.columnconfigure(1, weight=2)
    etiqueta(t2, "Medicamento").grid(row=0, column=0, sticky="w")
    etiqueta(t2, "Dosis (ej. 500 mg)").grid(row=0, column=1, sticky="w", padx=(14, 0))
    cmbMedicamento = ttk.Combobox(t2, values=MEDICAMENTOS, font=(FUENTE, 15),
                                  style="Grande.TCombobox")
    cmbMedicamento.grid(row=1, column=0, sticky="ew", pady=(2, 10))
    entDosis = campo(t2)
    entDosis.grid(row=1, column=1, sticky="ew", ipady=7, pady=(2, 10), padx=(14, 0))

    etiqueta(t2, "¿A qué hora la toma? (toque una hora)").grid(
        row=2, column=0, columnspan=2, sticky="w")
    contHora = tk.Frame(t2, bg=COLOR_TARJETA)
    contHora.grid(row=3, column=0, columnspan=2, sticky="w", pady=(4, 8))
    selHora = _Selector(contHora, HORARIOS)

    varRecordatorio = tk.IntVar(value=1)
    tk.Checkbutton(t2, text="  Avisarme con un recordatorio", variable=varRecordatorio,
                   bg=COLOR_TARJETA, fg=COLOR_TEXTO, activebackground=COLOR_TARJETA,
                   selectcolor=COLOR_TARJETA, font=(FUENTE, 13), cursor="hand2"
                   ).grid(row=4, column=0, columnspan=2, sticky="w")

    # ---------- Acciones ----------
    def poner_fecha_hoy():
        entFecha.delete(0, "end")
        entFecha.insert(0, date.today().strftime("%d/%m/%Y"))

    def regresar():
        win.destroy()
        parent.deiconify()

    def limpiar():
        for e in (entNombre, entEdad, entDosis):
            e.delete(0, "end")
        cmbMedicamento.set("")
        if selHora.get():
            selHora.elegir(selHora.get())
        varRecordatorio.set(1)
        poner_fecha_hoy()
        entNombre.focus_set()

    def validar_y_guardar():
        nombre = entNombre.get().strip()
        edad_txt = entEdad.get().strip()
        if not nombre:
            messagebox.showerror("Falta un dato", "Por favor escriba su nombre.", parent=win)
            entNombre.focus_set()
            return
        if not edad_txt.isdigit():
            messagebox.showerror("Falta un dato",
                                 "Por favor escriba su edad con números (ejemplo: 72).",
                                 parent=win)
            entEdad.focus_set()
            return
        with open("registros.txt", "a", encoding="utf-8") as f:
            f.write(f"Nombre: {nombre}\n")
            f.write(f"Edad: {edad_txt}\n")
            f.write(f"Fecha: {entFecha.get()}\n")
            f.write(f"Medicamento: {cmbMedicamento.get()}\n")
            f.write(f"Dosis: {entDosis.get()}\n")
            f.write(f"Horario: {selHora.get()}\n")
            f.write(f"Recordatorio: {'Sí' if varRecordatorio.get() else 'No'}\n")
            f.write("-" * 30 + "\n")
        messagebox.showinfo("Listo", "Sus datos se guardaron correctamente.", parent=win)
        limpiar()

    _boton(pie, 150, 56, "← Regresar", False, regresar).pack(side="left")
    _boton(pie, 270, 56, "✔  Guardar", True, validar_y_guardar).pack(side="right")
    _boton(pie, 130, 56, "Borrar", False, limpiar).pack(side="right", padx=12)

    poner_fecha_hoy()
    entNombre.focus_set()
    return win


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    w = open_win_form(root)
    w.protocol("WM_DELETE_WINDOW", root.destroy)
    root.mainloop()
