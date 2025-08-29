<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Salva la Empresa</title>
<style>
  body { font-family: Arial, sans-serif; max-width: 800px; margin: auto; padding: 20px; background: #f4f4f4; }
  h1 { text-align: center; color: #2c3e50; }
  .opcion { margin: 10px 0; }
  button { padding: 10px 20px; margin: 5px 0; font-size: 16px; cursor: pointer; }
  .resultado { font-weight: bold; margin-top: 20px; }
</style>
</head>
<body>

<h1>🎯 Salva la Empresa</h1>
<div id="juego"></div>
<div id="puntaje"></div>

<script>
const situaciones = [
  {
    pregunta: "1️⃣ Inversión inicial: ¿Cuánto tiempo esperas para ver resultados?",
    opciones: [
      {texto: "Invertir fuertemente ahora (10 días)", puntaje: 5, evento: "El mercado reaccionó de manera inesperada."},
      {texto: "Invertir moderadamente (10 meses)", puntaje: 10, evento: "Los clientes muestran interés gradual."},
      {texto: "Invertir poco (10 años)", puntaje: 15, evento: "Crecimiento lento pero estable."}
    ]
  },
  {
    pregunta: "2️⃣ Expansión del mercado: ¿Cómo actúas?",
    opciones: [
      {texto: "Expandir rápido (10 días)", puntaje: 10, evento: "Riesgo alto por falta de preparación."},
      {texto: "Expandir gradualmente (10 meses)", puntaje: 12, evento: "Estrategia equilibrada, clientes satisfechos."},
      {texto: "Mantener mercado (10 años)", puntaje: 15, evento: "Riesgo bajo, pero la competencia avanza."}
    ]
  },
  {
    pregunta: "3️⃣ Innovación: ¿Qué estrategia sigues?",
    opciones: [
      {texto: "Lanzar versión ahora (10 días)", puntaje: 8, evento: "Algunos clientes adoptaron rápido la nueva versión."},
      {texto: "Mejorar y lanzar (10 meses)", puntaje: 15, evento: "Producto bien recibido."},
      {texto: "Esperar innovación disruptiva (10 años)", puntaje: 20, evento: "Gran ventaja si persiste."}
    ]
  },
  {
    pregunta: "4️⃣ Gestión del equipo: El personal está desmotivado. ¿Qué haces?",
    opciones: [
      {texto: "Aumentar salarios inmediatos (10 días)", puntaje: 10, evento: "Motivación instantánea, presupuesto afectado."},
      {texto: "Capacitar y mejorar cultura laboral (10 meses)", puntaje: 15, evento: "El equipo se fortalece a mediano plazo."},
      {texto: "Mantener estructura y esperar (10 años)", puntaje: 20, evento: "Riesgo de rotación alta."}
    ]
  },
  {
    pregunta: "5️⃣ Tecnología: La competencia lanza un producto avanzado. ¿Qué haces?",
    opciones: [
      {texto: "Actualizar rápido tu producto (10 días)", puntaje: 10, evento: "Riesgo alto, oportunidad de ganar mercado."},
      {texto: "Mejorar producto a mediano plazo (10 meses)", puntaje: 15, evento: "Estrategia segura y mejoras efectivas."},
      {texto: "Esperar innovación disruptiva (10 años)", puntaje: 20, evento: "Gran ventaja si persiste hasta el lanzamiento."}
    ]
  }
];

let paso = 0;
let puntajeTotal = 0;

function mostrarSituacion() {
  const div = document.getElementById("juego");
  div.innerHTML = "";
  
  if(paso < situaciones.length) {
    const situacion = situaciones[paso];
    const pregunta = document.createElement("p");
    pregunta.textContent = situacion.pregunta;
    div.appendChild(pregunta);
    
    situacion.opciones.forEach((opcion, index) => {
      const btn = document.createElement("button");
      btn.textContent = opcion.texto;
      btn.onclick = () => {
        const aleatorio = Math.random() < 0.7 ? opcion.puntaje : -opcion.puntaje; // 70% éxito
        puntajeTotal += aleatorio;
        const evento = document.createElement("p");
        evento.textContent = "📌 Evento: " + opcion.evento + " (+" + aleatorio + " pts)";
        div.appendChild(evento);
        paso++;
        const puntajeDiv = document.getElementById("puntaje");
        puntajeDiv.textContent = "Puntaje acumulado: " + puntajeTotal;
        setTimeout(mostrarSituacion, 1000);
      };
      div.appendChild(btn);
    });
  } else {
    mostrarResultado();
  }
}

function mostrarResultado() {
  const div = document.getElementById("juego");
  div.innerHTML = "";
  const res = document.createElement("p");
  res.className = "resultado";
  res.textContent = "🏁 Resultado Final 🏁\nPuntaje total: " + puntajeTotal;
  div.appendChild(res);
  
  const mensaje = document.createElement("p");
  if(puntajeTotal >= 50) {
    mensaje.textContent = "🎉 ¡Felicidades! Salvaste y creciste la empresa exitosamente.";
  } else if(puntajeTotal >= 25) {
    mensaje.textContent = "⚠️ La empresa sobrevive con dificultades.";
  } else {
    mensaje.textContent = "💀 La empresa quebró. Mejor suerte la próxima vez.";
  }
  div.appendChild(mensaje);
}

mostrarSituacion();
</script>
</body>
</html>
