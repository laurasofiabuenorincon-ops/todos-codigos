import tkinter as tk

class Cuenta:
    def __init__(self, numero_cuenta, saldo, referencia_usuario):
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo
        self.referencia_usuario = referencia_usuario

    def getNumero_cuenta(self):
        return self.numero_cuenta

    def getSaldo(self):
        return self.saldo

    def getReferencia_usuario(self):
        return self.referencia_usuario

# Lista de cuentas de ejemplo
listaCuentas = [
    Cuenta(numero_cuenta="123", saldo=1000, referencia_usuario="111"),
    Cuenta(numero_cuenta="456", saldo=2000, referencia_usuario="222"),
    # Agrega más cuentas según tus necesidades
]

def mostrar_informacion():
    total_cuentas = len(listaCuentas)
    resultado_text.config(state=tk.NORMAL)
    resultado_text.delete(1.0, tk.END)
    resultado_text.insert(tk.END, "El número total de cuentas es: {}\n".format(total_cuentas))
    resultado_text.insert(tk.END, "Información de cuentas\n")
    for cuenta in listaCuentas:
        cedula = cuenta.getReferencia_usuario()
        resultado_text.insert(tk.END, "Número de cuenta: **{}\n".format(cuenta.getNumero_cuenta()))
        resultado_text.insert(tk.END, "Saldo de la cuenta: {}\n".format(cuenta.getSaldo()))
        resultado_text.insert(tk.END, "Cédula del cliente: **{}\n".format(cedula))
        resultado_text.insert(tk.END, "\n")
    resultado_text.config(state=tk.DISABLED)

# Crear la ventana principal
root = tk.Tk()
root.title("Información de Cuentas")

# Botón para mostrar la información
mostrar_button = tk.Button(root, text="Mostrar Información", command=mostrar_informacion)
mostrar_button.pack(pady=10)

# Área de texto para mostrar el resultado
resultado_text = tk.Text(root, height=20, width=50, state=tk.DISABLED)
resultado_text.pack(padx=10, pady=10)

# Iniciar el bucle principal de Tkinter
root.mainloop()
