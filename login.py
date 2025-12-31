import tkinter as tk
from tkinter import messagebox
import mysql.connector


class AuthSystem:
    def __init__(self):
        self.root = tk.Tk()
        self.show_login()
        self.root.mainloop()

    def db_connection(self):
        """Establece conexión con la base de datos"""
        try:
            return mysql.connector.connect(
                host="localhost",
                port=3306,
                user="root",
                password="root",
                database="usuarios"
            )
        except mysql.connector.Error as err:
            messagebox.showerror("Error de conexión", f"No se pudo conectar a la BD:\n{err}")
            return None

    def clear_window(self):
        """Limpia todos los widgets de la ventana principal"""
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_login(self):
        """Muestra la interfaz de login"""
        self.clear_window()
        self.root.title("Login - Chatbot de Ciberseguridad")
        self.root.geometry("400x300")

        main_frame = tk.Frame(self.root, bg='#f0f0f0', padx=20, pady=20)
        main_frame.pack(expand=True, fill='both')

        # Logo/Título
        tk.Label(main_frame,
                 text="🔐 Chatbot Ciberseguridad",
                 font=('Helvetica', 16, 'bold'),
                 bg='#f0f0f0').pack(pady=20)

        # Campos de login
        tk.Label(main_frame, text="Usuario:", bg='#f0f0f0').pack()
        self.login_user = tk.Entry(main_frame, width=25)
        self.login_user.pack(pady=5)

        tk.Label(main_frame, text="Contraseña:", bg='#f0f0f0').pack()
        self.login_pass = tk.Entry(main_frame, width=25, show='•')
        self.login_pass.pack(pady=5)

        # Botón de login
        tk.Button(main_frame,
                  text="Ingresar",
                  command=self.verify_login,
                  bg='#4CAF50', fg='white',
                  width=15).pack(pady=20)

        # Enlace a registro
        register_link = tk.Label(main_frame,
                                 text="¿No tienes cuenta? Regístrate",
                                 fg='blue', cursor='hand2',
                                 bg='#f0f0f0')
        register_link.pack()
        register_link.bind("<Button-1>", lambda e: self.show_signup())

    def show_signup(self):
        """Muestra la interfaz de registro"""
        self.clear_window()
        self.root.title("Registro - Chatbot de Ciberseguridad")
        self.root.geometry("400x350")

        main_frame = tk.Frame(self.root, bg='#f0f0f0', padx=20, pady=20)
        main_frame.pack(expand=True, fill='both')

        # Título
        tk.Label(main_frame,
                 text="📝 Registro de Usuario",
                 font=('Helvetica', 16, 'bold'),
                 bg='#f0f0f0').pack(pady=10)

        # Campos de registro
        tk.Label(main_frame, text="Nombre de usuario:", bg='#f0f0f0').pack()
        self.signup_user = tk.Entry(main_frame, width=25)
        self.signup_user.pack(pady=5)

        tk.Label(main_frame, text="Contraseña:", bg='#f0f0f0').pack()
        self.signup_pass = tk.Entry(main_frame, width=25, show='•')
        self.signup_pass.pack(pady=5)

        tk.Label(main_frame, text="Confirmar contraseña:", bg='#f0f0f0').pack()
        self.signup_confirm = tk.Entry(main_frame, width=25, show='•')
        self.signup_confirm.pack(pady=5)

        # Botones
        btn_frame = tk.Frame(main_frame, bg='#f0f0f0')
        btn_frame.pack(pady=15)

        tk.Button(btn_frame,
                  text="Registrar",
                  command=self.register_user,
                  bg='#4CAF50', fg='white',
                  width=12).pack(side=tk.LEFT, padx=5)

        tk.Button(btn_frame,
                  text="Volver",
                  command=self.show_login,
                  bg='#f44336', fg='white',
                  width=12).pack(side=tk.LEFT, padx=5)

    def verify_login(self):
        """Verifica las credenciales de login"""
        username = self.login_user.get()
        password = self.login_pass.get()

        if not username or not password:
            messagebox.showwarning("Error", "Debe completar todos los campos")
            return

        conn = self.db_connection()
        if not conn:
            return

        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM usuarios WHERE name = %s AND password = %s",
                           (username, password))

            if cursor.fetchone():
                messagebox.showinfo("Éxito", "¡Bienvenido al CPCITO!")
                self.root.destroy()
                # Aquí iniciarías el chatbot principal
                # Ejemplo:
                # from chatbot import ChatbotGUI
                # chatbot_window = tk.Tk()
                # ChatbotGUI(chatbot_window)
                # chatbot_window.mainloop()
            else:
                messagebox.showerror("Error", "Credenciales incorrectas")

        except mysql.connector.Error as err:
            messagebox.showerror("Error en BD", f"Error al verificar login:\n{err}")
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()

    def register_user(self):
        """Registra un nuevo usuario"""
        username = self.signup_user.get()
        password = self.signup_pass.get()
        confirm = self.signup_confirm.get()

        if not all([username, password, confirm]):
            messagebox.showwarning("Error", "Todos los campos son obligatorios")
            return

        if password != confirm:
            messagebox.showwarning("Error", "Las contraseñas no coinciden")
            return

        conn = self.db_connection()
        if not conn:
            return

        try:
            cursor = conn.cursor()

            # Verificar si el usuario ya existe
            cursor.execute("SELECT * FROM usuarios WHERE name = %s", (username,))
            if cursor.fetchone():
                messagebox.showwarning("Error", "El usuario ya existe")
                return

            # Insertar nuevo usuario
            cursor.execute("INSERT INTO usuarios (name, password) VALUES (%s, %s)",
                           (username, password))
            conn.commit()

            messagebox.showinfo("Éxito", "Usuario registrado correctamente")
            self.show_login()

        except mysql.connector.Error as err:
            messagebox.showerror("Error en BD", f"Error al registrar usuario:\n{err}")
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()


if __name__ == "__main__":
    app = AuthSystem()