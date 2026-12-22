# for Safia

Web estática: sin base de datos ni login. Las canciones viven en `songs.json`.

## Primera vez
Crea un repositorio vacío en GitHub y, desde esta carpeta:

    git init
    git add .
    git commit -m "for Safia"
    git branch -M main
    git remote add origin https://github.com/TU-USUARIO/safia-web.git
    git push -u origin main

En GitHub: Settings > Pages > Deploy from a branch > `main` / `(root)`.

## Cada cambio
1. `python3 studio.py` (en Windows: `py studio.py`).
2. Pulsa "Studio", edita y guarda. Ctrl+C para cerrar.
3. `git add .` , `git commit -m "nueva canción"` , `git push`

## Privacidad
- Todo lo publicado (letras y notas) lo puede leer cualquiera, también en el repositorio si es público.
- Los borradores se guardan en `drafts.json`, que no se sube. Solo existen en tu ordenador: haz copias con "Export backup".
- Ocultar o borrar una canción ya subida no la elimina del historial de git..
