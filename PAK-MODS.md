# Extraer iconos de mods .pak (Foxhole / Unreal Engine 4)

Los mods de Foxhole que cambian iconos vienen en archivos **.pak** (formato Unreal Engine 4). Para sacar las imágenes hay dos pasos: **1) abrir el .pak** y **2) si dentro hay .uasset**, convertirlos a PNG con otra herramienta.

---

## 1. Extraer el .pak (u4pak)

### Opción A: Script automático (recomendado)

En la carpeta del proyecto (donde está `Stockpiler.py`):

```bash
python3 unpack_pak_mods.py
```

Ese script descarga **u4pak** si hace falta, lista el contenido de cada `.pak` en `mods/` y los descomprime en `mods/<nombre>_extracted/` (p. ej. `Items_v7.1_extracted/War/Content/Textures/UI/ItemIcons/`). Si la primera vez las carpetas *_extracted quedaron vacías, vuelve a ejecutar el script (ya usa la opción correcta `-C`).

### Opción B: Manual con u4pak

1. Clonar u4pak (solo una vez):
   ```bash
   cd /home/klap/Documentos/fox/stockpiler
   git clone --depth 1 https://github.com/panzi/u4pak.git
   ```

2. Listar qué hay dentro de un .pak:
   ```bash
   python3 u4pak/u4pak.py list mods/War-WindowsNoEditor_UI_Label_Items_v7.1.pak
   ```

3. Extraer todo en una carpeta:
   ```bash
   mkdir -p mods/Items_extracted
   python3 u4pak/u4pak.py unpack mods/War-WindowsNoEditor_UI_Label_Items_v7.1.pak mods/Items_extracted
   ```

Repite `list`/`unpack` para los otros dos .pak (Materials, Vehicles) en carpetas distintas si quieres.

---

## 2. Qué hay dentro del .pak

Los mods de Foxhole que has extraído contienen **solo .uasset** (assets de Unreal Engine en binario), no PNG. Los nombres (p. ej. `BandagesItemIcon.uasset`, `RifleW.uasset`) no coinciden con la numeración de Stockpiler (86.png, etc.).

Opciones para tener iconos usables en Stockpiler:

- **A) Learning Mode (lo que ya usas)**  
  Dejar que Stockpiler aprenda en juego con F3 e ir identificando cada icono. No hace falta tocar los .pak.

- **B) Packs ya hechos en PNG**  
  Buscar si alguien publicó iconos de ese mod ya en PNG (p. ej. [foxhole-iconpacks](https://github.com/pogobanane/foxhole-iconpacks), Discord del mod o de Stockpiler). Si los tienen con nombre tipo `86.png`, usas `import_modded_icons.py --folder`.

- **C) Convertir .uasset → PNG**  
  Hace falta una herramienta externa:
  - **[AssetRipper](https://github.com/AssetRipper/AssetRipper)** (Windows, con GUI): abre el .uasset y exporta texturas a PNG. Luego tendrías que mapear nombre de archivo (ej. `BandagesItemIcon`) al número de ítem (86 en `ItemNumbering.csv`) y renombrar/copiar a `CheckImages/Modded/86.png`.
  - **[umodel](https://github.com/gildor2/UEViewer)** (Linux/Windows): línea de comandos para exportar assets; ver documentación para texturas.
  - No hay un script “uasset→PNG + mapeo a ItemNumbering” incluido aquí; el mapeo nombre Unreal ↔ número Stockpiler depende del mod y del juego.

---

## 3. Dónde poner los .pak

El script `unpack_pak_mods.py` busca los `.pak` en una carpeta **mods** al lado del script. Si tus .pak están en otro sitio (por ejemplo en `Stockpiler.1.6.3/mods/`), puedes:

- Copiar o enlazar esa carpeta `mods` dentro del proyecto donde está `unpack_pak_mods.py`, o  
- Pasar la ruta como argumento (si el script lo soporta).

Después de extraer, usa `ICONOS-MODDED.md` para importar los PNG a `CheckImages/Modded/`.
