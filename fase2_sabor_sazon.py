from datetime import datetime
import tkinter as tk
from tkinter import messagebox, ttk

from gestion_clientes import GestionClientes

APP_NAME = "Sabor & Sazón - Gestión de Clientes"


class SaborSazonApp:

  def __init__(self, root, skip_login: bool = False):
    self.root = root
    self.root.title(APP_NAME)
    self.root.geometry("900x620")
    self.root.resizable(False, False)
    self.root.configure(bg="#F7F2EA")
    self.cliente = None
    if skip_login:
      self.show_form()
    else:
      self.show_login()

  def _make_btn(
      self, parent, text, command, bg_color, fg_color="white", width=None, pady=8
  ):
    """Crea un botón de alto contraste compatible con macOS."""
    btn = tk.Label(
        parent,
        text=text,
        bg=bg_color,
        fg=fg_color,
        font=("Arial", 10, "bold"),
        padx=14,
        pady=pady,
        cursor="hand2",
    )
    if width:
      btn.configure(width=width)
    btn.bind("<Button-1>", lambda _e, cb=command: cb())
    return btn

  def clear(self):
    for widget in self.root.winfo_children():
      widget.destroy()

  def header(self, title, subtitle=""):
    frame = tk.Frame(self.root, bg="#6B3E26", height=95)
    frame.pack(fill="x")
    tk.Label(
        frame,
        text="S&S",
        font=("Arial", 24, "bold"),
        bg="#6B3E26",
        fg="white",
    ).pack(side="left", padx=25, pady=15)
    tk.Label(
        frame,
        text=title,
        font=("Arial", 20, "bold"),
        bg="#6B3E26",
        fg="white",
    ).pack(anchor="w", pady=(14, 0))
    if subtitle:
      tk.Label(
          frame,
          text=subtitle,
          font=("Arial", 10),
          bg="#6B3E26",
          fg="#F5E9DD",
      ).pack(anchor="w")

  def show_login(self):
    self.clear()
    self.root.geometry("700x480")
    self.header(
        "Sabor & Sazón",
        "Sistema de gestión de clientes y sesiones gastronómicas",
    )
    card = tk.Frame(self.root, bg="white", bd=1, relief="solid")
    card.place(relx=0.5, rely=0.57, anchor="center", width=430, height=270)

    tk.Label(
        card,
        text="Acceso a la aplicación",
        font=("Arial", 17, "bold"),
        bg="white",
        fg="#3D2418",
    ).pack(pady=(28, 8))
    tk.Label(card, text="Contraseña", font=("Arial", 11), bg="white").pack(
        pady=(12, 5)
    )
    self.password_var = tk.StringVar()
    entry = tk.Entry(
        card,
        textvariable=self.password_var,
        show="*",
        font=("Arial", 13),
        justify="center",
        width=22,
    )
    entry.pack()
    entry.focus_set()
    entry.bind("<Return>", lambda _e: self.validate_password())

    self._make_btn(
        card,
        "Ingresar",
        self.validate_password,
        bg_color="#8B5E3C",
        fg_color="white",
        width=18,
        pady=7,
    ).pack(pady=22)

    tk.Label(
        card,
        text="Autora: Ana Isabel Blanco Jaramillo",
        font=("Arial", 9),
        bg="white",
        fg="#666666",
    ).pack()

  def validate_password(self):
    if self.password_var.get() == "1793":
      self.show_form()
    else:
      messagebox.showerror(
          "Acceso denegado", "La contraseña ingresada no es correcta."
      )
      self.password_var.set("")

  def show_form(self):
    self.clear()
    self.root.geometry("900x620")
    self.header("Registro de datos", "Ingrese la información del cliente")
    content = tk.Frame(self.root, bg="#F7F2EA")
    content.pack(fill="both", expand=True, padx=35, pady=25)

    form = tk.Frame(content, bg="white", bd=1, relief="solid")
    form.pack(fill="both", expand=True)

    self.identificacion = tk.StringVar()
    self.nombre = tk.StringVar()
    self.genero = tk.StringVar(value="Femenino")
    self.menu = tk.StringVar()
    self.sesiones = tk.StringVar()
    self.costo = tk.StringVar()
    self.fecha = tk.StringVar(
        value=datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    )

    labels = [
        "Identificación",
        "Nombre completo",
        "Género",
        "Tipo de menú",
        "Número de sesiones",
        "Fecha de registro",
        "Costo por sesión",
    ]
    vars_ = [
        self.identificacion,
        self.nombre,
        self.genero,
        self.menu,
        self.sesiones,
        self.fecha,
        self.costo,
    ]

    for i, (label, var) in enumerate(zip(labels, vars_)):
      tk.Label(
          form,
          text=label + ":",
          font=("Arial", 11, "bold"),
          bg="white",
          fg="#3D2418",
      ).grid(row=i, column=0, sticky="w", padx=30, pady=12)

      if label == "Género":
        combo = ttk.Combobox(
            form,
            textvariable=var,
            values=["Masculino", "Femenino"],
            state="readonly",
            width=32,
        )
        combo.grid(row=i, column=1, sticky="w", padx=15)
      elif label == "Tipo de menú":
        combo = ttk.Combobox(
            form,
            textvariable=var,
            values=list(GestionClientes.PRECIOS.keys()),
            state="readonly",
            width=32,
        )
        combo.grid(row=i, column=1, sticky="w", padx=15)
        combo.bind("<<ComboboxSelected>>", self.update_cost)
      else:
        state = (
            "disabled"
            if label in ("Fecha de registro", "Costo por sesión")
            else "normal"
        )
        tk.Entry(
            form, textvariable=var, width=35, font=("Arial", 10), state=state
        ).grid(row=i, column=1, sticky="w", padx=15)

    buttons = tk.Frame(content, bg="#F7F2EA")
    buttons.pack(pady=15)

    self._make_btn(
        buttons,
        "Guardar Registro",
        self.save_record,
        bg_color="#6B3E26",
        fg_color="white",
        width=20,
    ).grid(row=0, column=0, padx=7)

    self._make_btn(
        buttons,
        "Calcular Costo / Mostrar Reporte",
        self.show_report,
        bg_color="#8B5E3C",
        fg_color="white",
        width=28,
    ).grid(row=0, column=1, padx=7)

    self._make_btn(
        buttons,
        "Salir de la Aplicación",
        self.exit_app,
        bg_color="#444444",
        fg_color="white",
        width=20,
    ).grid(row=0, column=2, padx=7)

  def update_cost(self, event=None):
    self.costo.set(f"${GestionClientes.PRECIOS[self.menu.get()]:,.0f}")

  def validate_form(self):
    if not self.identificacion.get().strip():
      messagebox.showwarning("Dato requerido", "Ingrese la identificación.")
      return False
    if not self.nombre.get().strip():
      messagebox.showwarning("Dato requerido", "Ingrese el nombre completo.")
      return False
    if not self.menu.get():
      messagebox.showwarning("Dato requerido", "Seleccione un tipo de menú.")
      return False
    try:
      sesiones = int(self.sesiones.get())
      if sesiones <= 0:
        raise ValueError
    except ValueError:
      messagebox.showwarning(
          "Dato inválido",
          "El número de sesiones debe ser un entero mayor que cero.",
      )
      return False
    return True

  def save_record(self):
    if not self.validate_form():
      return
    self.cliente = GestionClientes(
        identificacion=self.identificacion.get().strip(),
        nombre=self.nombre.get().strip(),
        genero=self.genero.get(),
        tipo_menu=self.menu.get(),
        numero_sesiones=int(self.sesiones.get()),
        fecha_registro=self.fecha.get(),
    )
    self.costo.set(f"${self.cliente.costo_por_sesion:,.0f}")
    messagebox.showinfo(
        "Registro guardado",
        "Los datos fueron almacenados correctamente en el objeto"
        " GestionClientes.",
    )

  def show_report(self):
    if self.cliente is None:
      if not self.validate_form():
        return
      self.save_record()
      if self.cliente is None:
        return

    total = self.cliente.calcular_costo_total()
    win = tk.Toplevel(self.root)
    win.title("Reporte de servicio")
    win.geometry("540x500")
    win.configure(bg="#F7F2EA")
    tk.Label(
        win,
        text="Reporte de Servicio",
        font=("Arial", 19, "bold"),
        bg="#6B3E26",
        fg="white",
        pady=18,
    ).pack(fill="x")
    report = tk.Frame(win, bg="white", bd=1, relief="solid")
    report.pack(fill="both", expand=True, padx=25, pady=25)

    data = [
        ("Identificación", self.cliente.identificacion),
        ("Nombre completo", self.cliente.nombre),
        ("Género", self.cliente.genero),
        ("Tipo de menú", self.cliente.tipo_menu),
        ("Sesiones tomadas", str(self.cliente.numero_sesiones)),
        ("Fecha de registro", self.cliente.fecha_registro),
        ("Costo por sesión", f"${self.cliente.costo_por_sesion:,.0f}"),
        ("Costo total", f"${total:,.0f}"),
    ]
    for i, (key, value) in enumerate(data):
      tk.Label(
          report,
          text=key + ":",
          font=("Arial", 10, "bold"),
          bg="white",
          fg="#3D2418",
      ).grid(row=i, column=0, sticky="w", padx=20, pady=9)
      tk.Label(report, text=value, font=("Arial", 10), bg="white").grid(
          row=i, column=1, sticky="w", padx=10
      )

    self._make_btn(
        win,
        "Cerrar reporte",
        win.destroy,
        bg_color="#6B3E26",
        fg_color="white",
        width=20,
        pady=7,
    ).pack(pady=(0, 18))

  def exit_app(self):
    if messagebox.askyesno(
        "Salir", "¿Realmente desea salir de la aplicación?"
    ):
      self.root.destroy()


def open_phase2_direct(window: tk.Misc) -> SaborSazonApp:
  """Abre Sabor & Sazón directamente sobre la ventana dada sin pedir clave."""
  return SaborSazonApp(window, skip_login=True)