"""
MediLink — Gráficas y reportes (vista semanal).

Versión simplificada: tres indicadores (cumplimiento, bienestar y síntomas)
y dos gráficas (dosis por día y síntomas de la semana). Se navega de
semana en semana con las flechas. Solo usa tkinter; los datos son ficticios.

Se conserva la función de entrada `open_win_canvas(parent)`.
"""
import random
import tkinter as tk
from datetime import date, timedelta

from app.ui import (
    COLOR_FONDO, COLOR_TARJETA, COLOR_PRIMARIO, COLOR_PRIMARIO_HOVER,
    COLOR_SECUNDARIO, COLOR_SECUNDARIO_HOVER, COLOR_ACENTO, COLOR_TEXTO,
    COLOR_TEXTO_SUAVE, FUENTE, boton_redondeado,
)

VERDE = "#27AE60"
AMBAR = "#F39C12"
ROJO = "#E74C3C"
REJILLA = "#E6EEF6"
BORDE = "#D4E4F7"

DIAS = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
MESES = ["ene", "feb", "mar", "abr", "may", "jun",
         "jul", "ago", "sep", "oct", "nov", "dic"]
SINTOMAS = ["Fatiga", "Dolor de cabeza", "Mareo", "Insomnio", "Náuseas"]
DOSIS_POR_DIA = 4          # Metformina x2, Losartán x1, Atorvastatina x1
NUM_SEMANAS = 6


# ----------------------------------------------------------------- datos ----

def generar_semanas():
    """Últimas NUM_SEMANAS semanas completas (lunes a domingo) con datos de
    demostración deterministas que muestran una mejoría gradual."""
    hoy = date.today()
    lunes_actual = hoy - timedelta(days=hoy.weekday())
    semanas = []
    for k in range(NUM_SEMANAS, 0, -1):
        inicio = lunes_actual - timedelta(weeks=k)
        i = NUM_SEMANAS - k                      # 0 = más antigua
        rng = random.Random(inicio.toordinal())
        p = min(0.62 + 0.06 * i, 0.97)
        dosis = [sum(rng.random() < p for _ in range(DOSIS_POR_DIA)) for _ in DIAS]
        bienestar = min(100, round(56 + 5.5 * i + rng.uniform(-3, 3)))
        sintomas = [(n, max(0, round(8 - 1.2 * i - j * 1.1 + rng.uniform(-1, 1.5))))
                    for j, n in enumerate(SINTOMAS)]
        semanas.append({"inicio": inicio, "dosis": dosis,
                        "bienestar": bienestar, "sintomas": sintomas})
    return semanas


def etiqueta_semana(inicio):
    fin = inicio + timedelta(days=6)
    if inicio.month == fin.month:
        return f"{inicio.day} – {fin.day} {MESES[fin.month - 1]} {fin.year}"
    return (f"{inicio.day} {MESES[inicio.month - 1]} – "
            f"{fin.day} {MESES[fin.month - 1]} {fin.year}")


def color_cumplimiento(pct):
    if pct >= 90:
        return VERDE
    if pct >= 75:
        return AMBAR
    return ROJO


# ---------------------------------------------------------------- dibujo ----

def _tam(cv):
    w, h = cv.winfo_width(), cv.winfo_height()
    if w <= 1 or h <= 1:
        w, h = int(cv["width"]), int(cv["height"])
    return w, h


def _delta(valor, anterior, mejor_si_sube=True, unidad=""):
    """Texto y color de la variación contra la semana anterior."""
    if anterior is None:
        return "Primera semana registrada", COLOR_TEXTO_SUAVE
    d = valor - anterior
    if d == 0:
        return "Sin cambios vs. semana anterior", COLOR_TEXTO_SUAVE
    mejora = (d > 0) == mejor_si_sube
    flecha = "▲" if d > 0 else "▼"
    return (f"{flecha} {abs(d)}{unidad} vs. semana anterior",
            VERDE if mejora else ROJO)


