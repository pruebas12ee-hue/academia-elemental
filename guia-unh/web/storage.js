// Capa de almacenamiento. TODA la app usa solo estas funciones (async),
// así se puede cambiar localStorage por un backend real (Supabase, Firebase, API propia)
// sin tocar app.js. Ver README.md → "Backend".
(function () {
  const K = { users: "guia.users", attempts: "guia.attempts", flash: "guia.flash", session: "guia.session" };
  const read = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } };
  const write = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { console.warn("storage", e); } };
  const uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 7);

  window.Store = {
    // ---- sesión del estudiante ----
    async getSession() { return read(K.session, null); },
    async setSession(user) { write(K.session, user); },
    async logout() { localStorage.removeItem(K.session); },

    // ---- usuarios ----
    async upsertUser({ nombre, codigo }) {
      const users = read(K.users, []);
      const id = (codigo || nombre).trim().toLowerCase();
      let u = users.find(x => x.id === id);
      if (!u) { u = { id, nombre: nombre.trim(), codigo: (codigo || "").trim(), creado: new Date().toISOString() }; users.push(u); write(K.users, users); }
      return u;
    },
    async listUsers() { return read(K.users, []); },

    // ---- intentos de examen ----
    // attempt = { userId, userName, examId, examTitulo, inicio, fin, respuestas:{n:letra}, correctas, incorrectas, blanco, puntaje, nota, porCurso }
    async saveAttempt(attempt) {
      const all = read(K.attempts, []);
      const a = { id: uid(), ...attempt };
      all.push(a); write(K.attempts, all); return a;
    },
    async listAttempts(filter = {}) {
      let all = read(K.attempts, []);
      if (filter.userId) all = all.filter(a => a.userId === filter.userId);
      if (filter.examId) all = all.filter(a => a.examId === filter.examId);
      return all.sort((a, b) => (b.fin || "").localeCompare(a.fin || ""));
    },
    async deleteAttempt(id) { write(K.attempts, read(K.attempts, []).filter(a => a.id !== id)); },

    // ---- progreso de flashcards: { [userId]: { [cardId]: {ok:n, mal:n, ultima:iso} } } ----
    async getFlash(userId) { return read(K.flash, {})[userId] || {}; },
    async markFlash(userId, cardId, sabe) {
      const all = read(K.flash, {}); const u = all[userId] || (all[userId] = {});
      const c = u[cardId] || (u[cardId] = { ok: 0, mal: 0 });
      sabe ? c.ok++ : c.mal++; c.ultima = new Date().toISOString(); write(K.flash, all);
    },

    // ---- admin ----
    async exportAll() { return { users: read(K.users, []), attempts: read(K.attempts, []), flash: read(K.flash, {}), exportado: new Date().toISOString() }; },
    async importAll(data) {
      const merge = (k, arr, key) => { const cur = read(k, []); const ids = new Set(cur.map(x => x[key])); write(k, cur.concat(arr.filter(x => !ids.has(x[key])))); };
      if (data.users) merge(K.users, data.users, "id");
      if (data.attempts) merge(K.attempts, data.attempts, "id");
    },
    async clearAll() { [K.users, K.attempts, K.flash].forEach(k => localStorage.removeItem(k)); },
  };
})();
