#!/usr/bin/env python3
"""
Ingesta de iconos para CheckImages/Modded sin pasar uno a uno por Learning Mode.

Uso:
  1) Desde una carpeta con PNGs ya nombrados por ID de ítem:
     python3 import_modded_icons.py --folder /ruta/a/mis_iconos

     En esa carpeta los archivos deben llamarse:
       <número>.png   → ítem suelto (ej. 86.png = Shirts)
       <número>C.png  → crate (ej. 86C.png = crate de Shirts)
     El número es la primera columna de ItemNumbering.csv (#).

  2) Desde un CSV que mapea archivo → ID:
     python3 import_modded_icons.py --csv icon_mapping.csv

     Formato CSV (con cabecera): item_id,path   o   path,item_id
     Para crates usa item_id con sufijo C, ej. 86C en el CSV → 86C.png

  3) Copiar todo Default → Modded (luego reemplazas solo los que cambia tu mod):
     python3 import_modded_icons.py --copy-default
"""
import os
import sys
import csv
import argparse
import shutil

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MODDED_DIR = os.path.join(SCRIPT_DIR, "CheckImages", "Modded")
DEFAULT_DIR = os.path.join(SCRIPT_DIR, "CheckImages", "Default")


def ensure_modded():
    os.makedirs(MODDED_DIR, exist_ok=True)


def copy_one(src_path: str, dest_name: str) -> bool:
    """Copia src_path -> CheckImages/Modded/dest_name. dest_name debe ser como 86.png o 86C.png."""
    if not os.path.isfile(src_path):
        print("  [SKIP] no existe:", src_path)
        return False
    dest = os.path.join(MODDED_DIR, dest_name)
    shutil.copy2(src_path, dest)
    print("  [OK]", dest_name, "<--", src_path)
    return True


def import_from_folder(folder: str):
    """Copia desde una carpeta archivos nombrados 123.png o 456C.png."""
    ensure_modded()
    folder = os.path.abspath(folder)
    if not os.path.isdir(folder):
        print("No es una carpeta:", folder)
        sys.exit(1)
    count = 0
    for name in os.listdir(folder):
        if not name.lower().endswith(".png"):
            continue
        base = name[:-4]
        if base.endswith("C") and base[:-1].isdigit():
            dest_name = base + ".png"  # 86C -> 86C.png
        elif base.isdigit():
            dest_name = base + ".png"
        else:
            continue
        if copy_one(os.path.join(folder, name), dest_name):
            count += 1
    print("Importados:", count, "iconos en CheckImages/Modded/")


def import_from_csv(csv_path: str):
    """CSV con cabecera: item_id,path  o  path,item_id. item_id puede ser 86 o 86C."""
    ensure_modded()
    csv_path = os.path.abspath(csv_path)
    if not os.path.isfile(csv_path):
        print("No existe el CSV:", csv_path)
        sys.exit(1)
    count = 0
    with open(csv_path, "r", encoding="utf-8") as f:
        r = csv.reader(f)
        header = next(r, None)
        if not header:
            print("CSV vacío o sin cabecera.")
            sys.exit(1)
        header = [h.strip().lower() for h in header]
        if "item_id" in header and "path" in header:
            idx_id = header.index("item_id")
            idx_path = header.index("path")
        elif "path" in header and "item_id" in header:
            idx_path = header.index("path")
            idx_id = header.index("item_id")
        else:
            print("El CSV debe tener columnas 'item_id' y 'path'. Cabecera actual:", header)
            sys.exit(1)
        for row in r:
            if len(row) <= max(idx_id, idx_path):
                continue
            item_id = str(row[idx_id]).strip()
            path = str(row[idx_path]).strip()
            if not item_id or not path:
                continue
            if not item_id.endswith(".png"):
                item_id = item_id + ".png"
            if copy_one(path, item_id):
                count += 1
    print("Importados:", count, "iconos desde CSV.")


def copy_default_to_modded():
    """Copia todo Default → Modded. Útil para luego reemplazar solo los que cambia tu mod."""
    if not os.path.isdir(DEFAULT_DIR):
        print("No existe CheckImages/Default/")
        sys.exit(1)
    ensure_modded()
    count = 0
    for name in os.listdir(DEFAULT_DIR):
        if not name.lower().endswith(".png"):
            continue
        src = os.path.join(DEFAULT_DIR, name)
        dst = os.path.join(MODDED_DIR, name)
        shutil.copy2(src, dst)
        count += 1
        print("  [OK]", name)
    print("Copiados", count, "iconos de Default a Modded.")


def main():
    ap = argparse.ArgumentParser(description="Importar iconos a CheckImages/Modded")
    ap.add_argument("--folder", "-f", help="Carpeta con PNGs nombrados 86.png, 86C.png, etc.")
    ap.add_argument("--csv", "-c", help="CSV con columnas item_id, path")
    ap.add_argument("--copy-default", action="store_true", help="Copiar Default → Modded")
    args = ap.parse_args()
    if args.copy_default:
        copy_default_to_modded()
    elif args.folder:
        import_from_folder(args.folder)
    elif args.csv:
        import_from_csv(args.csv)
    else:
        print(__doc__)
        ap.print_help()
        sys.exit(0)


if __name__ == "__main__":
    main()
