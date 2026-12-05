# Guía UNH · Canal B: exámenes pasados resueltos y flashcards

Prototipo funcional y banco de preguntas listos para seguir desarrollándolos en **Claude Code**.

## Qué incluye

| Carpeta / archivo | Contenido |
|---|---|
| `index.html` | La app. Se abre con doble clic (no necesita servidor). |
| `web/app.js` | Lógica de la app: exámenes, puntaje, solucionario, repetir, flashcards y panel de administrador. |
| `web/storage.js` | **Capa de datos**. Hoy usa `localStorage`; aquí se conecta el backend. |
| `web/config.js` | PIN del administrador, puntaje por pregunta, escala de nota y tiempo. |
| `web/styles.css` | Estilos (pensados primero para celular). |
| `data/examenes/*.json` | **8 exámenes tipeados con clave y resolución** (399 preguntas, 386 con puntaje). |
| `data/flashcards/*.json` | 26 mazos por curso (512 tarjetas: conceptos clave y preguntas de examen). |
| `data/index.json` | Índice de exámenes. |
| `data/bundle.js` | Todo lo anterior en un solo archivo (`window.BANCO`), para abrir la app sin servidor. |
| `img/` | Figuras recortadas del PDF original (las de razonamiento y geometría). |
| `src_exams/*.py` | **Fuente editable** de cada examen (texto, alternativas, clave, solución y recortes de figura). |
| `src_flashcards/conceptos.py` | Fuente editable de las flashcards de conceptos. |
| `build.py` | Genera `data/` e `img/` a partir de las fuentes. |

### Exámenes cargados

| # | Examen | Fecha | Preguntas |
|---|---|---|---|
| 1 | Primer Examen CEPRE Ciclo Regular 2024-II | Dom 22 oct | 65 (55 con puntaje + 10 de opinión) |
| 2 | II Examen CEPRE Ciclo Regular 2024-II | Dom 26 nov | 55 |
| 3 | Examen Ordinario 2024-I | Dom 27 ago | 56 (55 + 1 de opinión) |
| 4 | Examen Ordinario 2023-II | Dom 12 mar | 55 |
| 5 | I Examen CEPRE Ciclo Intensivo 2023 | Dom 05 feb | 57 (55 + 2 de opinión) |
| 6 | Segundo Examen CEPRE Ciclo Intensivo 2023 | Dom 05 mar | 55 |
| 7 | Examen Especial 2022-I (Canal A-B) | Sáb 13 nov | 28 |
| 8 | Examen Especial 2021-II (Canal A y B) | Vie 9 abr | 28 |

> **Importante sobre las claves:** el PDF trae marcas a lápiz de un estudiante y **muchas eran incorrectas**. Cada pregunta se resolvió de nuevo; la clave del JSON es la de la resolución, no la marca. Las preguntas con `"verificar": true` (21 en total, sobre todo conteo de figuras) tienen una clave discutible y conviene confirmarlas con el solucionario oficial. La app las muestra con el aviso «Clave en revisión».

## Funciones del prototipo

- **Ingreso por nombre** (y código o DNI opcional), para distinguir a cada persona.
- **Exámenes**: una pregunta por pantalla, mapa de preguntas, cronómetro (configurable) y **sin mostrar respuestas hasta terminar**.
- **Puntaje al terminar**: nota sobre 20, correctas, incorrectas y en blanco, y resultado por curso.
- **Solucionario** completo con tu respuesta y la correcta marcadas; filtro «solo las que fallé».
- **Repetir** el examen completo o **solo las falladas**.
- **Flashcards por curso**: se voltean al tocarlas, con «Lo sé / Repasar»; las que se repasan vuelven a salir. Filtro por conceptos o preguntas de examen.
- **Administrador** (`#/admin`, PIN en `config.js`): lista de estudiantes, intentos, notas y **respuestas de cada intento**; exportar JSON o CSV e importar JSON.

## Formato de datos (para agregar más exámenes)

Cada pregunta en `data/examenes/<id>.json`:

```json
{
  "n": 3,
  "id": "cepre-2024-II-1#3",
  "curso": "Aptitud Lógico Matemática",
  "enunciado": "Juan le dice a Pedro… (admite $LaTeX$ y **negrita**)",
  "opciones": {"a": "150 kg", "b": "160 kg", "c": "140 kg", "d": "120 kg", "e": "130 kg"},
  "clave": "e",
  "solucion": "Paso a paso con $$fórmulas$$ y listas '- '",
  "puntua": true,
  "imagen": "img/cepre-2024-II-1_q01.jpg",
  "verificar": true
}
```

- `puntua: false` y `clave: null` son las preguntas de opinión (vocación o valores), que no suman puntaje.
- `imagen` y `verificar` son opcionales.

### Agregar un examen nuevo

1. Copia `src_exams/e1_cepre_2024_2_I.py` como `src_exams/e9_<nombre>.py` y cambia `EXAM` (id, título, fecha, `orden`).
2. Escribe las preguntas con `q(n, curso, enunciado, ops(a,b,c,d,e), clave, solucion, imagen)` y las de opinión con `enc(...)`.
3. Para las figuras: renderiza el PDF nuevo a 150 dpi (`pdftoppm -r 150 -png examen.pdf hi/p`), ajusta `HI` en `build.py` y define `CROPS` (página, mitad L/R, caja x0,y0,x1,y1). O pon tú mismo el `.jpg` en `img/` y usa `"imagen": "img/archivo.jpg"`.
4. Ejecuta `python3 build.py`: valida la numeración y las claves y regenera los JSON, las flashcards y `bundle.js`.

Las preguntas de cada examen nuevo pasan solas a las flashcards de su curso. Para conceptos, añade tuplas en `src_flashcards/conceptos.py`.

## Tareas pendientes para Claude Code

1. **Backend multiusuario** (lo más importante: hoy el administrador solo ve lo que se respondió en **su propio navegador**).
   - Implementar las mismas funciones de `web/storage.js` (`upsertUser`, `saveAttempt`, `listAttempts`, `markFlash`, `getFlash`, `exportAll`…) con **Supabase** (recomendado: gratis, con tablas `users`, `attempts` y `flash_progress`), Firebase o una API propia.
   - `app.js` no cambia: ya usa solo esas funciones asíncronas.
   - Reemplazar el PIN local del admin por autenticación real (Supabase Auth) y reglas RLS para que cada estudiante vea solo lo suyo.
2. Desplegar como sitio estático (Vercel, Netlify o GitHub Pages) y leer `data/*.json` con `fetch` en lugar de `bundle.js` si se prefiere.
3. Opcional: modo PWA o sin conexión (KaTeX hoy viene de CDN), modo «simulacro mezclado» (una pregunta de cada examen) y estadísticas por curso en el panel admin.
4. Revisar las preguntas marcadas `verificar`.

## Probar en local

Abrir `index.html` en el navegador. PIN de administrador por defecto: `2025` (cámbialo en `web/config.js`).