def dibujar_cumplimiento(cv, semana, previa):
    cv.delete("all")
    w, h = _tam(cv)
    tomadas = sum(semana["dosis"])
    pct = round(100 * tomadas / (DOSIS_POR_DIA * 7))
    color = color_cumplimiento(pct)

    r = max(min(h / 2 - 14, 46), 24)
    cx, cy = r + 18, h / 2
    cv.create_oval(cx - r, cy - r, cx + r, cy + r, outline=REJILLA, width=10)
    cv.create_arc(cx - r, cy - r, cx + r, cy + r, start=90,
                  extent=-359.9 * pct / 100, style="arc", outline=color, width=10)
    cv.create_text(cx, cy, text=f"{pct}%", fill=color, font=(FUENTE, 14, "bold"))

    x = cx + r + 18
    cv.create_text(x, cy - 16, text="Cumplimiento", anchor="w",
                   fill=COLOR_PRIMARIO, font=(FUENTE, 12, "bold"))
    cv.create_text(x, cy + 4, text=f"{tomadas} de {DOSIS_POR_DIA * 7} dosis",
                   anchor="w", fill=COLOR_TEXTO_SUAVE, font=(FUENTE, 9))
    if previa:
        prev = round(100 * sum(previa["dosis"]) / (DOSIS_POR_DIA * 7))
        txt, col = _delta(pct, prev, True, " pts")
    else:
        txt, col = _delta(pct, None)
    cv.create_text(x, cy + 24, text=txt, anchor="w", fill=col, font=(FUENTE, 8, "bold"))


def dibujar_indicador(cv, titulo, valor, sufijo, texto_delta, color_delta, color_valor):
    cv.delete("all")
    w, h = _tam(cv)
    cv.create_text(18, h * 0.24, text=titulo, anchor="w",
                   fill=COLOR_PRIMARIO, font=(FUENTE, 12, "bold"))
    cv.create_text(18, h * 0.55, text=str(valor), anchor="w",
                   fill=color_valor, font=(FUENTE, 28, "bold"))
    ancho_valor = 18 + 22 * len(str(valor)) + 6
    cv.create_text(ancho_valor, h * 0.60, text=sufijo, anchor="w",
                   fill=COLOR_TEXTO_SUAVE, font=(FUENTE, 10))
    cv.create_text(18, h * 0.85, text=texto_delta, anchor="w",
                   fill=color_delta, font=(FUENTE, 8, "bold"))


def dibujar_dosis(cv, semana):
    """Barras verticales: dosis tomadas cada día frente a la meta."""
    cv.delete("all")
    w, h = _tam(cv)
    izq, der, arr, aba = 30, 12, 22, 30
    ancho, alto = w - izq - der, h - arr - aba
    if ancho < 80 or alto < 60:
        return
    base = arr + alto

    for v in range(0, DOSIS_POR_DIA + 1):
        y = base - alto * v / DOSIS_POR_DIA
        cv.create_line(izq, y, w - der, y, fill=REJILLA)
        cv.create_text(izq - 8, y, text=str(v), anchor="e",
                       fill=COLOR_TEXTO_SUAVE, font=(FUENTE, 8))

    ranura = ancho / 7
    ancho_barra = min(34, ranura * 0.55)
    for i, (dia, v) in enumerate(zip(DIAS, semana["dosis"])):
        cx = izq + ranura * (i + 0.5)
        y = base - alto * v / DOSIS_POR_DIA
        color = color_cumplimiento(100 * v / DOSIS_POR_DIA)
        # Barra de fondo (meta) y barra real, ambas redondeadas arriba
        cv.create_rectangle(cx - ancho_barra / 2, arr, cx + ancho_barra / 2, base,
                            fill="#F1F6FB", outline="")
        if v:
            cv.create_rectangle(cx - ancho_barra / 2, y, cx + ancho_barra / 2, base,
                                fill=color, outline="")
        cv.create_text(cx, max(y - 9, 10), text=str(v), fill=COLOR_PRIMARIO,
                       font=(FUENTE, 9, "bold"))
        cv.create_text(cx, base + 14, text=dia, fill=COLOR_TEXTO_SUAVE,
                       font=(FUENTE, 9))


