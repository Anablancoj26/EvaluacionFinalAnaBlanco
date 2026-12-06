from __future__ import annotations

import tkinter as tk
from tkinter import messagebox

from bst_core import BinarySearchTree, TreeNode

ACCESS_PASSWORD = "UNAD"
APP_NAME = "Fase4AnaBlanco"
STUDENT_NAME = "Ana Isabel Blanco Jaramillo"
COURSE_INFO = "Data Structures · 301305"
PROJECT_DATE = "December 05, 2026"


class BSTExplorerView(tk.Frame):
    """Main graphical interface for Binary Search Tree exploration (max 4 levels)."""

    def __init__(self, master: tk.Misc, on_exit=None):
        super().__init__(master, bg="#0B192C")
        self.master = master
        self.on_exit = on_exit
        self.bst = BinarySearchTree()
        self.found_node: int | None = None
        self.search_path: set[int] = set()

        self.pack(fill="both", expand=True)
        self._build_ui()
        self._refresh_all()

    def _make_btn(
        self,
        parent: tk.Misc,
        text: str,
        command,
        bg_color: str,
        fg_color: str = "white",
        pady: int = 7,
        padx: int = 10,
    ) -> tk.Label:
        """Creates a high-contrast button widget compatible with macOS."""
        btn = tk.Label(
            parent,
            text=text,
            bg=bg_color,
            fg=fg_color,
            font=("Segoe UI", 9, "bold"),
            padx=padx,
            pady=pady,
            cursor="hand2",
        )
        btn.bind("<Button-1>", lambda _event, cb=command: cb())
        return btn

    def _build_ui(self) -> None:
        top_bar = tk.Frame(self, bg="#0F2942", padx=12, pady=8)
        top_bar.pack(fill="x")
        tk.Label(
            top_bar,
            text="BST Explorer — Binary Search Tree",
            font=("Segoe UI", 12, "bold"),
            fg="#00D4FF",
            bg="#0F2942",
        ).pack(side="left")
        tk.Label(
            top_bar,
            text=f"{STUDENT_NAME} | {COURSE_INFO}",
            font=("Segoe UI", 9),
            fg="#CBD5E1",
            bg="#0F2942",
        ).pack(side="right")

        body = tk.Frame(self, bg="#0B192C")
        body.pack(fill="both", expand=True, padx=10, pady=8)

        controls = tk.Frame(body, bg="#112240", width=210, padx=10, pady=10)
        controls.pack(side="left", fill="y", padx=(0, 10))
        controls.pack_propagate(False)

        tk.Label(
            controls,
            text="Controls",
            font=("Segoe UI", 11, "bold"),
            fg="#38BDF8",
            bg="#112240",
        ).pack(anchor="w", pady=(0, 8))

        tk.Label(
            controls,
            text="Node Value (integer):",
            font=("Segoe UI", 9),
            fg="#E2E8F0",
            bg="#112240",
        ).pack(anchor="w")

        self.value_entry = tk.Entry(
            controls,
            font=("Segoe UI", 10),
            bg="#1E293B",
            fg="white",
            insertbackground="white",
        )
        self.value_entry.pack(fill="x", pady=(4, 10))
        self.value_entry.bind("<Return>", lambda _: self.add_node())

        self._make_btn(
            controls, "+ Add Node", self.add_node, "#0284C7", "#FFFFFF"
        ).pack(fill="x", pady=3)

        self._make_btn(
            controls, "Search Node", self.search_node, "#059669", "#FFFFFF"
        ).pack(fill="x", pady=3)

        self._make_btn(
            controls, "Clear Tree", self.clear_tree, "#D97706", "#FFFFFF"
        ).pack(fill="x", pady=3)

        self._make_btn(
            controls, "Exit", self.exit_app, "#DC2626", "#FFFFFF"
        ).pack(fill="x", pady=(3, 14))

        tk.Label(
            controls,
            text="Tree Statistics",
            font=("Segoe UI", 10, "bold"),
            fg="#38BDF8",
            bg="#112240",
        ).pack(anchor="w")

        self.stats_label = tk.Label(
            controls,
            text="Nodes: 0\nHeight: 0\nRoot: -",
            font=("Consolas", 9),
            fg="#CBD5E1",
            bg="#112240",
            justify="left",
        )
        self.stats_label.pack(anchor="w", pady=(4, 12))

        tk.Label(
            controls,
            text="Legend",
            font=("Segoe UI", 10, "bold"),
            fg="#38BDF8",
            bg="#112240",
        ).pack(anchor="w")
        tk.Label(
            controls,
            text="● Regular node\n● Found node\n● Search path\n● Traversal node",
            font=("Segoe UI", 9),
            fg="#CBD5E1",
            bg="#112240",
            justify="left",
        ).pack(anchor="w", pady=4)

        right_area = tk.Frame(body, bg="#0B192C")
        right_area.pack(side="right", fill="both", expand=True)

        tree_frame = tk.LabelFrame(
            right_area,
            text="BST Tree (max 4 levels)",
            bg="#091322",
            fg="#94A3B8",
            font=("Segoe UI", 9, "bold"),
        )
        tree_frame.pack(fill="both", expand=True, pady=(0, 8))

        self.tree_canvas = tk.Canvas(tree_frame, bg="#091322", highlightthickness=0)
        self.tree_canvas.pack(fill="both", expand=True)
        self.tree_canvas.bind("<Configure>", lambda _: self.draw_tree())

        traversals_row = tk.Frame(right_area, bg="#0B192C")
        traversals_row.pack(fill="x")

        self.preorder_canvas = self._create_traversal_panel(
            traversals_row, "Pre-order", side="left", padx=(0, 6)
        )
        self.inorder_canvas = self._create_traversal_panel(
            traversals_row, "In-order", side="left", padx=(0, 6)
        )
        self.postorder_canvas = self._create_traversal_panel(
            traversals_row, "Post-order", side="left", padx=(0, 0)
        )

        self.status_var = tk.StringVar(value="Ready.")
        tk.Label(
            self,
            textvariable=self.status_var,
            font=("Segoe UI", 9),
            fg="#94A3B8",
            bg="#0F2942",
            anchor="w",
            padx=10,
            pady=4,
        ).pack(fill="x")

    def _create_traversal_panel(
        self, parent: tk.Misc, title: str, side: str, padx
    ) -> tk.Canvas:
        frame = tk.LabelFrame(
            parent,
            text=title,
            bg="#091322",
            fg="#94A3B8",
            font=("Segoe UI", 9, "bold"),
        )
        frame.pack(side=side, fill="both", expand=True, padx=padx)
        canvas = tk.Canvas(frame, bg="#091322", height=64, highlightthickness=0)
        canvas.pack(fill="both", expand=True)
        return canvas

    def _read_integer(self) -> int | None:
        raw = self.value_entry.get().strip()
        if not raw:
            messagebox.showwarning(
                "Invalid Input", "Please enter an integer node value."
            )
            self.value_entry.focus_set()
            return None
        try:
            return int(raw)
        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                f"'{raw}' is not a valid integer.\nOnly whole numbers are accepted (e.g. 10, -5, 42).",
            )
            self.value_entry.delete(0, tk.END)
            self.value_entry.focus_set()
            return None

    def add_node(self) -> None:
        value = self._read_integer()
        if value is None:
            return
        ok, message = self.bst.insert(value)
        if not ok:
            messagebox.showerror("Maximum Depth / Insert Error", message)
            self.status_var.set(message)
            return

        self.found_node = None
        self.search_path.clear()
        self.value_entry.delete(0, tk.END)
        self.value_entry.focus_set()
        self.status_var.set(message)
        self._refresh_all()

    def search_node(self) -> None:
        value = self._read_integer()
        if value is None:
            return
        found, path = self.bst.search(value)
        self.search_path = set(path)
        self.found_node = value if found else None
        self.draw_tree()

        path_str = " -> ".join(str(v) for v in path) if path else "none"
        if found:
            msg = f"Node {value} was found in the tree. Search path: {path_str}"
            self.status_var.set(msg)
            messagebox.showinfo("Node Found", msg)
        else:
            msg = f"Node {value} does not exist in the tree. Searched path: {path_str}"
            self.status_var.set(msg)
            messagebox.showwarning("Node Not Found", msg)

    def clear_tree(self) -> None:
        self.bst.clear()
        self.found_node = None
        self.search_path.clear()
        self.status_var.set("Tree cleared successfully.")
        self._refresh_all()

    def exit_app(self) -> None:
        if messagebox.askyesno(
            "Confirm Exit", "Do you want to close the application?"
        ):
            if callable(self.on_exit):
                self.on_exit()
            else:
                self.master.destroy()

    def _refresh_all(self) -> None:
        root_val = str(self.bst.root.value) if self.bst.root else "-"
        self.stats_label.config(
            text=f"Nodes: {self.bst.count_nodes()}\nHeight: {self.bst.height()}\nRoot: {root_val}"
        )
        self.draw_tree()
        self._draw_traversal(
            self.preorder_canvas, self.bst.preorder(), "No pre-order data"
        )
        self._draw_traversal(
            self.inorder_canvas, self.bst.inorder(), "No in-order data"
        )
        self._draw_traversal(
            self.postorder_canvas, self.bst.postorder(), "No post-order data"
        )

    def draw_tree(self) -> None:
        self.tree_canvas.delete("all")
        w = max(self.tree_canvas.winfo_width(), 500)
        h = max(self.tree_canvas.winfo_height(), 220)

        if self.bst.root is None:
            self.tree_canvas.create_text(
                w // 2,
                h // 2,
                text="Empty tree",
                fill="#64748B",
                font=("Segoe UI", 10),
            )
            return

        self._draw_node(self.bst.root, x=w // 2, y=38, dx=w // 4)

    def _draw_node(self, node: TreeNode, x: int, y: int, dx: int) -> None:
        radius = 18
        dy = 58
        next_dx = max(dx // 2, 24)

        if node.left is not None:
            lx, ly = x - dx, y + dy
            self.tree_canvas.create_line(x, y, lx, ly, fill="#38BDF8", width=2)
            self._draw_node(node.left, lx, ly, next_dx)

        if node.right is not None:
            rx, ry = x + dx, y + dy
            self.tree_canvas.create_line(x, y, rx, ry, fill="#38BDF8", width=2)
            self._draw_node(node.right, rx, ry, next_dx)

        if node.value == self.found_node:
            fill = "#10B981"
            fg = "#06281E"
        elif node.value in self.search_path:
            fill = "#F59E0B"
            fg = "#1E1B18"
        else:
            fill = "#0EA5E9"
            fg = "white"

        self.tree_canvas.create_oval(
            x - radius,
            y - radius,
            x + radius,
            y + radius,
            fill=fill,
            outline="#E0F2FE",
            width=1.5,
        )
        self.tree_canvas.create_text(
            x, y, text=str(node.value), fill=fg, font=("Segoe UI", 9, "bold")
        )

    def _draw_traversal(
        self, canvas: tk.Canvas, values: list[int], empty_text: str
    ) -> None:
        canvas.delete("all")
        canvas.update_idletasks()
        w = max(canvas.winfo_width(), 180)
        h = max(canvas.winfo_height(), 56)

        if not values:
            canvas.create_text(
                w // 2, h // 2, text=empty_text, fill="#64748B", font=("Segoe UI", 8)
            )
            return

        step = 26
        total_width = len(values) * step
        start_x = max(16, (w - total_width) // 2 + 12)
        cy = h // 2

        for idx, val in enumerate(values):
            cx = start_x + idx * step
            canvas.create_oval(
                cx - 10,
                cy - 10,
                cx + 10,
                cy + 10,
                fill="#F59E0B",
                outline="#FEF3C7",
            )
            canvas.create_text(
                cx, cy, text=str(val), fill="#0F172A", font=("Segoe UI", 7, "bold")
            )


def open_phase4_direct(parent: tk.Toplevel | tk.Tk) -> BSTExplorerView:
    """Direct entry point without password prompt (used by Fase 5 - Evaluación final)."""
    parent.title(f"{APP_NAME} — BST Explorer")
    parent.geometry("980x640")
    return BSTExplorerView(parent, on_exit=parent.destroy)


def run_standalone_with_login() -> None:
    """Standalone execution with masked generic password 'UNAD' as required by Annex 3."""
    login_win = tk.Tk()
    login_win.title(f"{APP_NAME} — Login")
    login_win.geometry("400x340")
    login_win.configure(bg="#0B192C")
    login_win.resizable(False, False)

    tk.Label(
        login_win,
        text="BST Explorer",
        font=("Segoe UI", 16, "bold"),
        fg="#00D4FF",
        bg="#0B192C",
    ).pack(pady=(14, 2))
    tk.Label(
        login_win,
        text="Binary Search Tree — Phase 4",
        font=("Segoe UI", 9),
        fg="#94A3B8",
        bg="#0B192C",
    ).pack()

    info_box = tk.Frame(login_win, bg="#112240", padx=12, pady=8)
    info_box.pack(fill="x", padx=24, pady=12)
    tk.Label(
        info_box,
        text=(
            f"Application: {APP_NAME}\n"
            f"Student:     {STUDENT_NAME}\n"
            f"Course:      {COURSE_INFO}\n"
            f"Date:        {PROJECT_DATE}"
        ),
        font=("Consolas", 9),
        fg="#E2E8F0",
        bg="#112240",
        justify="left",
    ).pack(anchor="w")

    tk.Label(
        login_win,
        text="Enter Password",
        font=("Segoe UI", 9),
        fg="#CBD5E1",
        bg="#0B192C",
    ).pack()

    pwd_entry = tk.Entry(
        login_win, show="*", justify="center", font=("Segoe UI", 10), width=22
    )
    pwd_entry.pack(pady=4)
    pwd_entry.focus_set()

    tk.Label(
        login_win,
        text="Password is masked (---)",
        font=("Segoe UI", 8),
        fg="#64748B",
        bg="#0B192C",
    ).pack()

    def verify_password(event=None) -> None:
        entered = pwd_entry.get().strip()
        if entered == ACCESS_PASSWORD:
            login_win.withdraw()
            main_win = tk.Toplevel(login_win)
            main_win.protocol("WM_DELETE_WINDOW", login_win.destroy)
            open_phase4_direct(main_win)
        else:
            messagebox.showerror(
                "Access Denied", "Invalid password. Please try again."
            )
            pwd_entry.delete(0, tk.END)
            pwd_entry.focus_set()

    pwd_entry.bind("<Return>", verify_password)

    login_btn = tk.Label(
        login_win,
        text="Access BST Explorer ->",
        bg="#00D4FF",
        fg="#0B192C",
        font=("Segoe UI", 9, "bold"),
        padx=14,
        pady=6,
        cursor="hand2",
    )
    login_btn.pack(pady=12)
    login_btn.bind("<Button-1>", verify_password)

    login_win.mainloop()


if __name__ == "__main__":
    run_standalone_with_login()