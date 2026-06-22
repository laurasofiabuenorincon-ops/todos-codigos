import tkinter as tk
from tkinter import messagebox, scrolledtext
from colaSubsidio import ColaSubsidios
import time


class InterfazSubsidio: 
    def __init__(self, root):
        self.root = root #1
        self.root.title("Familias en Acción - Cola de Subsidios")
        self.root.geometry("600x500")
        self.root.configure(bg="#E8F0FE")

        self.cola = ColaSubsidios()
        titulo = tk.Label(root, text="Simulador de Cola de Subsidios", font=("Arial", 16, "bold"), bg="#E8F0FE", fg="#003366")
        titulo.pack(pady=10)
        frame_botones = tk.Frame(root, bg="#E9F9F9")
        frame_botones.pack(pady=10)

        tk.Button(frame_botones, text="1 Generar Beneficiarios", command=self.generar_beneficiarios,bg="#7FD4E9", fg="black", width=25, height=2).grid(row=0, column=0, padx=5, pady=5)

        tk.Button(frame_botones, text="2 Procesar Reclamos", command=self.procesar_reclamos,bg="#CC97F0", fg="black", width=25, height=2).grid(row=0, column=1, padx=5, pady=5)

        tk.Button(frame_botones, text="3 Mostrar Resumen", command=self.mostrar_resumen,bg="#ACF6DD", fg="black", width=25, height=2).grid(row=1, column=0, padx=5, pady=5)

        tk.Button(frame_botones, text="4 Mostrar Cola Final", command=self.mostrar_cola_final,bg="#7793EC", fg="black", width=25, height=2).grid(row=1, column=1, padx=5, pady=5)

        tk.Button(frame_botones, text="Salir", command=root.quit,bg="#E97F7F", fg="black", width=52, height=2).grid(row=2, column=0, columnspan=2, pady=10)

        self.text_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=70, height=15, bg="white")
        self.text_area.pack(padx=10, pady=10)

    def generar_beneficiarios(self):
        self.cola.generar_beneficiarios()
        self.text_area.insert(tk.END, "\n Lista inicial generada:\n")
        for i, persona in enumerate(self.cola.cola, start=1):
            self.text_area.insert(tk.END, f"Beneficiario {i}: Edad = {persona.edad}\n")
        self.text_area.insert(tk.END, "-"*60 + "\n")


    def procesar_reclamos(self):
        if not self.cola.cola:
            messagebox.showwarning("Atención", "No hay beneficiarios en la cola.")
            return

        self.text_area.insert(tk.END, "\n Procesando reclamos...\n")
        self.root.update()


        while self.cola.cola:
            persona = self.cola.cola.pop(0)  
            monto = self.cola.calcular_monto(persona.edad)
            self.cola.total_dinero_entregado += monto
            self.cola.total_personas += 1  


            self.text_area.insert(tk.END, f" Beneficiario con edad {persona.edad} reclamó {monto}\n")
            self.text_area.insert(tk.END, f"   Cola restante: {len(self.cola.cola)} beneficiarios\n")
            self.text_area.see(tk.END)
            self.root.update() 
            time.sleep(0.5)  

        self.text_area.insert(tk.END, "-" * 60 + "\n")
        messagebox.showinfo("Procesado", "Todos los reclamos han sido procesados.")


    def mostrar_resumen(self):
        if self.cola.total_personas == 0:
            messagebox.showinfo("Resumen", "Aún no se ha procesado ningún reclamo.")
            return

        resumen = (
            f"\n RESUMEN DEL DÍA\n"
            f"Personas que reclamaron: {self.cola.total_personas}\n"
            f"Total dinero entregado: ${self.cola.total_dinero_entregado}\n"
            f"Personas restantes en cola: {len(self.cola.cola)}\n"
        )

        self.text_area.insert(tk.END, resumen)
        self.text_area.insert(tk.END, "-" * 60 + "\n")


    def mostrar_cola_final(self):
        if not self.cola.cola:
            self.text_area.insert(tk.END, "\n Todos los beneficiarios reclamaron su subsidio.\n")
        else:
            self.text_area.insert(tk.END, "\n Personas que no reclamaron:\n")
            for i, persona in enumerate(self.cola.cola, start=1):
                self.text_area.insert(tk.END, f"Beneficiario {i}: Edad = {persona.edad}\n")
        self.text_area.insert(tk.END, "-"*60 + "\n")


if __name__ == "__main__":
    root = tk.Tk()
    app = InterfazSubsidio(root)
    root.mainloop()