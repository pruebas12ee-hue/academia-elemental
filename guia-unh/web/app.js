// Guía UNH – app de una sola página (vanilla JS, sin compilación).
// Datos: window.BANCO (data/bundle.js) generado por build.py.
(function () {
  const $ = (s, el = document) => el.querySelector(s);
  const app = $("#app");
  const B = window.BANCO, C = window.CONFIG;
  const EX = Object.fromEntries(B.examenes.map(e => [e.id, e]));
  const MZ = Object.fromEntries(B.mazos.map(m => [m.slug, m]));
  let user = null;
  let run = null; // examen en curso

  // ---------- utilidades ----------
  const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  // mini-markdown seguro: **negrita**, *cursiva*, listas "- ", saltos de línea. Las fórmulas $..$ se dejan para KaTeX.
  function md(s) {
    const parts = String(s ?? "").split(/(\$\$[\s\S]+?\$\$|\$[^$]+?\$)/g);
    const html = parts.map((p, i) => {
      if (i % 2) return esc(p);
      return esc(p).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/(^|[^*])\*(?!\s)(.+?)\*/g, "$1<i>$2</i>");
    }).join("");
    const lines = html.split("\n"); let out = "", inList = false;
    for (const l of lines) {
      if (/^\s*-\s+/.test(l)) { if (!inList) { out += "<ul>"; inList = true; } out += "<li>" + l.replace(/^\s*-\s+/, "") + "</li>"; }
      else { if (inList) { out += "</ul>"; inList = false; } out += l.trim() ? `<p>${l}</p>` : ""; }
    }
    return out + (inList ? "</ul>" : "");
  }
  const mathify = el => window.renderMathInElement && renderMathInElement(el, {
    delimiters: [{ left: "$$", right: "$$", display: true }, { left: "$", right: "$", display: false }], throwOnError: false });
  const fmtFecha = iso => iso ? new Date(iso).toLocaleString("es-PE", { dateStyle: "short", timeStyle: "short" }) : "";
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.random() * (i + 1) | 0; [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const nota = (pts, max) => max ? Math.round((pts / max) * C.escalaNota * 10) / 10 : 0;
  function render(html) { if (BASE) html = html.replace(/src="(?!https?:|data:|\/)/g, `src="${BASE}`); app.innerHTML = html; mathify(app); window.scrollTo(0, 0); }
  const go = h => { location.hash = h; };
  // Modo "publicidad" (página principal de la academia): ver index.html de la raíz
  const BASE = C.base || "";
  const MASCOTA = C.mascota || "img/gatito.png";
  const TEL = () => C.telefono ? `<a class="tel-grande" href="tel:+51${C.telefono.replace(/\D/g, "")}">📞 ${esc(C.telefono)}</a>` : "";
  const AYUDA = () => C.telefono ? `<div class="ayuda-tel"><p>¿No puedes entrar o tienes dudas? Llámanos o escríbenos:</p>
      <div class="row center">${TEL()}${C.whatsapp ? `<a class="btn ok sm" href="https://wa.me/${C.whatsapp}" target="_blank" rel="noopener">WhatsApp</a>` : ""}</div></div>` : "";
  const PIE = () => C.publicidad
    ? `Academia Elemental 2027${C.whatsapp ? ` · <a href="https://wa.me/${C.whatsapp}" target="_blank" rel="noopener">WhatsApp</a>` : ""}${C.enlacesPie || ""}`
    : `Hecho con cariño para ${esc(C.dedicatoria || "ti")}`;

  function header(back) {
    return `<header class="top">
      ${back ? `<a class="back" href="${back}" aria-label="Volver">←</a>` : `<a class="logo${C.publicidad ? " marca" : ""}" href="#/guia" aria-label="La guía"><img src="${MASCOTA}" alt=""></a>`}
      <div class="ttl"><b>${esc(C.titulo)}</b><small>${user ? esc(user.nombre) : esc(C.subtitulo)}</small></div>
      ${user ? `<button class="ghost sm" id="salir">Salir</button>` : ""}
    </header>`;
  }
  const tabs = on => `<nav class="tabs">${[["guia", C.publicidad ? "Inicio" : "🐾 La guía"], ["inicio", "Exámenes"], ["flashcards", "Flashcards"], ["historial", "Mi historial"]]
    .map(([h, t]) => `<a ${on === h ? 'class="on"' : ""} href="#/${h}">${t}</a>`).join("")}</nav>`;

  // ---------- publicidad de la academia (reemplaza a la dedicatoria) ----------
  function publicidadHTML() {
    const wa = C.whatsapp ? `https://wa.me/${C.whatsapp}?text=${encodeURIComponent("Hola, quiero información sobre los ciclos 2027 de Academia Elemental.")}` : "#";
    return `
    <section class="sec" id="ciclos"><div class="card publi">
      <div class="publi-cabeza">
        <img class="publi-logo" src="../img/emblema.png" alt="Academia Elemental">
        <div><span class="publi-sello">Admisión 2027</span>
          <h2>Academia Elemental <em>2027</em></h2>
          <p class="muted">Alta educación, futuro a la acción.</p></div>
      </div>
      <div class="publi-inicios"><div><small>Iniciamos</small><b>3 de enero</b></div><div><small>Iniciamos</small><b>10 de enero</b></div></div>
      <ul class="publi-puntos">
        <li><span>📚</span><p><b>Material propio</b>, elaborado por nuestros docentes y pensado para el examen de admisión.</p></li>
        <li><span>👨‍🏫</span><p><b>La mejor plana de docentes</b> de Huancavelica, Huancayo y Lima.</p></li>
        <li><span>📝</span><p><b>Exámenes pasados y flashcards</b> en esta misma página para practicar y repasar.</p></li>
      </ul>
      <div class="publi-ciclos">
        <article><h3>Ciclo Regular</h3><p class="dur"><b>10</b> semanas</p>
          <p>Orientado al <b>próximo examen de admisión por áreas</b>.</p></article>
        <article><h3>Ciclo Básico</h3><p class="dur"><b>6</b> semanas</p>
          <p>Cursos básicos de ciencias para ganar <b>confianza</b> en los cursos elementales.</p></article>
      </div>
      <p class="center" style="margin:0 0 .6rem"><a href="#nuestros-ciclos">Ver el detalle de cada ciclo ↓</a></p>
      <div class="row center"><a class="btn cta" href="${wa}" target="_blank" rel="noopener">Inscríbete por WhatsApp</a>${C.direccion ? `<a class="btn ghost" href="#ubicacion">📍 Cómo llegar</a>` : ""}</div>
    </div></section>
    ${C.direccion ? `<section class="sec" id="ubicacion"><h2>¿Dónde estamos?</h2>
      <p class="lead">📍 ${esc(C.direccion)}</p>
      <div class="row" style="margin:0 0 1rem">
        <a class="btn cta" href="https://www.google.com/maps/dir/?api=1&destination=${encodeURIComponent(C.mapa || C.direccion)}" target="_blank" rel="noopener">🧭 Cómo llegar</a>
        <a class="btn ghost" href="https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(C.mapa || C.direccion)}" target="_blank" rel="noopener">Ver en Google Maps</a>
      </div>
      <div class="card mapa"><iframe title="Ubicación de Academia Elemental en Google Maps" src="https://www.google.com/maps?q=${encodeURIComponent(C.mapa || C.direccion)}&z=17&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
    </section>` : ""}`;
  }

  // ---------- adornos navideños de la portada (C.navidad = true) ----------
  function navidadHTML() {
    const colores = ["r", "v", "a", "n"];
    const luces = Array.from({ length: 28 }, (_, i) => `<i class="${colores[i % 4]}" style="animation-delay:${(i % 4) * .35}s"></i>`).join("");
    const copos = Array.from({ length: 26 }, (_, i) =>
      `<span style="left:${(i * 37) % 100}%;animation-duration:${7 + (i * 13) % 9}s;animation-delay:-${(i * 7) % 11}s;font-size:${.7 + ((i * 5) % 7) / 10}rem">❄</span>`).join("");
    return `<div class="luces" aria-hidden="true">${luces}</div><div class="nieve" aria-hidden="true">${copos}</div>`;
  }

  // ---------- detalle de los ciclos (página principal) ----------
  function ciclosHTML() {
    const incluye = `<li>Material propio</li><li>Docentes de Huancavelica, Huancayo y Lima</li><li>Exámenes pasados con solucionario</li><li>Flashcards por curso</li>`;
    return `
    <section class="sec" id="nuestros-ciclos"><h2>Nuestros ciclos 2027</h2>
      <p class="lead">Elige el ciclo que va contigo. Iniciamos el <b>3</b> y el <b>10 de enero</b>.</p>
      <div class="ciclos-det">
        <article class="card ciclo-det regular">
          <div class="cd-cabeza"><h3>Ciclo Regular</h3><span class="cd-dur"><b>10</b> semanas</span></div>
          <p class="cd-orienta">Orientado al <b>próximo examen de admisión por áreas</b>.</p>
          <dl>
            <dt>¿Para quién?</dt><dd>Para quienes postulan en el próximo examen de admisión y quieren prepararse con todo.</dd>
            <dt>Cursos</dt><dd>Los cursos del área a la que postulas.</dd>
            <dt>Inicio</dt><dd>3 y 10 de enero de 2027</dd>
          </dl>
          <h4>Incluye</h4><ul class="cd-incluye">${incluye}</ul>
        </article>
        <article class="card ciclo-det basico">
          <div class="cd-cabeza"><h3>Ciclo Básico</h3><span class="cd-dur"><b>6</b> semanas</span></div>
          <p class="cd-orienta">Cursos <b>básicos de ciencias</b>.</p>
          <dl>
            <dt>¿Para quién?</dt><dd>Para quienes quieren fortalecer sus conocimientos y adquirir mayor confianza en los cursos elementales.</dd>
            <dt>Cursos</dt><dd><ul class="publi-cursos"><li>Aritmética</li><li>Álgebra</li><li>Geometría</li><li>Trigonometría</li><li>Física</li><li>Química</li><li>Biología</li></ul></dd>
            <dt>Inicio</dt><dd>3 y 10 de enero de 2027</dd>
          </dl>
          <h4>Incluye</h4><ul class="cd-incluye">${incluye}</ul>
        </article>
      </div>
    </section>`;
  }

  // ---------- contenido de la guía (portada) ----------
  function guiaHTML() {
    return `
    ${C.publicidad ? publicidadHTML() : `
    <section class="sec"><div class="card carta">
      <p class="ded">Para ${esc(C.dedicatoria || "ti")}, de parte de un amigo de Katty</p>
      <p>En algún momento, preparar a chicos y chicas para la universidad fue uno de mis pasatiempos favoritos. Preparé alumnos que postularon a diferentes universidades: algunos decidieron salir a estudiar fuera y muchos otros decidieron quedarse, estudiar aquí y seguir adelante.</p>
      <p>Al inicio, no todos los que ingresaron confiaban en sí mismos. Aun así, lo lograron. El motivo principal de esta guía es que <b>tú también ocupes una vacante en la universidad</b>. No es complicado si sigues una estrategia que combine tres cosas: <b>práctica, descanso y repetición</b>.</p>
      <p>Uno de los miedos más frecuentes al terminar el colegio es ingresar a la universidad. Atrás quedan las aventuras y anécdotas con el salón y esos amigos que sentimos como hermanos; algunas amistades se desvanecen y otras se forjan. Lo importante es cómo asumimos este reto: el conocimiento es poder.</p>
      <p>Un examen de admisión es como un <b>juego de estrategia</b>, y para jugarlo bien tienes que controlar tres tiempos: el tiempo de estudio, el tiempo libre y el tiempo para repetir lo aprendido.</p>
      <p class="firma">¡Tú puedes! 🐾</p>
    </div></section>`}

    <section class="sec" id="estrategia"><h2>La estrategia: tres tiempos</h2>
      <p class="lead">Cada día que estudies, recorre este ciclo. No hace falta estudiar 10 horas: hace falta ser constante.</p>
      <div class="pilares">
        <article class="card pilar p1"><div class="ico">📝</div><h3>1 · Práctica</h3>
          <p>Resuelve exámenes reales de la UNH como si fuera el día del examen: con reloj y sin mirar las respuestas.</p>
          <ul><li>Un examen o medio examen por sesión.</li><li>Al terminar, lee el <b>solucionario</b> de las que fallaste.</li></ul>
          <a class="btn primary" href="#/inicio">Ir a los exámenes</a></article>
        <article class="card pilar p2"><div class="ico">☕</div><h3>2 · Descanso</h3>
          <p>El cerebro fija lo aprendido mientras descansa. Descansar también es parte del plan.</p>
          <ul><li>Bloques de 50 min de estudio + 10 min de pausa.</li><li>Duerme bien, sal con tus amigos y muévete un poco.</li></ul>
          ${C.publicidad ? `<a class="btn ghost" href="#nuestros-ciclos">Ver los ciclos</a>` : `<a class="btn ghost" href="#estrategia-dia">Ver el plan del día</a>`}</article>
        <article class="card pilar p3"><div class="ico">🔁</div><h3>3 · Repetición</h3>
          <p>Lo que repites a los pocos días se queda para siempre. Repasa justo lo que te cuesta.</p>
          <ul><li>Usa <b>«Repasar falladas»</b> después de cada examen.</li><li>Las <b>flashcards</b> que marcas «Repasar» vuelven a salir.</li></ul>
          <a class="btn cta" href="#/flashcards">Ir a las flashcards</a></article>
      </div>
      <div class="ciclo"><span class="c1">Práctica</span><i>→</i><span class="c2">Descanso</span><i>→</i><span class="c3">Repetición</span><i>→ y otra vez</i></div>
    </section>

    ${C.publicidad ? ciclosHTML() : `
    <section class="sec" id="estrategia-dia"><h2>Un día de estudio, paso a paso</h2>
      <p class="lead">Un ejemplo para 2 a 3 horas. Ajústalo a tu horario.</p>
      <ol class="pasos">
        <li><span><b>Calienta (15 min):</b> repasa un mazo de flashcards del curso que más te cuesta.</span></li>
        <li><span><b>Practica (50 min):</b> rinde un examen pasado con el cronómetro activado. No te detengas en una sola pregunta.</span></li>
        <li><span><b>Descansa (10 min):</b> lejos del celular y de los libros. Agua, estírate, respira.</span></li>
        <li><span><b>Corrige (30 min):</b> lee el solucionario de tus errores y de las que dejaste en blanco. Entiende el <i>por qué</i>.</span></li>
        <li><span><b>Repite (20 min):</b> pulsa «Repasar falladas» y vuelve a resolverlas sin mirar.</span></li>
      </ol>
    </section>`}`;
  }

  // enlaces internos (#seccion) sin cambiar de pantalla
  document.addEventListener("click", e => { const a = e.target.closest('a[href^="#"]'); const h = a && a.getAttribute("href");
    if (h && h.length > 1 && !h.startsWith("#/")) { const t = document.getElementById(h.slice(1)); if (t) { e.preventDefault(); t.scrollIntoView({ behavior: "smooth", block: "start" }); } } });
  document.addEventListener("click", e => { if (e.target.id === "salir") { Store.logout(); user = null; go("#/"); route(); } });

  // ---------- pantallas ----------
  async function vLogin() {
    render(`${header()}
      <section class="portada${C.navidad ? " navidad" : ""}">${C.navidad ? navidadHTML() : ""}<div class="in">
        <div>${C.navidad ? `<span class="navidad-cinta">🎄 ¡Feliz Navidad! Empieza el 2027 con todo</span>` : ""}<span class="kicker">${esc(C.kicker || "Guía personal · UNH Canal B")}</span>
          <h1>${C.portadaTitulo || "Tu vacante en la universidad <em>empieza aquí</em>"}</h1>
          <p>${B.examenes.length} exámenes pasados resueltos paso a paso, solucionario y flashcards por curso. Con una estrategia simple: práctica, descanso y repetición.</p>
          <div class="row"><a class="btn cta" href="#empezar">Empezar ahora</a><a class="btn ghost" href="#estrategia">Ver la estrategia</a></div></div>
        ${C.foto ? `<figure class="foto-portada">${C.navidad ? `<span class="navidad-adorno" aria-hidden="true">🎄</span>` : ""}<img src="${C.foto}" alt="${esc(C.ingresante ? C.ingresante.nombre + ', ingresante de Academia Elemental' : 'Ingresante de Academia Elemental')}">${C.ingresante ? `<figcaption class="ficha"><span class="puesto">${esc(C.ingresante.puesto)}</span><b>${esc(C.ingresante.nombre)}</b>${C.ingresante.carrera ? `<span class="carrera">${esc(C.ingresante.carrera)}</span>` : ""}<small>${esc(C.ingresante.examen)}</small><span class="nota">Nota final <b>${esc(C.ingresante.nota)}</b></span></figcaption>` : `<figcaption><b>academia</b> elemental <span>2027</span></figcaption>`}</figure>`
                 : `<div class="gato"><img src="${MASCOTA}" alt="Gatito, la mascota de la guía"></div>`}
      </div></section>
      <main class="wrap">${guiaHTML()}
      <section class="sec narrow" style="margin-inline:auto" id="empezar"><form id="f" class="card form entrar">
        <h2>¿Lista o listo? Empecemos</h2><p class="muted" style="margin:0">Escribe tu nombre para guardar tus notas y tu avance.</p>
        <label>Tu nombre<input name="nombre" required autocomplete="name" placeholder="Ej.: Ana Quispe"></label>
        <label>Código o DNI <span class="muted">(opcional, para distinguirte)</span><input name="codigo" placeholder="Ej.: 74512345"></label>
        <button class="cta">Empezar</button>
        ${C.telefono ? `<p class="ayuda-form">¿No puedes entrar? Llama o escribe al <a href="tel:+51${C.telefono.replace(/\D/g, "")}"><b>${esc(C.telefono)}</b></a></p>` : ""}
      </form></section></main>
      <footer class="pie">${C.publicidad ? AYUDA() : ""}<img src="${MASCOTA}" alt=""> ${PIE()} · <a href="#/admin" class="muted">Administrador</a></footer>`);
    $("#f").onsubmit = async e => {
      e.preventDefault(); const fd = new FormData(e.target);
      user = await Store.upsertUser({ nombre: fd.get("nombre"), codigo: fd.get("codigo") });
      await Store.setSession(user); go("#/inicio");
    };
  }

  function vGuia() {
    render(`${header()}<main class="wrap">${tabs("guia")}${guiaHTML()}
      <p class="center"><a class="btn cta" href="#/inicio">Empezar a practicar</a></p></main>
      <footer class="pie">${C.publicidad ? AYUDA() : ""}<img src="${MASCOTA}" alt=""> ${PIE()}</footer>`);
  }

  async function vInicio() {
    const ats = await Store.listAttempts({ userId: user.id });
    const best = {}; ats.forEach(a => { if (!best[a.examId] || a.nota > best[a.examId].nota) best[a.examId] = a; });
    render(`${header()}<main class="wrap">
      ${tabs("inicio")}
      <div class="tip"><img src="${MASCOTA}" alt=""><p><b>Práctica:</b> la solución se muestra <b>al terminar</b> cada examen. Puedes repetirlo las veces que quieras y luego repasar solo las falladas.</p></div>
      <div class="grid">${B.examenes.map(e => {
        const b = best[e.id]; return `<article class="card exam">
          <span class="tag ${e.tipo.toLowerCase()}">${esc(e.tipo)}</span>
          <h3>${esc(e.titulo)}</h3><p class="muted">${esc(e.fecha)} · ${e.puntuables} preguntas</p>
          ${b ? `<p class="best">Mejor nota: <b>${b.nota}</b>/${C.escalaNota}</p>` : `<p class="best muted">Sin intentos</p>`}
          <a class="primary btn" href="#/examen/${e.id}">${b ? "Repetir" : "Empezar"}</a></article>`; }).join("")}</div></main>`);
  }

  // ----- examen -----
  function startRun(e, soloN) {
    const preg = e.preguntas.filter(p => !soloN || soloN.includes(p.n));
    run = { exam: e, preg, i: 0, resp: {}, inicio: new Date().toISOString(), soloN,
            limite: C.minutosPorPregunta ? Math.round(preg.filter(p => p.puntua).length * C.minutosPorPregunta * 60) : 0 };
  }
  function vExamen(id) {
    const e = EX[id]; if (!e) return go("#/inicio");
    if (!run || run.exam.id !== id) startRun(e);
    const p = run.preg[run.i], n = run.preg.length;
    const respondidas = Object.keys(run.resp).length;
    render(`${header("#/inicio")}<main class="wrap narrow">
      <div class="bar"><span>${esc(e.titulo)}</span><span id="reloj"></span></div>
      <div class="prog"><i style="width:${(respondidas / n) * 100}%"></i></div>
      <article class="card q">
        <div class="qhead"><span class="num">${run.soloN ? "Repaso" : "Pregunta"} ${run.i + 1}/${n}</span><span class="curso">${esc(p.curso)}</span></div>
        ${p.puntua ? "" : `<p class="aviso">Pregunta de opinión: no suma puntaje.</p>`}
        <div class="enun">${md(p.enunciado)}</div>
        ${p.imagen ? `<img class="fig" src="${p.imagen}" alt="Figura de la pregunta ${p.n}" loading="lazy">` : ""}
        <div class="ops">${Object.entries(p.opciones).map(([k, v]) =>
          `<button class="op ${run.resp[p.n] === k ? "sel" : ""}" data-k="${k}"><b>${k})</b> <span>${md(v)}</span></button>`).join("")}</div>
      </article>
      <div class="nav">
        <button class="ghost" id="prev" ${run.i === 0 ? "disabled" : ""}>Anterior</button>
        ${run.i < n - 1 ? `<button class="primary" id="next">Siguiente</button>` : `<button class="primary" id="fin">Terminar examen</button>`}
      </div>
      <details class="mapa"><summary>Ir a una pregunta (${respondidas}/${n} respondidas)</summary>
        <div class="dots">${run.preg.map((q, j) => `<button data-j="${j}" class="${run.resp[q.n] ? "r" : ""} ${j === run.i ? "c" : ""}">${j + 1}</button>`).join("")}</div>
        <button class="ghost sm" id="fin2">Terminar ahora</button></details></main>`);
    app.querySelectorAll(".op").forEach(b => b.onclick = () => {
      const k = b.dataset.k; run.resp[p.n] === k ? delete run.resp[p.n] : (run.resp[p.n] = k); vExamen(id); });
    $("#prev").onclick = () => { run.i--; vExamen(id); };
    if ($("#next")) $("#next").onclick = () => { run.i++; vExamen(id); };
    app.querySelectorAll(".dots button").forEach(b => b.onclick = () => { run.i = +b.dataset.j; vExamen(id); });
    const fin = () => { const faltan = run.preg.filter(q => q.puntua && !run.resp[q.n]).length;
      if (!faltan || confirm(`Te faltan ${faltan} preguntas. ¿Terminar de todas formas?`)) terminar(); };
    if ($("#fin")) $("#fin").onclick = fin; $("#fin2").onclick = fin;
    tick();
  }
  let timer = null;
  function tick() {
    clearInterval(timer); if (!run || !run.limite) return;
    const upd = () => { const el = $("#reloj"); if (!el || !run) return clearInterval(timer);
      const s = run.limite - Math.floor((Date.now() - new Date(run.inicio)) / 1000);
      if (s <= 0) { clearInterval(timer); alert("Se acabó el tiempo."); return terminar(); }
      el.textContent = `⏱ ${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`; el.classList.toggle("low", s < 300); };
    upd(); timer = setInterval(upd, 1000);
  }
  async function terminar() {
    clearInterval(timer);
    const r = run, e = r.exam; let c = 0, inc = 0, bl = 0; const porCurso = {};
    for (const p of r.preg) { if (!p.puntua) continue;
      const pc = porCurso[p.curso] || (porCurso[p.curso] = { c: 0, t: 0 }); pc.t++;
      const a = r.resp[p.n]; if (!a) bl++; else if (a === p.clave) { c++; pc.c++; } else inc++; }
    const puntaje = c * C.puntos.correcta + inc * C.puntos.incorrecta + bl * C.puntos.blanco;
    const max = (c + inc + bl) * C.puntos.correcta;
    const at = await Store.saveAttempt({ userId: user.id, userName: user.nombre, userCodigo: user.codigo, examId: e.id, examTitulo: e.titulo,
      inicio: r.inicio, fin: new Date().toISOString(), respuestas: r.resp, soloN: r.soloN || null,
      correctas: c, incorrectas: inc, blanco: bl, puntaje, maximo: max, nota: nota(puntaje, max), porCurso });
    run = null; go(`#/resultado/${at.id}`);
  }

  async function vResultado(atId, adminView) {
    const at = (await Store.listAttempts()).find(a => a.id === atId); if (!at) return go("#/inicio");
    const e = EX[at.examId]; const preg = e.preguntas.filter(p => !at.soloN || at.soloN.includes(p.n));
    const ok = at.nota >= C.notaAprobatoria;
    const falladas = preg.filter(p => p.puntua && at.respuestas[p.n] !== p.clave).map(p => p.n);
    render(`${header(adminView ? "#/admin" : "#/inicio")}<main class="wrap narrow">
      <section class="card score ${ok ? "ok" : "bad"}">
        <p class="muted">${esc(at.examTitulo)}${at.soloN ? " · repaso de falladas" : ""}${adminView ? " · " + esc(at.userName) : ""}</p>
        <div class="big">${at.nota}<small>/${C.escalaNota}</small></div>
        <div class="kpis"><span class="k ok">✔ ${at.correctas} correctas</span><span class="k bad">✘ ${at.incorrectas} incorrectas</span><span class="k">○ ${at.blanco} en blanco</span></div>
        <p class="muted">Puntaje: ${at.puntaje} de ${at.maximo} · ${fmtFecha(at.fin)}</p>
        ${adminView ? "" : `<div class="row"><button class="primary" id="rep">Repetir examen</button>${falladas.length ? `<button class="ghost" id="repf">Repasar ${falladas.length} falladas</button>` : ""}</div>`}
      </section>
      <section class="card"><h3>Resultado por curso</h3><div class="cursos">${Object.entries(at.porCurso).map(([k, v]) =>
        `<div class="cbar"><span>${esc(k)}</span><span class="b"><i style="width:${(v.c / v.t) * 100}%"></i></span><b>${v.c}/${v.t}</b></div>`).join("")}</div></section>
      <h2 class="solh">Solucionario</h2>
      <div class="filt"><label><input type="checkbox" id="solof"> Ver solo las que fallé</label></div>
      ${preg.map(p => { const a = at.respuestas[p.n]; const st = !p.puntua ? "enc" : !a ? "blank" : a === p.clave ? "ok" : "bad";
        return `<article class="card sol ${st}" data-st="${st}">
          <div class="qhead"><span class="num">P${p.n}</span><span class="curso">${esc(p.curso)}</span>
            <span class="st">${st === "ok" ? "✔ Correcta" : st === "bad" ? "✘ Incorrecta" : st === "blank" ? "○ En blanco" : "Opinión"}</span></div>
          <div class="enun">${md(p.enunciado)}</div>
          ${p.imagen ? `<img class="fig" src="${p.imagen}" alt="Figura" loading="lazy">` : ""}
          <ul class="ops ro">${Object.entries(p.opciones).map(([k, v]) =>
            `<li class="${k === p.clave ? "good" : ""} ${k === a && k !== p.clave ? "wrong" : ""}"><b>${k})</b> ${md(v)}${k === a ? ' <em>← tu respuesta</em>' : ""}</li>`).join("")}</ul>
          <div class="res"><h4>Resolución</h4>${md(p.solucion)}${p.verificar ? `<p class="aviso">Clave en revisión.</p>` : ""}</div></article>`; }).join("")}
    </main>`);
    if (!adminView) {
      $("#rep").onclick = () => { startRun(e); go(`#/examen/${e.id}`); };
      if ($("#repf")) $("#repf").onclick = () => { startRun(e, falladas); go(`#/examen/${e.id}`); };
    }
    $("#solof").onchange = ev => app.querySelectorAll(".sol").forEach(s => s.hidden = ev.target.checked && !["bad", "blank"].includes(s.dataset.st));
  }

  async function vHistorial() {
    const ats = await Store.listAttempts({ userId: user.id });
    render(`${header()}<main class="wrap">
      ${tabs("historial")}
      ${ats.length ? `<div class="list">${ats.map(a => `<a class="card row-item" href="#/resultado/${a.id}">
        <span><b>${esc(a.examTitulo)}</b>${a.soloN ? " (falladas)" : ""}<br><small class="muted">${fmtFecha(a.fin)}</small></span>
        <span class="pill ${a.nota >= C.notaAprobatoria ? "ok" : "bad"}">${a.nota}</span></a>`).join("")}</div>`
        : `<p class="card muted">Aún no rindes ningún examen.</p>`}</main>`);
  }

  // ----- flashcards -----
  async function vMazos() {
    const prog = await Store.getFlash(user.id);
    render(`${header()}<main class="wrap">
      ${tabs("flashcards")}
      <div class="tip"><img src="${MASCOTA}" alt=""><p><b>Repetición:</b> toca la tarjeta para voltearla. Marca «Lo sé» o «Repasar»: las que repases vuelven a salir.</p></div>
      <div class="grid sm">${B.mazos.map(m => { const sab = m.tarjetas.filter(t => (prog[t.id]?.ok || 0) > (prog[t.id]?.mal || 0)).length;
        return `<a class="card deck" href="#/flashcards/${m.slug}"><h3>${esc(m.curso)}</h3>
          <p class="muted">${m.tarjetas.length} tarjetas</p><div class="prog"><i style="width:${(sab / m.tarjetas.length) * 100}%"></i></div>
          <small>${sab} dominadas</small></a>`; }).join("")}</div></main>`);
  }
  let fs = null;
  async function vMazo(slug) {
    const m = MZ[slug]; if (!m) return go("#/flashcards");
    if (!fs || fs.slug !== slug) {
      const prog = await Store.getFlash(user.id);
      // primero las no dominadas
      const orden = shuffle(m.tarjetas).sort((a, b) => ((prog[a.id]?.ok || 0) - (prog[a.id]?.mal || 0)) - ((prog[b.id]?.ok || 0) - (prog[b.id]?.mal || 0)));
      fs = { slug, cola: orden, i: 0, flip: false, filtro: "todas" };
    }
    const cola = fs.cola.filter(t => fs.filtro === "todas" || t.tipo === fs.filtro);
    if (fs.i >= cola.length) fs.i = 0;
    const t = cola[fs.i];
    render(`${header("#/flashcards")}<main class="wrap narrow">
      <div class="bar"><b>${esc(m.curso)}</b><span>${cola.length ? fs.i + 1 : 0}/${cola.length}</span></div>
      <div class="seg">${["todas", "concepto", "pregunta"].map(f => `<button data-f="${f}" class="${fs.filtro === f ? "on" : ""}">${f === "todas" ? "Todas" : f === "concepto" ? "Conceptos" : "De examen"}</button>`).join("")}</div>
      ${t ? `<div class="flash ${fs.flip ? "flip" : ""}" id="card" tabindex="0">
        <div class="face front"><span class="tag">${t.tipo === "concepto" ? "Concepto" : "Pregunta de examen"}</span>
          <div class="enun">${md(t.frente)}</div>${t.imagen ? `<img class="fig" src="${t.imagen}" alt="Figura" loading="lazy">` : ""}
          <p class="hint">Toca para ver la respuesta</p></div>
        <div class="face back"><div class="resp">${md(t.reverso)}</div>${t.rapida ? `<div class="rap">${md(t.rapida)}</div>` : ""}
          ${t.fuente ? `<small class="muted">${esc(t.fuente)}</small>` : ""}</div></div>
      <div class="row center"><button class="bad" id="mal">Repasar</button><button class="ok" id="bien">Lo sé</button></div>` : `<p class="card muted">No hay tarjetas.</p>`}
    </main>`);
    app.querySelectorAll(".seg button").forEach(b => b.onclick = () => { fs.filtro = b.dataset.f; fs.i = 0; fs.flip = false; vMazo(slug); });
    if (!t) return;
    $("#card").onclick = () => { fs.flip = !fs.flip; $("#card").classList.toggle("flip"); };
    const next = async sabe => { await Store.markFlash(user.id, t.id, sabe);
      if (!sabe) { const idx = fs.cola.indexOf(t); fs.cola.splice(idx, 1); fs.cola.splice(Math.min(idx + 4, fs.cola.length), 0, t); } else fs.i++;
      fs.flip = false; vMazo(slug); };
    $("#bien").onclick = () => next(true); $("#mal").onclick = () => next(false);
  }

  // ----- administrador -----
  let adminOk = sessionStorage.getItem("guia.admin") === "1";
  async function vAdmin() {
    if (!adminOk) {
      render(`${header("#/")}<main class="wrap narrow"><form id="f" class="card form"><h2>Administrador</h2>
        <label>PIN<input name="pin" type="password" inputmode="numeric" required></label><button class="primary">Entrar</button></form></main>`);
      $("#f").onsubmit = e => { e.preventDefault(); if (new FormData(e.target).get("pin") === C.adminPin) { adminOk = true; sessionStorage.setItem("guia.admin", "1"); vAdmin(); } else alert("PIN incorrecto"); };
      return;
    }
    const users = await Store.listUsers(), ats = await Store.listAttempts();
    const porU = u => ats.filter(a => a.userId === u.id);
    render(`${header("#/")}<main class="wrap">
      <h2>Panel del administrador</h2>
      <div class="kpis big3"><div class="card"><b>${users.length}</b><small>estudiantes</small></div><div class="card"><b>${ats.length}</b><small>intentos</small></div>
        <div class="card"><b>${ats.length ? (ats.reduce((s, a) => s + a.nota, 0) / ats.length).toFixed(1) : "–"}</b><small>nota promedio</small></div></div>
      <div class="row"><button class="ghost sm" id="exp">Exportar JSON</button><button class="ghost sm" id="csv">Exportar CSV</button>
        <label class="ghost sm btn">Importar JSON<input type="file" id="imp" accept=".json" hidden></label><button class="ghost sm" id="borrar">Borrar todo</button></div>
      <p class="aviso">Prototipo: los datos se guardan en este navegador. Para ver las respuestas de varias personas desde cualquier equipo, conectar el backend (ver README).</p>
      ${users.map(u => { const a = porU(u); return `<details class="card"><summary><b>${esc(u.nombre)}</b> ${u.codigo ? `<small class="muted">${esc(u.codigo)}</small>` : ""} · ${a.length} intentos
        ${a.length ? `· mejor ${Math.max(...a.map(x => x.nota))}` : ""}</summary>
        <table class="tbl"><tr><th>Examen</th><th>Fecha</th><th>C/I/B</th><th>Nota</th><th></th></tr>
        ${a.map(x => `<tr><td>${esc(x.examTitulo)}${x.soloN ? " (falladas)" : ""}</td><td>${fmtFecha(x.fin)}</td><td>${x.correctas}/${x.incorrectas}/${x.blanco}</td>
          <td><b>${x.nota}</b></td><td><a href="#/admin/intento/${x.id}">Ver respuestas</a></td></tr>`).join("")}</table></details>`; }).join("") || `<p class="card muted">Todavía no hay estudiantes registrados.</p>`}
      </main>`);
    const dl = (name, text, type) => { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type })); a.download = name; a.click(); };
    $("#exp").onclick = async () => dl("respuestas_guia_unh.json", JSON.stringify(await Store.exportAll(), null, 1), "application/json");
    $("#csv").onclick = () => { const rows = [["estudiante", "codigo", "examen", "fecha", "correctas", "incorrectas", "blanco", "nota"]]
        .concat(ats.map(a => [a.userName, a.userCodigo || "", a.examTitulo, a.fin, a.correctas, a.incorrectas, a.blanco, a.nota]));
      dl("intentos_guia_unh.csv", rows.map(r => r.map(v => `"${String(v).replace(/"/g, '""')}"`).join(",")).join("\n"), "text/csv"); };
    $("#imp").onchange = async e => { const f = e.target.files[0]; if (!f) return; await Store.importAll(JSON.parse(await f.text())); vAdmin(); };
    $("#borrar").onclick = async () => { if (confirm("¿Borrar todos los estudiantes e intentos de este navegador?")) { await Store.clearAll(); vAdmin(); } };
  }

  // ---------- router ----------
  async function route() {
    user = user || await Store.getSession();
    const h = location.hash.replace(/^#\/?/, "").split("/");
    if (h[0] === "admin") return h[1] === "intento" ? vResultado(h[2], true) : vAdmin();
    if (!user) return vLogin();
    switch (h[0]) {
      case "examen": return vExamen(h[1]);
      case "resultado": return vResultado(h[1]);
      case "historial": return vHistorial();
      case "guia": return vGuia();
      case "flashcards": return h[1] ? vMazo(h[1]) : vMazos();
      default: return vInicio();
    }
  }
  window.addEventListener("hashchange", route);
  route();
})();
