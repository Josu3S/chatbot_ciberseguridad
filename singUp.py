import tkinter as tk
from tkinter import messagebox
import mysql.connector

class SimpleUserRegistration:
    def __init__(self, root):
        self.root = root
        self.root.title("Registro de Usuarios")
        self.root.geometry("400x350")  # Aumenté el tamaño para el nuevo botón
        self.root.configure(bg='#f0f0f0')

        # Frame principal
        main_frame = tk.Frame(self.root, bg='#f0f0f0', padx=20, pady=20)
        main_frame.pack(expand=True, fill='both')

        # Título
        tk.Label(main_frame,
                text="Registro de Usuario",
                font=('Helvetica', 16, 'bold'),
                bg='#f0f0f0').pack(pady=10)

        # Campo para nombre de usuario
        tk.Label(main_frame, text="Nombre de usuario:", bg='#f0f0f0').pack(pady=5)
        self.entry_name = tk.Entry(main_frame, width=30)
        self.entry_name.pack(pady=5)

        # Campo para contraseña
        tk.Label(main_frame, text="Contraseña:", bg='#f0f0f0').pack(pady=5)
        self.entry_password = tk.Entry(main_frame, width=30, show='*')
        self.entry_password.pack(pady=5)

        # Confirmación de contraseña
        tk.Label(main_frame, text="Confirmar contraseña:", bg='#f0f0f0').pack(pady=5)
        self.entry_confirm = tk.Entry(main_frame, width=30, show='*')
        self.entry_confirm.pack(pady=5)

        # Botones superiores (Registrar y Limpiar)
        button_frame_top = tk.Frame(main_frame, bg='#f0f0f0')
        button_frame_top.pack(pady=10)

        tk.Button(button_frame_top, text="Registrar",
                 command=self.register_user,
                 bg='#4CAF50', fg='white',
                 width=15).pack(side=tk.LEFT, padx=5)

        tk.Button(button_frame_top, text="Limpiar",
                 command=self.clear_fields,
                 bg='#f44336', fg='white',
                 width=15).pack(side=tk.LEFT, padx=5)

        # Botón inferior para ir a Login
        button_frame_bottom = tk.Frame(main_frame, bg='#f0f0f0')
        button_frame_bottom.pack(pady=15)

        tk.Button(button_frame_bottom,
                 text="¿Ya tienes cuenta? Ir a Login",
                 command=self.go_to_login,
                 bg='#2196F3', fg='white',
                 width=25).pack()

    def db_connection(self):
        """Establece conexión con la base de datos"""
        try:
            conexion = mysql.connector.connect(
                host="localhost",
                port=3306,
                user="root",
                password="root",
                database="usuarios"
            )
            return conexion
        except mysql.connector.Error as err:
            messagebox.showerror("Error de conexión", f"No se pudo conectar a la BD:\n{err}")
            return None

    def register_user(self):
        """Registra un nuevo usuario en la base de datos"""
        name = self.entry_name.get()
        password = self.entry_password.get()
        confirm = self.entry_confirm.get()

        # Validaciones básicas
        if not name or not password:
            messagebox.showwarning("Campos vacíos", "Nombre y contraseña son obligatorios")
            return

        if password != confirm:
            messagebox.showwarning("Error", "Las contraseñas no coinciden")
            return

        # Conexión a BD
        conexion = self.db_connection()
        if not conexion:
            return

        try:
            cursor = conexion.cursor()

            # Verificar si el usuario ya existe
            cursor.execute("SELECT * FROM usuarios WHERE name = %s", (name,))
            if cursor.fetchone():
                messagebox.showwarning("Usuario existente", "Este nombre de usuario ya está registrado")
                return

            # Insertar nuevo usuario
            query = "INSERT INTO usuarios (name, password) VALUES (%s, %s)"
            cursor.execute(query, (name, password))
            conexion.commit()

            messagebox.showinfo("Éxito", "Usuario registrado correctamente")
            self.clear_fields()

        except mysql.connector.Error as err:
            messagebox.showerror("Error en BD", f"Error al registrar usuario:\n{err}")
        finally:
            if conexion.is_connected():
                cursor.close()
                conexion.close()

    def clear_fields(self):
        """Limpia todos los campos del formulario"""
        self.entry_name.delete(0, tk.END)
        self.entry_password.delete(0, tk.END)
        self.entry_confirm.delete(0, tk.END)

    def go_to_login(self):
        """Cierra la ventana de registro y abre el login"""
        self.root.destroy()  # Cierra la ventana actual
        # Crear la ventana de login
        login_root = tk.Tk()
        # Aquí deberías importar y crear tu clase de Login
        # from tu_archivo_login import LoginApp
        # login_app = LoginApp(login_root)
        # Mientras tanto, mostramos un mensaje:
        tk.Label(login_root, text="Aquí iría tu ventana de Login",
                padx=50, pady=50).pack()
        login_root.mainloop()

if __name__ == "__main__":
    root = tk.Tk()
    app = SimpleUserRegistration(root)
    root.mainloop()