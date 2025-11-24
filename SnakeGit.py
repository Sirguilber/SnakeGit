import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText
from git import Repo, GitCommandError

class SnakeGitApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SnakeGit - Interfaz Moderna")
        self.repo = None

        # Tema inicial
        self.current_theme = "darkly"
        self.style = tb.Style(self.current_theme)

        # Frame principal
        main_frame = tb.Frame(root, padding=20)
        main_frame.pack(fill="both", expand=True)

        # Título
        tb.Label(
            main_frame,
            text="SnakeGit",
            font=("Segoe UI", 24, "bold")
        ).pack(pady=10)

        # Botón abrir repo
        tb.Button(
            main_frame,
            text="Abrir repositorio",
            bootstyle="primary",
            command=self.open_repo
        ).pack(pady=10)

        # Área ScrolledText
        self.status_box = ScrolledText(
            main_frame,
            width=90,
            height=20,
            background=self.style.colors.bg,
            foreground=self.style.colors.fg,
            insertbackground=self.style.colors.fg
        )
        self.status_box.pack(pady=10)

        # Frame botones git
        btn_frame = tb.Frame(main_frame)
        btn_frame.pack(pady=10)

        tb.Button(btn_frame, text="Status", bootstyle="info", command=self.git_status).grid(row=0, column=0, padx=5)
        tb.Button(btn_frame, text="Add .", bootstyle="secondary", command=self.git_add).grid(row=0, column=1, padx=5)
        tb.Button(btn_frame, text="Pull", bootstyle="warning", command=self.git_pull).grid(row=0, column=2, padx=5)
        tb.Button(btn_frame, text="Push", bootstyle="success", command=self.git_push).grid(row=0, column=3, padx=5)

        # Mensaje commit
        tb.Label(main_frame, text="Mensaje de commit:").pack()
        self.commit_entry = tb.Entry(main_frame, width=50)
        self.commit_entry.pack(pady=5)

        tb.Button(
            main_frame,
            text="Commit",
            bootstyle="danger",
            command=self.git_commit
        ).pack(pady=10)

        # Cambiar tema
        tb.Button(
            main_frame,
            text="Cambiar tema Claro/Oscuro",
            bootstyle="secondary",
            command=self.toggle_theme
        ).pack(pady=10)

    # ---------------- FUNCIONES -------------------

    def toggle_theme(self):
        self.current_theme = "flatly" if self.current_theme == "darkly" else "darkly"
        self.style.theme_use(self.current_theme)

        # Actualizar colores de ScrolledText
        self.status_box.config(
            background=self.style.colors.bg,
            foreground=self.style.colors.fg,
            insertbackground=self.style.colors.fg
        )

    def open_repo(self):
        path = filedialog.askdirectory()
        try:
            self.repo = Repo(path)
            messagebox.showinfo("Éxito", f"Repositorio cargado:\n{path}")
            self.status_box.insert("end", f"[OK] Repositorio abierto: {path}\n")
        except Exception:
            messagebox.showerror("Error", "No es un repositorio Git válido.")

    def git_status(self):
        if not self.repo:
            return self.no_repo()
        status = self.repo.git.status()
        self.status_box.insert("end", f"\n>>> git status\n{status}\n")

    def git_add(self):
        if not self.repo:
            return self.no_repo()
        self.repo.git.add(".")
        self.status_box.insert("end", "\n>>> git add .\nCambios agregados.\n")

    def git_commit(self):
        if not self.repo:
            return self.no_repo()
        msg = self.commit_entry.get()
        if not msg:
            return messagebox.showwarning("Advertencia", "El mensaje está vacío.")
        
        try:
            self.repo.git.commit("-m", msg)
            self.status_box.insert("end", "\n>>> git commit\nCommit creado.\n")
        except GitCommandError as e:
            messagebox.showerror("Error", str(e))

    def git_pull(self):
        if not self.repo:
            return self.no_repo()
        try:
            result = self.repo.remotes.origin.pull()
            self.status_box.insert("end", f"\n>>> git pull\n{result}\n")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def git_push(self):
        if not self.repo:
            return self.no_repo()
        try:
            result = self.repo.remotes.origin.push()
            self.status_box.insert("end", f"\n>>> git push\n{result}\n")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def no_repo(self):
        messagebox.showerror("Error", "No se ha abierto ningún repositorio.")

# ---------------- EJECUCIÓN -------------------

if __name__ == "__main__":
    root = tb.Window(themename="darkly")
    app = SnakeGitApp(root)
    root.mainloop()