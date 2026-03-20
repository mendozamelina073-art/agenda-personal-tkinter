# -------------------------------
# AGENDA PERSONAL CON TKINTER
# -------------------------------

import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry

# -------------------------------
# Ventana principal
# -------------------------------

ventana = tk.Tk()
ventana.title("Agenda Personal")
ventana.geometry("700x400")

# -------------------------------
# Frames (contenedores)
# -------------------------------

frame_lista = tk.Frame(ventana)
frame_lista.pack(pady=10)

frame_entrada = tk.Frame(ventana)
frame_entrada.pack(pady=10)

frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=10)

# -------------------------------
# TreeView para mostrar eventos
# -------------------------------

columnas = ("Fecha", "Hora", "Descripción")

tabla = ttk.Treeview(frame_lista, columns=columnas, show="headings")

for col in columnas:
    tabla.heading(col, text=col)
    tabla.column(col, width=150)

tabla.pack()

# -------------------------------
# Campos de entrada
# -------------------------------

# Fecha
label_fecha = tk.Label(frame_entrada, text="Fecha:")
label_fecha.grid(row=0, column=0, padx=5, pady=5)

entry_fecha = DateEntry(frame_entrada, date_pattern="yyyy-mm-dd")
entry_fecha.grid(row=0, column=1, padx=5, pady=5)

# Hora
label_hora = tk.Label(frame_entrada, text="Hora:")
label_hora.grid(row=1, column=0, padx=5, pady=5)

entry_hora = tk.Entry(frame_entrada)
entry_hora.grid(row=1, column=1, padx=5, pady=5)

# Descripción
label_desc = tk.Label(frame_entrada, text="Descripción:")
label_desc.grid(row=2, column=0, padx=5, pady=5)

entry_desc = tk.Entry(frame_entrada, width=40)
entry_desc.grid(row=2, column=1, padx=5, pady=5)

# -------------------------------
# Funciones de la aplicación
# -------------------------------

def agregar_evento():
    fecha = entry_fecha.get()
    hora = entry_hora.get()
    descripcion = entry_desc.get()

    if fecha == "" or hora == "" or descripcion == "":
        messagebox.showwarning("Campos vacíos", "Debe completar todos los campos")
        return

    tabla.insert("", "end", values=(fecha, hora, descripcion))

    entry_hora.delete(0, tk.END)
    entry_desc.delete(0, tk.END)


def eliminar_evento():
    seleccionado = tabla.selection()

    if not seleccionado:
        messagebox.showwarning("Selección", "Seleccione un evento para eliminar")
        return

    confirmar = messagebox.askyesno("Confirmar", "¿Eliminar evento seleccionado?")

    if confirmar:
        tabla.delete(seleccionado)


def salir():
    ventana.quit()

# -------------------------------
# Botones
# -------------------------------

btn_agregar = tk.Button(frame_botones, text="Agregar Evento", command=agregar_evento)
btn_agregar.grid(row=0, column=0, padx=10)

btn_eliminar = tk.Button(frame_botones, text="Eliminar Evento Seleccionado", command=eliminar_evento)
btn_eliminar.grid(row=0, column=1, padx=10)

btn_salir = tk.Button(frame_botones, text="Salir", command=salir)
btn_salir.grid(row=0, column=2, padx=10)

# -------------------------------
# Ejecutar aplicación
# -------------------------------

ventana.mainloop()