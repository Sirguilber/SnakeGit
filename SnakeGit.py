import tkinter as tk
from tkinter import filedialog, messagebox
import ttkbootstrap as tb
from ttkbootstrap.widgets.scrolled import ScrolledText
from git import Repo, GitCommandError


class SnakeGitApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SnakeGit – GUI para Git")
        self.repo = None

        # Frame principal
        main_frame = tb.Frame(root, padding=10)
        main_frame.pack(fill="both", expand=True)

        # Botón abrir repo
        tb.Button(
            main_frame,
            text="📂 Abrir repositorio",
            bootstyle="primary",
            command=self.open_repo
        ).pack(pady=5)

        # Caja de status
        self.status_box = ScrolledText(main_frame, width=90, height=20)
        self.status_box.pack(pady=5)

        # Botones Git
        btn_frame = tb.Frame(main_frame)
        btn_frame.pack(pady=10)

        tb.Button(btn_frame, text="🔍 Git Status", bootstyle="info-outline",
                  command=self.git_status).grid(row=0, column=0, padx=5)
        tb.Button(btn_frame, text="➕ Git Add .", bootstyle="success-outline",
                  command=self.git_add).grid(row=0, column=1, padx=5)
        tb.Button(btn_frame, text="⬇️ Git Pull", bootstyle="warning-outline",
                  command=self.git_pull).grid(row=0, column=2, padx=5)
        tb.Button(btn_frame, text="⬆️ Git Push", bootstyle="danger-outline",
                  command=self.git_push).grid(row=0, column=3, padx=5)

        # Commit box
        tb.Label(main_frame, text="Mensaje del commit:").pack()
        self.commit_msg = tb.Entry(main_frame, width=60)
        self.commit_msg.pack(pady=5)

        tb.Button(
            main_frame,
            text="📝 Git Commit",
            bootstyle="success",
            command=self.git_commit
        ).pack(pady=5)

    # ------------ Funciones Git ------------ #

    def open_repo(self):
        path = filedialog.askdirectory()
        try:
            self.repo = Repo(path)
            messagebox.showinfo("OK", f"Repositorio cargado:\n{path}")
        except Exception:
            messagebox.showerror("Error", "No es un repositorio Git válido.")

    def git_status(self):
        if not self.repo:
            return self.no_repo()
        self.status_box.delete("1.0", tk.END)
        self.status_box.insert(tk.END, self.repo.git.status())

    def git_add(self):
        if not self.repo:
            return self.no_repo()
        self.repo.git.add(".")
        messagebox.showinfo("OK", "Cambios agregados al stage.")

    def git_commit(self):
        if not self.repo:
            return self.no_repo()

        msg = self.commit_msg.get().strip()
        if not msg:
            return messagebox.showwarning("Advertencia", "El mensaje no puede estar vacío.")

        # Detectar si hay cambios (staged or unstaged)
        changed = self.repo.index.diff(None)
        staged = self.repo.index.diff("HEAD")

        if not changed and not staged:
            return messagebox.showinfo("Sin cambios", "No hay cambios para commitear.")

        try:
            self.repo.git.commit("-m", msg)
            messagebox.showinfo("OK", "Commit creado correctamente.")

        except GitCommandError as e:
            error_msg = str(e).lower()

            # Caso 1: commit sin add
            if "nothing added to commit" in error_msg:
                return messagebox.showinfo(
                    "Nada para commitear",
                    "No hay archivos agregados al área de staging.\n"
                    "Hacé clic en 'Git Add .' antes de commitear."
                )

            # Caso 2: commit vacío
            if "nothing to commit" in error_msg:
                return messagebox.showinfo("Sin cambios", "No hay cambios para commitear.")

            # Otros errores reales
            return messagebox.showerror("Error", f"Error al hacer commit:\n{e}")

    def git_pull(self):
        if not self.repo:
            return self.no_repo()
        try:
            self.repo.remotes.origin.pull()
            messagebox.showinfo("OK", "Pull completado.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al hacer pull:\n{e}")

    def git_push(self):
        if not self.repo:
            return self.no_repo()
        try:
            self.repo.remotes.origin.push()
            messagebox.showinfo("OK", "Push completado.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al hacer push:\n{e}")

    def no_repo(self):
        messagebox.showerror("Error", "Debes abrir primero un repositorio Git.")


# ------------ Inicio del programa ------------ #

if __name__ == "__main__":
    root = tb.Window(themename="darkly")
    app = SnakeGitApp(root)
    root.mainloop()
