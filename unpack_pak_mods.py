#!/usr/bin/env python3
"""
Extrae los .pak de los mods de Foxhole (Unreal Engine 4) para poder ver/usan las texturas.

Uso:
  python3 unpack_pak_mods.py [carpeta_con_paks]

  Si no pasas carpeta, busca "mods" al lado del script o en ../mods (p.ej. Stockpiler.1.6.3/mods).
"""
import os
import sys
import subprocess
import urllib.request

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
U4PAK_URL = "https://raw.githubusercontent.com/panzi/u4pak/master/u4pak.py"
U4PAK_LOCAL = os.path.join(SCRIPT_DIR, "u4pak.py")


def find_mods_dir(user_path=None):
    if user_path and os.path.isdir(user_path):
        return user_path
    for candidate in [
        os.path.join(SCRIPT_DIR, "mods"),
        os.path.join(os.path.dirname(SCRIPT_DIR), "mods"),
        os.path.join(os.path.dirname(SCRIPT_DIR), "Stockpiler.1.6.3", "mods"),
    ]:
        if os.path.isdir(candidate):
            return candidate
    return None


def ensure_u4pak():
    if os.path.isfile(U4PAK_LOCAL):
        return U4PAK_LOCAL
    print("Descargando u4pak.py desde GitHub...")
    try:
        urllib.request.urlretrieve(U4PAK_URL, U4PAK_LOCAL)
    except Exception as e:
        print("No se pudo descargar u4pak:", e)
        print("Clona manualmente: git clone https://github.com/panzi/u4pak.git")
        sys.exit(1)
    return U4PAK_LOCAL


def main():
    mods_dir = find_mods_dir(sys.argv[1] if len(sys.argv) > 1 else None)
    if not mods_dir:
        print("No se encontró carpeta 'mods' con .pak. Pásala como argumento:")
        print("  python3 unpack_pak_mods.py /ruta/a/mods")
        sys.exit(1)

    paks = [f for f in os.listdir(mods_dir) if f.endswith(".pak")]
    if not paks:
        print("No hay archivos .pak en", mods_dir)
        sys.exit(1)

    u4pak = ensure_u4pak()
    print("Usando u4pak:", u4pak)
    print("Mods encontrados:", len(paks))

    for pak_name in sorted(paks):
        pak_path = os.path.join(mods_dir, pak_name)
        # Nombre de carpeta de salida: War-WindowsNoEditor_UI_Label_Items_v7.1.pak -> Items_extracted
        base = pak_name.replace("War-WindowsNoEditor_UI_Label_", "").replace(".pak", "")
        out_dir = os.path.join(mods_dir, base + "_extracted")
        os.makedirs(out_dir, exist_ok=True)
        print("\n---", pak_name, "->", out_dir)
        # Listar primero
        try:
            subprocess.run(
                [sys.executable, u4pak, "list", pak_path],
                cwd=mods_dir,
                check=False,
                timeout=30,
            )
        except subprocess.TimeoutExpired:
            print("  (list timeout)")
        # Extraer (u4pak usa -C para el directorio de salida)
        try:
            subprocess.run(
                [sys.executable, u4pak, "unpack", pak_path, "-C", out_dir],
                cwd=mods_dir,
                check=True,
                timeout=120,
            )
            print("  Extraído en", out_dir)
        except subprocess.CalledProcessError as e:
            print("  Error al extraer:", e)
        except subprocess.TimeoutExpired:
            print("  Timeout al extraer")
        except FileNotFoundError:
            print("  No se encontró python o u4pak")

    print("\nListo. Revisa las carpetas *_extracted. Si solo hay .uasset/.uexp, necesitas otra herramienta para exportar a PNG (ver PAK-MODS.md).")


if __name__ == "__main__":
    main()
