import tkinter as tk
from tkinter import messagebox

rangos = {
    "niños": {
        "hombre": (11, 15),
        "mujer": (11, 15),
    },
    "adultos": {
        "hombre": (13, 17),
        "mujer": (12, 15),
    },
    "embarazo": {
        "mujer": (11, 14)
    }
}

def calcular():

    try:
        edad = int(entry_edad.get())
        genero = genero_var.get()
        hemoglobina = float(entry_hemo.get())
        embarazada = embarazo_var.get()

        if genero == "":
            messagebox.showerror("Error", "Selecciona un género")
            return

        if genero == "mujer" and embarazada:
            minimo, maximo = rangos["embarazo"]["mujer"]
        
        if genero == "hombre" and embarazada:
            messagebox.showerror("")
            return

        elif edad <= 14:
            minimo, maximo = rangos["niños"][genero]

        else:
            minimo, maximo = rangos["adultos"][genero]

        if hemoglobina < minimo:
            resultado = "Hemoglobina Baja"
        elif hemoglobina <= maximo:
            resultado = "Hemoglobina Normal"
        else:
            resultado = "Hemoglobina Alta"

        label_resultado.config(text=f"Resultado: {resultado}")

    except ValueError:
        messagebox.showerror("Error", "Datos inválidos")


# ventana
ventana = tk.Tk()
ventana.title("🫀 Hemograma")
ventana.geometry("490x300")

# edad
tk.Label(ventana, text="Edad").pack()
entry_edad = tk.Entry(ventana)
entry_edad.pack()

# genero
tk.Label(ventana, text="Genero").pack()

genero_var = tk.StringVar()

tk.Radiobutton(ventana, text="Hombre", variable=genero_var, value="hombre").pack()
tk.Radiobutton(ventana, text="Mujer", variable=genero_var, value="mujer").pack()

# hemoglobina
tk.Label(ventana, text="Nivel de Hemoglobina").pack()
entry_hemo = tk.Entry(ventana)
entry_hemo.pack()

# embarazo
embarazo_var = tk.BooleanVar()

tk.Checkbutton(ventana, text="Embarazada", variable=embarazo_var).pack()

# boton
tk.Button(ventana, text="Calcular", command=calcular).pack(pady=10)

# resultado
label_resultado = tk.Label(ventana, text="Resultado: ")
label_resultado.pack()

ventana.mainloop()