import tkinter as tk
from tkinter import ttk

class FrmUsuarios(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("FrmUsuarios")
        self.geometry("500x400")

        # Lista para almacenar los usuarios
        self.lista_usuarios = []

        # Etiquetas y entradas
        tk.Label(self, text="Nombre:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
        tk.Label(self, text="Apellido:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        tk.Label(self, text="Email:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        tk.Label(self, text="Clave:").grid(row=3, column=0, padx=10, pady=5, sticky="e")

        self.txtNombre = tk.Entry(self)
        self.txtApellido = tk.Entry(self)
        self.txtEmail = tk.Entry(self)
        self.txtClave = tk.Entry(self, show="*")

        self.txtNombre.grid(row=0, column=1, padx=10, pady=5)
        self.txtApellido.grid(row=1, column=1, padx=10, pady=5)
        self.txtEmail.grid(row=2, column=1, padx=10, pady=5)
        self.txtClave.grid(row=3, column=1, padx=10, pady=5)

        # Botones
        btnGuardar = tk.Button(self, text="Guardar", command=self.guardar_usuario)
        btnListar = tk.Button(self, text="Listar", command=self.listar_usuarios)

        btnGuardar.grid(row=4, column=0, padx=10, pady=10)
        btnListar.grid(row=4, column=1, padx=10, pady=10)

        # Panel (Frame) donde se mostrarán los datos
        self.panel = tk.Frame(self, relief="sunken", borderwidth=2)
        self.panel.grid(row=5, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")

        # Cuadro de texto para mostrar lista
        self.txtLista = tk.Text(self.panel, width=50, height=10)
        self.txtLista.pack(padx=5, pady=5)

    def guardar_usuario(self):
        nombre = self.txtNombre.get()
        apellido = self.txtApellido.get()
        email = self.txtEmail.get()
        clave = self.txtClave.get()

        if nombre and apellido and email and clave:
            usuario = {
                "Nombre": nombre,
                "Apellido": apellido,
                "Email": email,
                "Clave": clave
            }
            self.lista_usuarios.append(usuario)

            # limpiar cajas
            self.txtNombre.delete(0, tk.END)
            self.txtApellido.delete(0, tk.END)
            self.txtEmail.delete(0, tk.END)
            self.txtClave.delete(0, tk.END)

            self.txtLista.insert(tk.END, "Usuario guardado!\n")
        else:
            self.txtLista.insert(tk.END, "Faltan datos por ingresar.\n")

    def listar_usuarios(self):
        self.txtLista.delete(1.0, tk.END)
        if not self.lista_usuarios:
            self.txtLista.insert(tk.END, "No hay usuarios registrados.\n")
        else:
            for idx, usuario in enumerate(self.lista_usuarios, start=1):
                self.txtLista.insert(tk.END, f"{idx}. {usuario['Nombre']} {usuario['Apellido']} - {usuario['Email']}\n")


# MAIN
if __name__ == "__main__":
    app = FrmUsuarios()
    app.mainloop()