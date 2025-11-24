# SnakeGit — Versión corregida

Esta versión soluciona problemas y elimina advertencias relacionadas con ttkbootstrap y el sistema de temas.

---

## 🟢 Cambios realizados en esta versión

### ✔ 1. Corrección del sistema de temas
Antes el script hacía:
- `tb.Theme("darkly")` → ❌ Esto no existe en ttkbootstrap

Ahora usa correctamente:
- `root = tb.Window(themename="darkly")` → ✔ Tema oscuro funcional

---

### ✔ 2. Se corrigió el import deprecated
Antes:
- `from ttkbootstrap.scrolled import ScrolledText` → ⚠ Deprecation Warning

Ahora:
- `from ttkbootstrap.widgets.scrolled import ScrolledText` → ✔ Sin warnings

---

### ✔ 3. Limpieza general del código
- Se eliminó código innecesario
- Se simplificó la creación del tema
- Se mantuvo el estilo moderno y oscuro

---

## 🚀 Funcionalidades principales
- Abrir repositorio
- Git status
- Git add
- Git commit (con detección de commits vacíos)
- Git pull
- Git push
- Interfaz moderna

---

## 🛠 Instalación
pip install gitpython ttkbootstrap


---

## ▶️ Ejecución


python SnakeGit.py


---

## 📄 Licencia
MIT License.