def dibujar_sintomas(cv, semana):
    """Barras horizontales ordenadas de mayor a menor frecuencia."""
    cv.delete("all")
    w, h = _tam(cv)
    datos = sorted(semana["sintomas"], key=lambda s: s[1], reverse=True)
    maximo = max(max(v for _, v in datos), 1)
    fila = h / len(datos)
    x_barra, x_fin = 112, w - 44
    if x_fin - x_barra < 40:
        return
    for i, (nombre, v) in enumerate(datos):
        yc = fila * (i + 0.5)
        cv.create_text(10, yc, text=nombre, anchor="w",
                       fill=COLOR_TEXTO, font=(FUENTE, 9))
        cv.create_line(x_barra, yc, x_fin, yc, width=12, capstyle="round", fill=REJILLA)
        fin = x_barra + (x_fin - x_barra) * v / maximo
        if v:
            cv.create_line(x_barra, yc, max(fin, x_barra + 0.1), yc, width=12,
                           capstyle="round",
                           fill=COLOR_PRIMARIO if i == 0 else COLOR_ACENTO)
        cv.create_text(w - 10, yc, text=str(v), anchor="e",
                       fill=COLOR_PRIMARIO, font=(FUENTE, 10, "bold"))


# ------------------------------------------------------------- ventana ----

def _tarjeta(padre, fila, columna, columnspan=1, titulo=None, subtitulo=None,
             alto=120):
    marco = tk.Frame(padre, bg=COLOR_TARJETA, highlightthickness=1,
                     highlightbackground=BORDE)
    marco.grid(row=fila, column=columna, columnspan=columnspan,
               sticky="nsew", padx=7, pady=7)
    if titulo:
        tk.Label(marco, text=titulo, bg=COLOR_TARJETA, fg=COLOR_PRIMARIO,
                 font=(FUENTE, 12, "bold"), anchor="w").pack(fill="x", padx=16, pady=(12, 0))
    if subtitulo:
        tk.Label(marco, text=subtitulo, bg=COLOR_TARJETA, fg=COLOR_TEXTO_SUAVE,
                 font=(FUENTE, 9), anchor="w").pack(fill="x", padx=16)
    cv = tk.Canvas(marco, height=alto, bg=COLOR_TARJETA, highlightthickness=0)
    cv.pack(fill="both", expand=True, padx=8, pady=(4, 8))
    return cv


