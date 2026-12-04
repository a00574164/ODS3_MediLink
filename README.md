# MediLink — Seguimiento médico conectado

> Cada consulta, con la información completa.

Prototipo de aplicación de escritorio, desarrollado en Python con Tkinter, para el seguimiento de tratamientos médicos entre consultas. Proyecto de emprendimiento de base tecnológica alineado con los Objetivos de Desarrollo Sostenible (ODS).

**Estado del proyecto:** prototipo académico.

> **Aviso:** MediLink no sustituye la valoración, el diagnóstico ni las decisiones de los profesionales de la salud.

## Tabla de contenido

- [Problema](#problema)
- [Solución propuesta](#solución-propuesta)
- [Objetivos de Desarrollo Sostenible](#objetivos-de-desarrollo-sostenible)
- [Población objetivo](#población-objetivo)
- [Funcionalidades del prototipo](#funcionalidades-del-prototipo)
- [Tecnologías](#tecnologías)
- [Instalación y ejecución](#instalación-y-ejecución)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Capturas y demostración](#capturas-y-demostración)
- [Modelo de negocio](#modelo-de-negocio)
- [Hoja de ruta](#hoja-de-ruta)
- [Evidencias](#evidencias)
- [Equipo](#equipo)
- [Uso de inteligencia artificial](#uso-de-inteligencia-artificial)
- [Contribución](#contribución)
- [Licencia](#licencia)
- [Contacto](#contacto)
- [Agradecimientos](#agradecimientos)

## Problema

La evolución del paciente se pierde entre consultas. El médico depende principalmente de lo que el paciente recuerda sobre su tratamiento, los medicamentos consumidos, los síntomas y los cambios ocurridos en varias semanas. A los pacientes, además, les resulta difícil organizar su tratamiento y llevar la cuenta de horarios y síntomas.

## Solución propuesta

MediLink busca reunir en un solo lugar la información del tratamiento para facilitar su seguimiento y la comunicación entre paciente y médico. La visión completa contempla:

- **Paciente:** registra medicamentos, dosis, horarios, adherencia, síntomas y cambios de salud; recibe recordatorios y consulta su progreso.
- **Médico:** accede en modo de solo lectura a un historial estructurado y a resúmenes mensuales de sus pacientes.
- **Cuidadores autorizados:** apoyan el seguimiento del paciente.

El prototipo actual está diseñado **únicamente para el paciente**. El acceso para médicos y cuidadores no está implementado.

## Objetivos de Desarrollo Sostenible

| ODS | Relación con MediLink |
|---|---|
| **3. Salud y bienestar** (principal) | Contribuye a la meta 3.4, sobre la reducción de muertes prematuras por enfermedades no transmisibles. |
| **9. Industria, innovación e infraestructura** | Desarrolla una solución tecnológica aplicada al sector salud. |
| **10. Reducción de las desigualdades** | Promueve herramientas digitales accesibles, con una interfaz sencilla pensada también para adultos mayores y personas sin experiencia digital. |

## Población objetivo

- **Pacientes** con tratamientos prolongados, enfermedades crónicas (como diabetes o hipertensión) o varios medicamentos.
- **Profesionales de la salud:** médicos generales y especialistas.
- **Personas de apoyo:** cuidadores, en especial de personas de la tercera edad.

## Funcionalidades del prototipo

| Opción del menú | Archivo | Qué hace | Datos |
|---|---|---|---|
| Menú principal | `main.py` | Da acceso a los módulos y permite salir. | — |
| Registrar medicina | `win_form.py` | Captura nombre, edad, fecha, medicamento, dosis, horario y preferencia de recordatorio; valida nombre y edad. | Se guardan en `registros.txt`. |
| Mis síntomas | `win_list.py` | Agrega, elimina y limpia síntomas con su fecha. | Inicia con ejemplos; no se guardan al cerrar la ventana. |
| Mi historial | `win_table.py` | Muestra una tabla ordenable con el estado de cada toma. | Datos de demostración generados al azar. |
| Mi progreso | `win_canvas.py` | Gráficas semanales de cumplimiento, bienestar, dosis y síntomas. | Datos de demostración. |
| Bienvenida | `win_home.py` | Muestra la pantalla de bienvenida. | — |

El archivo `ui.py` contiene los colores, la tipografía y los componentes visuales compartidos.

### Limitaciones actuales

- No hay inicio de sesión ni cuentas de usuario.
- El historial y las gráficas todavía no usan los datos que captura el paciente.
- La casilla de recordatorio guarda la preferencia, pero no envía avisos.
- Los datos se guardan en texto plano, sin cifrado. **No capture información médica real.**

## Tecnologías

- Python 3 (versión recomendada: ______)
- Tkinter / ttk (interfaz gráfica)
- Visual Studio Code
- Git y GitHub

No requiere instalar paquetes externos con `pip`.

## Instalación y ejecución

### Requisitos

- Python 3 con Tkinter. En algunas distribuciones de Linux se instala por separado (por ejemplo, `sudo apt install python3-tk`).
- Git.

### Pasos

```bash
git clone https://github.com/a00574164/ODS3_MediLink.git
cd ODS3_MediLink
```

Windows (PowerShell):

```powershell
$env:PYTHONPATH="src"
python src/app/main.py
```

macOS / Linux:

```bash
PYTHONPATH=src python3 src/app/main.py
```

En Visual Studio Code también puede usarse la configuración **"Programa con PYTHONPATH=src"** incluida en `.vscode/launch.json` (presione `F5`).

Ejecute el programa desde la carpeta raíz del proyecto para que `registros.txt` se guarde ahí.

## Estructura del repositorio

```text
ODS3_MediLink/
├── .vscode/          # Configuración de ejecución
├── data/             # Datos de ejemplo (sample.csv)
├── docs/             # Documentación y entregas del equipo
├── FinalVersion/     # Presentación y versión comprimida del proyecto
├── src/
│   └── app/          # Código fuente
│       ├── main.py
│       ├── ui.py
│       ├── win_canvas.py
│       ├── win_form.py
│       ├── win_home.py
│       ├── win_list.py
│       └── win_table.py
├── registros.txt     # Registros capturados en el formulario
└── README.md
```

## Capturas y demostración

- Capturas de pantalla: ______
- Video de demostración: ______
- Presentación: [`FinalVersion/MediLink_-_version_4.pptx`](FinalVersion/MediLink_-_version_4.pptx)

## Modelo de negocio

Propuesta B2B2C presentada en el pitch del proyecto:

| Cliente | Precio propuesto |
|---|---|
| Paciente | Gratuito |
| Médico | $399 MXN al mes (suscripción SaaS: analítica, alertas y expedientes conectados) |

**Inversión buscada:** $125,000 MXN por el 15 % de participación, para el despliegue en la nube y un piloto comercial.

## Hoja de ruta

- [x] Prototipo de escritorio
- [ ] Conectar historial y gráficas con los datos capturados
- [ ] Ampliar el registro de padecimientos
- [ ] Notificaciones, recordatorios y alertas ante síntomas graves
- [ ] Carga de fotografías como evidencia
- [ ] Validación de medicamentos mediante una API externa
- [ ] Aplicación móvil en la nube
- [ ] Piloto comercial en 10 consultorios médicos

## Evidencias

- **OMS (2003), _Adherence to Long-Term Therapies: Evidence for Action_:** la adherencia a tratamientos prolongados en enfermedades crónicas promedia cerca del 50 % en países desarrollados.
- **Instituto Nacional de Salud Pública, ENSANUT 2022** (publicado en _Salud Pública de México_): entre adultos con diagnóstico previo, reportaron tratamiento farmacológico el 89.5 % con diabetes, el 81.7 % con hipertensión y el 60.4 % con hipercolesterolemia.
- **OMS, _Recommendations on Digital Interventions for Health System Strengthening_:** el seguimiento digital y los registros electrónicos pueden contribuir a la continuidad de la atención.
- **Secretaría de Salud, Protocolos Nacionales de Atención Médica (PRONAM):** buscan estandarizar la prevención, diagnóstico, tratamiento y seguimiento de enfermedades prioritarias.

## Equipo

**Equipo 3**

| Integrante | Rol | Módulo |
|---|---|---|
| María Fernanda Pérez Pérez | Product Owner | `win_list.py` |
| Natalia Arceo Muñoz | Desarrolladora de Datos/API | `win_form.py` |
| Christelle Darice Rocha Quiroz | Líder Técnica (Tech Lead) | `win_canvas.py` |
| Ángel Jael Morales Mancera | Desarrollador de Interfaz de Usuario | `main.py` / `win_home.py` |
| Raymundo Orozco Baez | QA / Analista de Pruebas | `win_table.py` |

**Institución:** Tecnológico de Monterrey, Campus León  
**Materia:** Pensamiento Algorítmico (TC1037), grupo 601  
**Profesor:** Camilo Rene Duque

## Uso de inteligencia artificial

El equipo documentó el uso de herramientas de IA (entre ellas Claude y ChatGPT) como apoyo en la programación y el diseño de las ventanas. El detalle está en los archivos `adaptación_ventanas_*.pdf` de la carpeta [`docs/`](docs/).

## Contribución

______

## Licencia

______

## Contacto

- Correo: ______
- Otro medio: ______

## Agradecimientos

______
