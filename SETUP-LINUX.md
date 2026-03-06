# Stockpiler en Linux (Pop!_OS / Ubuntu)

## 1. Dependencias del sistema

Instala Tkinter (obligatorio para la interfaz):

```bash
sudo apt-get update
sudo apt-get install -y python3-tk
```

## 2. Entorno virtual y dependencias Python

Desde la carpeta del proyecto:

```bash
cd /home/klap/Documentos/fox/stockpiler/Stockpiler
python3 -m venv .venv
source .venv/bin/activate
pip install setuptools wheel
pip install -r requirements-linux.txt
```

> `requirements-linux.txt` es una variante sin `pywin32` (solo Windows) y con versiones compatibles con Python 3.12. Incluye `mss` para captura de pantalla en Linux (PIL ImageGrab suele fallar en Wayland/X11).

## 3. Captura de pantalla en Wayland (Learning mode / F3)

En **Wayland** (Pop!_OS con GNOME):

- **grim** no funciona en GNOME (solo en Sway/Hyprland). Stockpiler usa entonces el **portal de escritorio** (D-Bus).
- Necesitas los paquetes para el portal (suelen estar en Pop/Ubuntu):

```bash
sudo apt install python3-gi python3-dbus
```

- La **primera vez** que captures (F3) puede aparecer un aviso del sistema pidiendo permiso de captura de pantalla; acéptalo. Después no debería volver a salir.
- Si falta `python3-gi` o `python3-dbus`, el mensaje de error te lo indicará.

**Alternativa:** Iniciar sesión con **“GNOME on Xorg”** (rueda en la pantalla de login): en X11 la captura usa `mss` y no hace falta el portal.

## 4. Ejecutar la app

**Si usas Bash/Zsh:**
```bash
source .venv/bin/activate
python3 Stockpiler.py
```

**Si usas Fish:**
```fish
source .venv/bin/activate.fish
python3 Stockpiler.py
```

**Sin activar el venv** (cualquier shell):
```bash
.venv/bin/python3 Stockpiler.py
```

## 5. (Opcional) Compilar con Nuitka

```bash
pip install nuitka
./build.sh
```

El ejecutable quedará en `Stockpiler.dist/Stockpiler`.
