from __future__ import annotations

import tkinter as tk
from tkinter import messagebox

from bst_explorer import open_phase4_direct
from fase2_sabor_sazon import open_phase2_direct
from Fase3AnaBlanco import open_phase3_direct

INTEGRATOR_PASSWORD = "FINAL"
APP_TITLE = "Evaluación final"
STUDENT_NAME = "Ana Isabel Blanco Jaramillo"
COURSE_INFO = "Estructura de Datos · 301305 · Grupo 301305_62"


class IntegratorMenuWindow(tk.Toplevel):
    """Menú principal de 4 opciones tras validar la clave FINAL."""

    def __init__(self, master: tk.Misc, root_login: tk.Tk) -> None:
        super().__init__(master)
        self.root_login = root_login
        self.title(f"{APP_TITLE} — Menú Integrador")
        self.geometry("520x390")
        self.configure(bg="#0B192C")
        self.resizable(False, False)
        self.protocol("WM_DELETE_WINDOW", self._exit_all)

        tk.Label(
            self,
            text=APP_TITLE,
            font=("Segoe UI", 18, "bold"),
            fg="#00D4FF",
            bg="#0B192C",
        ).pack(pady=(20, 4))

        tk.Label(
            self,
            text=f"{STUDENT_NAME} — {COURSE_INFO}",
            font=("Segoe UI", 9),
            fg="#94A3B8",
            bg="#0B192C",
        ).pack(pady=(0, 18))

        btn_frame = tk.Frame(self, bg="#0B192C", padx=40)
        btn_frame.pack(fill="both", expand=True)

        options = [
            ("Opción 1: Fase 2 — Sabor & Sazón", self._open_phase_2, "#0284C7", "#FFFFFF"),
            ("Opción 2: Fase 3 — Pilas, Colas y Listas", self._open_phase_3, "#059669", "#FFFFFF"),
            ("Opción 3: Fase 4 — BST Explorer", self._open_phase_4, "#D97706", "#FFFFFF"),
            ("Opción 4: Salir", self._exit_all, "#DC2626", "#FFFFFF"),
        ]

        for label, handler, bg_color, fg_color in options:
            self._create_menu_button(btn_frame, label, handler, bg_color, fg_color)

    def _create_menu_button(
        self,
        parent: tk.Misc,
        text: str,
        handler,
        bg_color: str,
        fg_color: str,
    ) -> None:
        """Crea un botón de alto contraste compatible con macOS."""
        btn = tk.Label(
            parent,
            text=text,
            bg=bg_color,
            fg=fg_color,
            font=("Segoe UI", 10, "bold"),
            pady=11,
            cursor="hand2",
        )
        btn.pack(fill="x", pady=6)
        btn.bind("<Button-1>", lambda _event, cb=handler: cb())

    def _open_phase_2(self) -> None:
        win = tk.Toplevel(self)
        open_phase2_direct(win)

    def _open_phase_3(self) -> None:
        win = tk.Toplevel(self)
        open_phase3_direct(win)

    def _open_phase_4(self) -> None:
        win = tk.Toplevel(self)
        open_phase4_direct(win)

    def _exit_all(self) -> None:
        if messagebox.askyesno(
            "Salir", "¿Deseas cerrar la aplicación Evaluación final?", parent=self
        ):
            self.root_login.destroy()


def run_integrator() -> None:
    login_win = tk.Tk()
    login_win.title(f"{APP_TITLE} — Acceso")
    login_win.geometry("420x280")
    login_win.configure(bg="#0B192C")
    login_win.resizable(False, False)

    tk.Label(
        login_win,
        text=APP_TITLE,
        font=("Segoe UI", 18, "bold"),
        fg="#00D4FF",
        bg="#0B192C",
    ).pack(pady=(22, 4))

    tk.Label(
        login_win,
        text=f"Estudiante: {STUDENT_NAME}",
        font=("Segoe UI", 10),
        fg="#E2E8F0",
        bg="#0B192C",
    ).pack(pady=(0, 14))

    tk.Label(
        login_win,
        text="Contraseña de acceso:",
        font=("Segoe UI", 9),
        fg="#94A3B8",
        bg="#0B192C",
    ).pack()

    pwd_entry = tk.Entry(
        login_win, show="*", justify="center", font=("Segoe UI", 11), width=20
    )
    pwd_entry.pack(pady=6)
    pwd_entry.focus_set()

    def validate_password(event=None) -> None:
        if pwd_entry.get().strip() == INTEGRATOR_PASSWORD:
            login_win.withdraw()
            IntegratorMenuWindow(login_win, login_win)
        else:
            messagebox.showerror(
                "Acceso denegado", "Contraseña incorrecta.", parent=login_win
            )
            pwd_entry.delete(0, tk.END)
            pwd_entry.focus_set()

    pwd_entry.bind("<Return>", validate_password)

    login_btn = tk.Label(
        login_win,
        text="Ingresar ->",
        bg="#00D4FF",
        fg="#0B192C",
        font=("Segoe UI", 10, "bold"),
        padx=18,
        pady=7,
        cursor="hand2",
    )
    login_btn.pack(pady=12)
    login_btn.bind("<Button-1>", validate_password)

    login_win.mainloop()


if __name__ == "__main__":
    run_integrator()