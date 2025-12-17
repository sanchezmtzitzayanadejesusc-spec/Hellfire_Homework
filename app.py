from flask import Flask, render_template, request, redirect, jsonify
import os
from datetime import datetime
from calendar import monthcalendar
import datetime as dt

app = Flask(__name__)

# -----------------------------
# Carpetas
# -----------------------------
TONE_FOLDER = "static/tones"
if not os.path.exists(TONE_FOLDER):
    os.makedirs(TONE_FOLDER)

# -----------------------------
# Datos en memoria
# -----------------------------
reminders = []
tones = os.listdir(TONE_FOLDER)
current_tone = tones[0] if tones else ""

eventos_data = []       # Calendario
notas_data = []         # Notas
tareas_data = []        # Tareas
organizacion_data = []  # Organización
planes_data = []        # Planificación

# -----------------------------
# Perfil en memoria
# -----------------------------
perfil_data = {
    "nombre": "Usuario",
    "correo": "usuario@correo.com",
    "bio": ""
}

# -----------------------------
# Rutas principales
# -----------------------------
@app.route("/")
def index():
    return render_template("index.html")

# -----------------------------
# Notas
# -----------------------------
@app.route("/notas")
def notas():
    return render_template("notas.html", notas=notas_data)

@app.route("/add_nota", methods=["POST"])
def add_nota():
    titulo = request.form.get("titulo")
    contenido = request.form.get("contenido")
    if titulo and contenido:
        notas_data.append({"titulo": titulo, "contenido": contenido})
    return redirect("/notas")

@app.route("/delete_nota", methods=["POST"])
def delete_nota():
    titulo = request.form.get("titulo")
    for n in notas_data:
        if n["titulo"] == titulo:
            notas_data.remove(n)
            break
    return redirect("/notas")

# -----------------------------
# Tareas
# -----------------------------
@app.route("/tareas", methods=["GET"])
def tareas():
    return render_template("tareas.html", tareas=tareas_data)

@app.route("/add_tarea", methods=["POST"])
def add_tarea():
    titulo = request.form.get("titulo")
    fecha = request.form.get("fecha")
    if titulo and fecha:
        tareas_data.append({"titulo": titulo, "fecha": fecha})
    return redirect("/tareas")

@app.route("/delete_tarea", methods=["POST"])
def delete_tarea():
    titulo = request.form.get("titulo")
    for t in tareas_data:
        if t["titulo"] == titulo:
            tareas_data.remove(t)
            break
    return redirect("/tareas")

# -----------------------------
# Organización
# -----------------------------
@app.route("/organizacion", methods=["GET"])
def organizacion():
    return render_template("organizacion.html", items=organizacion_data)

@app.route("/add_organizacion", methods=["POST"])
def add_organizacion():
    titulo = request.form.get("titulo")
    descripcion = request.form.get("descripcion")
    if titulo:
        organizacion_data.append({"titulo": titulo, "descripcion": descripcion})
    return redirect("/organizacion")

@app.route("/delete_organizacion", methods=["POST"])
def delete_organizacion():
    titulo = request.form.get("titulo")
    for o in organizacion_data:
        if o["titulo"] == titulo:
            organizacion_data.remove(o)
            break
    return redirect("/organizacion")

# -----------------------------
# Planificación
# -----------------------------
@app.route("/planificacion", methods=["GET"])
def planificacion():
    return render_template("planificacion.html", planes=planes_data)

@app.route("/add_plan", methods=["POST"])
def add_plan():
    titulo = request.form.get("titulo")
    fecha = request.form.get("fecha")
    descripcion = request.form.get("descripcion")
    if titulo and fecha:
        planes_data.append({"titulo": titulo, "fecha": fecha, "descripcion": descripcion})
    return redirect("/planificacion")

@app.route("/delete_plan", methods=["POST"])
def delete_plan():
    titulo = request.form.get("titulo")
    for p in planes_data:
        if p["titulo"] == titulo:
            planes_data.remove(p)
            break
    return redirect("/planificacion")

# -----------------------------
# Recordatorios
# -----------------------------
@app.route("/recordatorios")
def recordatorios():
    global tones
    tones = os.listdir(TONE_FOLDER)
    return render_template(
        "reminders.html",
        reminders=reminders,
        tones=tones,
        current_tone=current_tone
    )

@app.route("/add_reminder", methods=["POST"])
def add_reminder():
    time = request.form.get("time")
    if time and time not in reminders:
        reminders.append(time)
    return redirect("/recordatorios")

@app.route("/delete_reminder", methods=["POST"])
def delete_reminder():
    time = request.form.get("time")
    if time in reminders:
        reminders.remove(time)
    return redirect("/recordatorios")

@app.route("/upload_tone", methods=["POST"])
def upload_tone():
    file = request.files.get("tone")
    if file and file.filename:
        save_path = os.path.join(TONE_FOLDER, file.filename)
        file.save(save_path)
    return redirect("/recordatorios")

@app.route("/set_tone", methods=["POST"])
def set_tone():
    global current_tone
    current_tone = request.form.get("tone_select", current_tone)
    return redirect("/recordatorios")

@app.route("/check_reminders")
def check_reminders():
    now = datetime.now().strftime("%H:%M")
    return jsonify({"alert": now in reminders})

# -----------------------------
# Calendario visual
# -----------------------------
@app.route("/calendario_visual")
def calendario_visual():
    hoy = dt.date.today()
    año = int(request.args.get("año", hoy.year))
    mes = int(request.args.get("mes", hoy.month))
    matriz = monthcalendar(año, mes)
    return render_template(
        "calendario_visual.html",
        calendario=matriz,
        año=año,
        mes=mes,
        eventos=eventos_data
    )

@app.route("/add_evento", methods=["POST"])
def add_evento():
    nombre = request.form.get("evento")
    fecha = request.form.get("fecha")
    if nombre and fecha:
        eventos_data.append({"evento": nombre, "fecha": fecha})
    return redirect("/calendario_visual")

@app.route("/delete_evento", methods=["POST"])
def delete_evento():
    nombre = request.form.get("evento")
    fecha = request.form.get("fecha")
    global eventos_data
    eventos_data = [
        e for e in eventos_data
        if not (e["evento"] == nombre and e["fecha"] == fecha)
    ]
    return redirect("/calendario_visual")

# -----------------------------
# Perfil
# -----------------------------
@app.route("/perfil", methods=["GET"])
def perfil():
    return render_template("perfil.html", perfil=perfil_data)

@app.route("/update_perfil", methods=["POST"])
def update_perfil():
    nombre = request.form.get("nombre")
    correo = request.form.get("correo")
    bio = request.form.get("bio")

    if nombre:
        perfil_data["nombre"] = nombre
    if correo:
        perfil_data["correo"] = correo
    if bio is not None:
        perfil_data["bio"] = bio

    return redirect("/perfil")

@app.route("/delete_perfil", methods=["POST"])
def delete_perfil():
    perfil_data["nombre"] = ""
    perfil_data["correo"] = ""
    perfil_data["bio"] = ""
    return redirect("/perfil")

# -----------------------------
# Otras páginas
# -----------------------------
@app.route("/eventos")
def eventos():
    return render_template("calendario.html")

@app.route("/calendario")
def calendario():
    return render_template("calendario.html")

@app.route("/temporizadores")
def temporizadores():
    return render_template("reminders.html")

# -----------------------------
# RUN (Render)
# -----------------------------
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)







    





















