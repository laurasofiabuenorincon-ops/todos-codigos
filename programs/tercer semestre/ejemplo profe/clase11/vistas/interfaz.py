import tkinter as tk
from controladores.validaciones import Validaciones
from modelos.usuario import Usuario

class Interfaz():

    def mostrar_interfaz():
        ventanaPrincipal = tk.Tk()

        usuario = Usuario(ventanaPrincipal)

        labelNombre = tk.Label(ventanaPrincipal, text="Nombre")
        entryNombre = tk.Entry(ventanaPrincipal, textvariable=usuario.nombre)
        labelValidacionNombre = tk.Label(ventanaPrincipal, text="")

        def evento_presionar_tecla(evento):
            global texto_validar_nombre
            if Validaciones.validarLetras(usuario.nombre):
                texto_validar_nombre = ""
            else:
                texto_validar_nombre = "Solo se permiten letras"
            labelValidacionNombre.config(text = texto_validar_nombre)

        #creando la ventana
        ventanaPrincipal.title("Ventana Principal")
        ventanaPrincipal.geometry("300x300")
        labelNombre.pack()
        entryNombre.bind("<KeyRelease>", evento_presionar_tecla)
        entryNombre.pack()
        labelValidacionNombre.pack()

        ventanaPrincipal.mainloop()