// Aquí "capturamos" los elementos HTML usando sus id, para poder manipularlos con JS
let titulo = document.getElementById("titulo");          
let btnCambiar = document.getElementById("btn-cambiar"); 
let btnToggle = document.getElementById("btn-toggle");   
let btnAgregar = document.getElementById("btn-agregar"); 
let listaPlatos = document.getElementById("lista-platos"); 

// Función que cambia el texto del título
function cambiarTitulo() {
  // .textContent modifica el contenido de texto dentro del <h1>
  // titulo.textContent = "🍕 ¡Ahora es un Portal de Pizzas!";
  if (titulo.textContent === "🍲 Bienvenido al Portal de Comidas") {
      titulo.textContent = "🍕 ¡Ahora es un Portal de Pizzas!";
  } else {
      titulo.textContent = "🍲 Bienvenido al Portal de Comidas";
    }
}

// Función que muestra u oculta la lista de platos
function toggleLista() {
  // Si la lista está oculta (display = none), la mostramos
  if (listaPlatos.style.display === "none") {
    listaPlatos.style.display = "block"; // vuelve a aparecer
  } else {
    // Si no está oculta, la escondemos
    listaPlatos.style.display = "none";
  }
}

// Función que agrega un nuevo plato a la lista
function agregarPlato() {
  // Creamos un nuevo elemento <li>
  let nuevoPlato = document.createElement("li");

  // Le damos texto dinámico → contará los platos que ya existen
  nuevoPlato.textContent = "Nuevo Plato " + (listaPlatos.children.length + 1);

  // Insertamos el nuevo <li> dentro del <ul>
  listaPlatos.appendChild(nuevoPlato);
}


// Cuando se haga clic en el botón "Cambiar título", ejecuta cambiarTitulo()
btnCambiar.addEventListener("click", cambiarTitulo);

// Cuando se haga clic en el botón "Mostrar/Ocultar", ejecuta toggleLista()
btnToggle.addEventListener("click", toggleLista);

// Cuando se haga clic en el botón "Agregar plato", ejecuta agregarPlato()
btnAgregar.addEventListener("click", agregarPlato);