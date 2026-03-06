# Iconos modded: formas de ingesta

Stockpiler usa **CheckImages/Modded/** para los iconos cuando tienes "Modded" seleccionado. Cada archivo debe llamarse por el **número de ítem** de `ItemNumbering.csv` (primera columna):

- `86.png` = ítem suelto (ej. Shirts)
- `86C.png` = crate de ese ítem

## Opciones (de más automática a más manual)

### 1. Carpeta con PNGs ya nombrados (recomendado si el mod te da imágenes)

Si tienes (o generas) una carpeta con archivos `1.png`, `2.png`, `86C.png`, etc.:

```bash
python3 import_modded_icons.py --folder /ruta/a/carpeta/con/iconos
```

Se copian a `CheckImages/Modded/` solo los que tengan nombre válido. No hace falta CSV.

### 2. CSV de mapeo

Si tus archivos tienen otros nombres y quieres mapearlos por hoja:

Crea `icon_mapping.csv` con cabecera:

```csv
item_id,path
86,/home/klap/descargas/mod/shirt.png
86C,/home/klap/descargas/mod/shirt_crate.png
```

Luego:

```bash
python3 import_modded_icons.py --csv icon_mapping.csv
```

### 3. Partir de Default y tocar solo lo que cambia el mod

Muchos mods solo cambian unos pocos iconos. Puedes copiar todo el set vanilla y luego reemplazar:

```bash
python3 import_modded_icons.py --copy-default
```

Después sustituye a mano (o con otro script) en `CheckImages/Modded/` solo los PNG que tu mod cambie.

### 4. Learning Mode (ya lo usas)

Seguir usando F3 + Learning Mode y elegir cada icono cuando salga el popup. Va bien para los pocos que falten después de una ingesta por carpeta o CSV.

---

## Cómo sacar los números de ítem

- Abre `ItemNumbering.csv`: la **primera columna** es el número (0, 1, 2, … 86, …).
- La columna "Name" te dice el ítem (ej. 86 = Shirts). Para crates se usa el mismo número + sufijo **C** en el nombre del archivo: `86C.png`.

Si tu mod viene con nombres de archivo tipo `shirts.png`, haz un CSV con una línea por ítem (item_id = 86, path = .../shirts.png) y usa la opción 2.

---

## Compartir el “entrenamiento” con el equipo (mod de iconos + mod de mapa)

Si tus compañeros ya entrenaron Stockpiler con el mismo mod de mapa e iconos, te pueden pasar estos archivos/carpetas para no tener que entrenar tú:

| Qué te pasan | Dónde va en tu proyecto | Para qué sirve |
|--------------|-------------------------|----------------|
| **Carpeta `CheckImages/Modded/`** (toda) | `CheckImages/Modded/` | Iconos del mod (ítems y crates). Es el “entrenamiento” de iconos. |
| **Carpeta `CheckImages/`** (solo los .png de la raíz que hayan cambiado) | `CheckImages/` | Si usan **mod de mapa**: imágenes de referencia para reconocer Seaport, Storage Depot, Tab, etc. Archivos: `Seaport.png`, `StorageDepot.png`, `Outpost.png`, `TownBase.png`, `RelicBase.png`, `BunkerBase.png`, `Encampment.png`, `SafeHouse.png`, `Tab.png`, `StateOf.png`, `NumBox.png`, `num0.png` … `num9.png`, `numK.png`. Si no tocaron el mapa, no hace falta. |
| **`ItemNumbering.csv`** (solo si lo editaron) | Raíz del proyecto | Solo si el mod añade ítems nuevos y ellos los mapearon en el CSV. |
| **`Filter.csv`** (opcional) | Raíz del proyecto | Mismas preferencias de filtro que el equipo. |

**Resumen rápido:**  
- **Solo mod de iconos:** que te pasen la carpeta **`CheckImages/Modded/`** completa.  
- **Mod de mapa + iconos:** que te pasen **`CheckImages/Modded/`** y, si reemplazaron imágenes del mapa, también los PNG de la raíz de **`CheckImages/`** que hayan cambiado (o toda la carpeta `CheckImages`).

No hace falta que te pasen `Config.txt` (es personal: hotkeys, bot Discord, etc.) ni la carpeta `Stockpiles/` (nombres de stockpiles de cada uno).
