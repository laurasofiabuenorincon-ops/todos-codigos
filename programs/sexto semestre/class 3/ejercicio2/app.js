// Seleccionamos los elementos del DOM
let form = document.getElementById("form-plato");
let inputPlato = document.getElementById("plato");
let listaPlatos = document.getElementById("lista-platos");
let mensaje = document.getElementById("mensaje");

// Escuchamos el evento submit del formulario
form.addEventListener("submit", function(event) {
  event.preventDefault(); // evita recargar la página

  // Capturamos el valor del input
  let nombrePlato = inputPlato.value.trim();
  console.log("Formulario creado", nombrePlato)

  if (nombrePlato !== "") {
    // Creamos un nuevo <li>
    let nuevoLi = document.createElement("li");
    nuevoLi.textContent = nombrePlato;

    // Lo añadimos a la lista
    listaPlatos.appendChild(nuevoLi);
    console.log("El plato agregado a la lista es", nombrePlato);

    // Mostramos mensaje de confirmación
    mensaje.textContent = `✅ Plato "${nombrePlato}" agregado con éxito.`;
    mensaje.classList.remove("oculto");
    mensaje.style.color = "green";

    // Limpiamos el input
    inputPlato.value = "";
  } else {
    // Si está vacío, mostramos advertencia
    mensaje.textContent = "⚠️ Por favor, escribe un plato válido.";
    mensaje.classList.remove("oculto");
    mensaje.style.color = "red";
  }
});