def open_win_canvas(parent: tk.Tk):
    semanas = generar_semanas()
    estado = {"idx": len(semanas) - 1}

    win = tk.Toplevel(parent)
    win.title("MediLink - Progreso semanal")
    win.geometry("900x640")
    win.minsize(760, 560)
    win.configure(bg=COLOR_FONDO)

    # ---------- Encabezado ----------
    banda = tk.Frame(win, bg=COLOR_PRIMARIO)
    banda.pack(fill="x")
    textos = tk.Frame(banda, bg=COLOR_PRIMARIO)
    textos.pack(side="left", padx=24, pady=14)
    tk.Label(textos, text="Progreso semanal", bg=COLOR_PRIMARIO, fg="white",
             font=(FUENTE, 18, "bold")).pack(anchor="w")
    tk.Label(textos, text="Resumen de tu tratamiento · datos de demostración",
             bg=COLOR_PRIMARIO, fg="#A9C7EA", font=(FUENTE, 9)).pack(anchor="w")
    boton_redondeado(banda, 120, 38, 14, COLOR_SECUNDARIO, COLOR_SECUNDARIO_HOVER,
                     "← Regresar", COLOR_PRIMARIO, (FUENTE, 10, "bold"),
                     win.destroy).pack(side="right", padx=24)

    # ---------- Selector de semana ----------
    nav = tk.Frame(win, bg=COLOR_FONDO)
    nav.pack(pady=(16, 4))

    def cambiar(delta):
        nuevo = estado["idx"] + delta
        if 0 <= nuevo < len(semanas):
            estado["idx"] = nuevo
            redibujar()

    btn_prev = tk.Button(nav, text="‹", command=lambda: cambiar(-1),
                         font=(FUENTE, 16, "bold"), bg=COLOR_SECUNDARIO,
                         fg=COLOR_PRIMARIO, activebackground=COLOR_SECUNDARIO_HOVER,
                         relief="flat", bd=0, width=3, cursor="hand2")
    btn_prev.pack(side="left")
    lbl_semana = tk.Label(nav, text="", width=24, bg=COLOR_FONDO, fg=COLOR_PRIMARIO,
                          font=(FUENTE, 14, "bold"))
    lbl_semana.pack(side="left", padx=10)
    btn_next = tk.Button(nav, text="›", command=lambda: cambiar(1),
                         font=(FUENTE, 16, "bold"), bg=COLOR_SECUNDARIO,
                         fg=COLOR_PRIMARIO, activebackground=COLOR_SECUNDARIO_HOVER,
                         relief="flat", bd=0, width=3, cursor="hand2")
    btn_next.pack(side="left")
    lbl_pos = tk.Label(win, text="", bg=COLOR_FONDO, fg=COLOR_TEXTO_SUAVE,
                       font=(FUENTE, 9))
    lbl_pos.pack()

    # ---------- Tarjetas ----------
    cuerpo = tk.Frame(win, bg=COLOR_FONDO)
    cuerpo.pack(fill="both", expand=True, padx=17, pady=(6, 14))
    for c in range(3):
        cuerpo.columnconfigure(c, weight=1, uniform="col")
    cuerpo.rowconfigure(0, weight=2, uniform="fila")
    cuerpo.rowconfigure(1, weight=5, uniform="fila")

    cv_cumpl = _tarjeta(cuerpo, 0, 0, alto=100)
    cv_bien = _tarjeta(cuerpo, 0, 1, alto=100)
    cv_sint_total = _tarjeta(cuerpo, 0, 2, alto=100)

    # Las dos gráficas se reparten el ancho: 3 columnas -> 2 + 1 no es simétrico,
    # así que usan un contenedor propio de dos columnas.
    graficas = tk.Frame(cuerpo, bg=COLOR_FONDO)
    graficas.grid(row=1, column=0, columnspan=3, sticky="nsew")
    graficas.columnconfigure(0, weight=1, uniform="g")
    graficas.columnconfigure(1, weight=1, uniform="g")
    graficas.rowconfigure(0, weight=1)
    cv_dosis = _tarjeta(graficas, 0, 0, titulo="Dosis por día",
                        subtitulo="Dosis tomadas de las 4 programadas", alto=200)
    cv_sint = _tarjeta(graficas, 0, 1, titulo="Síntomas de la semana",
                       subtitulo="Veces que se reportó cada síntoma", alto=200)

    def redibujar(*_):
        if not win.winfo_exists():
            return
        i = estado["idx"]
        sem = semanas[i]
        previa = semanas[i - 1] if i > 0 else None

        lbl_semana.config(text=etiqueta_semana(sem["inicio"]))
        lbl_pos.config(text=f"Semana {i + 1} de {len(semanas)}")
        btn_prev.config(state="normal" if i > 0 else "disabled")
        btn_next.config(state="normal" if i < len(semanas) - 1 else "disabled")

        dibujar_cumplimiento(cv_cumpl, sem, previa)

        txt, col = _delta(sem["bienestar"], previa["bienestar"] if previa else None,
                          True, " pts")
        dibujar_indicador(cv_bien, "Bienestar", sem["bienestar"], "/ 100",
                          txt, col, COLOR_PRIMARIO)

        total = sum(v for _, v in sem["sintomas"])
        txt, col = _delta(total, sum(v for _, v in previa["sintomas"]) if previa else None,
                          False)
        dibujar_indicador(cv_sint_total, "Síntomas", total, "reportados",
                          txt, col, COLOR_ACENTO)

        dibujar_dosis(cv_dosis, sem)
        dibujar_sintomas(cv_sint, sem)

    for cv in (cv_cumpl, cv_bien, cv_sint_total, cv_dosis, cv_sint):
        cv.bind("<Configure>", redibujar)

    redibujar()
    return win


if __name__ == "__main__":
    raiz = tk.Tk()
    raiz.title("Prueba win_canvas")
    tk.Button(raiz, text="Abrir gráficas",
              command=lambda: open_win_canvas(raiz)).pack(padx=40, pady=40)
    raiz.mainloop()
