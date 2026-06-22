import tkinter as tk

def validar_numeros(entrada):
    return entrada.isdigit()

def main():
    principal = tk.Tk()
    principal.title('Solo Números')

    frame = tk.Frame(principal, padx=10, pady=10)
    lbl_numero = tk.Label(frame, text='Ingrese un número:')
    lbl_numero.grid(row=0, column=0, padx=5, pady=5)  

    # Creamos una variable para rastrear el contenido del Entry
    entrada_numero = tk.StringVar()

    # Definimos una función de validación
    validar = principal.register(validar_numeros)

    # Creamos el Entry y le aplicamos la función de validación
    txt_numero = tk.Entry(frame, textvariable=entrada_numero, validate='key', validatecommand=(validar, '%P'))
    txt_numero.grid(row=0, column=1, padx=5, pady=5)

    frame.pack(padx=10, pady=10)

    principal.mainloop()

if __name__ == "__main__":
    main()


entrada_texto = tk.StringVar()