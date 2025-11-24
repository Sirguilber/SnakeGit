# SnakeGit

SnakeGit es una interfaz gráfica moderna para Git, creada en Python usando Tkinter y ttkbootstrap.  
Incluye modo oscuro, botones intuitivos y manejo amigable de errores, ideal para quienes quieren usar Git sin consola.

---

## ✨ Cambios principales

### ✔ Detección de commits vacíos
Si no hay cambios para commitear, SnakeGit muestra un mensaje y evita errores de GitPython.

### ✔ Interfaz mejorada
Se añadió:
- Modo oscuro
- Botones estilizados con íconos
- ScrolledText moderno
- Mensajes de error más claros

### ✔ Código completamente reescrito para ser más limpio y mantenible

---

## 🚀 Funcionalidades

- Abrir repositorio Git
- Ver estado (`git status`)
- Agregar cambios (`git add .`)
- Commit con mensaje
- Pull y Push a origin
- Interfaz visual con ttkbootstrap

---

## 🛠 Requisitos

Instala dependencias:

```bash
pip install gitpython ttkbootstrap