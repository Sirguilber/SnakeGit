import tkinter as tk
from tkinter import filedialog, messagebox
from git import Repo, GitCommandError

class GitGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("SnakeGit - Git GUI en Python")
        
        self.repo = None

        tk.Button(root, text="Abrir repositorio", command=self.open_repo).pack(pady=5)

        self.status_text = tk.Text(root, width=80, height=20)
        self.status_text.pack()

        tk.Button(root, text="Git Status", command=self.git_status).pack(pady=5)
        tk.Button(root, text="Git Add .", command=self.git_add).pack()
        
        tk.Label(root, text="Mensaje de commit").pack()
        self.commit_msg = tk.Entry(root, width=50)
        self.commit_msg.pack(pady=5)
        tk.Button(root, text="Git Commit", command=self.git_commit).pack()

        tk.Button(root, text="Git Pull", command=self.git_pull).pack(pady=5)
        tk.Button(root, text="Git Push", command=self.git_push).pack()

    def open_repo(self):
        path = filedialog.askdirectory()
        try:
            self.repo = Repo(path)
            messagebox.showinfo("OK", f"Repositorio cargado:\n{path}")
        except Exception:
            messagebox.showerror("Error", "No es un repositorio Git.")

    def git_status(self):
        if not self.repo:
            return self.no_repo()
        self.status_text.delete("1.0", tk.END)
        self.status_text.insert(tk.END, self.repo.git.status())

    def git_add(self):
        if not self.repo:
            return self.no_repo()
        self.repo.git.add(".")
        messagebox.showinfo("OK", "Cambios agregados.")

    def git_commit(self):
        if not self.repo:
            return self.no_repo()
        msg = self.commit_msg.get()
        if not msg:
            return messagebox.showwarning("Advertencia", "El mensaje no puede estar vacío.")
        try:
            self.repo.git.commit("-m", msg)
            messagebox.showinfo("OK", "Commit creado.")
        except GitCommandError as e:
            messagebox.showerror("Error", str(e))

    def git_pull(self):
        if not self.repo:
            return self.no_repo()
        try:
            self.repo.remotes.origin.pull()
            messagebox.showinfo("OK", "Pull completado.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def git_push(self):
        if not self.repo:
            return self.no_repo()
        try:
            self.repo.remotes.origin.push()
            messagebox.showinfo("OK", "Push completado.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def no_repo(self):
        messagebox.showerror("Error", "No has abierto un repositorio.")

root = tk.Tk()
app = GitGUI(root)
root.mainloop()