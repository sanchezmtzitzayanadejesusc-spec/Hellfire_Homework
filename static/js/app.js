// Cargar recordatorios guardados
document.addEventListener("DOMContentLoaded", function () {
    cargarRecordatorios();
    setInterval(revisarRecordatorios, 1000);
});

// Guardar recordatorio
function guardarRecordatorio() {
    const mensaje = document.getElementById("mensaje").value;

    const hora = obtenerValorWheel("horas");
    const minuto = obtenerValorWheel("minutos");
    const horaCompleta = `${hora}:${minuto}`;

    if (!mensaje.trim()) {
        alert("Escribe un mensaje");
        return;
    }

    const recordatorio = {
        mensaje: mensaje,
        hora: horaCompleta
    };

    let lista = JSON.parse(localStorage.getItem("recordatorios")) || [];
    lista.push(recordatorio);

    localStorage.setItem("recordatorios", JSON.stringify(lista));

    cargarRecordatorios();
    document.getElementById("mensaje").value = "";
}

// Detectar hora seleccionada del wheel
function obtenerValorWheel(id) {
    const wheel = document.getElementById(id);
    const index = Math.round(wheel.scrollTop / 40);
    return wheel.children[index].innerText;
}

// Mostrar recordatorios
function cargarRecordatorios() {
    const ul = document.getElementById("lista-recordatorios");
    ul.innerHTML = "";

    let lista = JSON.parse(localStorage.getItem("recordatorios")) || [];

    lista.forEach((r, i) => {
        let li = document.createElement("li");
        li.innerHTML = `
            <span>${r.hora} — ${r.mensaje}</span>
            <button class="delete-btn" onclick="borrarRecordatorio(${i})">X</button>
        `;
        ul.appendChild(li);
    });
}

// Borrar
function borrarRecordatorio(i) {
    let lista = JSON.parse(localStorage.getItem("recordatorios")) || [];
    lista.splice(i, 1);
    localStorage.setItem("recordatorios", JSON.stringify(lista));
    cargarRecordatorios();
}

// Revisar si es hora del recordatorio
function revisarRecordatorios() {
    const ahora = new Date();
    let h = ahora.getHours().toString().padStart(2, "0");
    let m = ahora.getMinutes().toString().padStart(2, "0");
    let horaActual = `${h}:${m}`;

    let lista = JSON.parse(localStorage.getItem("recordatorios")) || [];

    lista.forEach(r => {
        if (r.hora === horaActual) {
            mostrarNotificacion(r.mensaje);
        }
    });
}

// Notificación en pantalla
function mostrarNotificacion(texto) {
    const noti = document.getElementById("noti");

    noti.innerText = texto;
    noti.classList.remove("oculto");

    setTimeout(() => {
        noti.classList.add("oculto");
    }, 5000);
}







