import { api } from "./api.js";
import { app } from "./state.js";
import { loadCert } from "./cert.js";
import { refreshState, toast, $ } from "./ui.js";

export async function loadMissions() {
  const list = $("#missions-list");
  list.innerHTML = "Cargando…";
  const missions = await api(`/api/users/${app.userId}/missions`);
  list.innerHTML = "";
  missions.forEach((m) => {
    const card = document.createElement("div");
    card.className = "mission-card" + (m.completed ? " done" : "");
    card.innerHTML = `
      <div class="mission-head">
        <div>
          <span class="skill-tag">${m.skill_code} · ${m.skill_name}</span>
          <h3 style="margin:0.35rem 0 0;font-size:1rem">${m.title}</h3>
        </div>
        <span class="muted">~${m.duration_min} min · base ${m.base_points} pts</span>
      </div>
      <p class="muted" style="margin:0.5rem 0 0">${m.description}</p>
      <div class="mission-actions">
        <label class="diff-select muted">Dificultad
          <select class="diff" ${m.completed ? "disabled" : ""}>
            <option value="1">1 · Fácil</option>
            <option value="2">2 · Medio</option>
            <option value="3">3 · Intenso</option>
          </select>
        </label>
        <button type="button" class="btn small primary complete-btn" data-id="${m.id}" ${m.completed ? "disabled" : ""}>
          ${m.completed ? "Hecha" : "Completar"}
        </button>
      </div>
    `;
    if (!m.completed) {
      card.querySelector(".complete-btn").addEventListener("click", async () => {
        const d = Number(card.querySelector(".diff").value);
        try {
          const res = await api(`/api/users/${app.userId}/missions/${m.id}/complete`, {
            method: "POST",
            body: JSON.stringify({ difficulty: d }),
          });
          toast(res.message + ` (+${res.ekopoints_earned} pts)`);
          await refreshState();
          await loadMissions();
          await loadCert();
        } catch (e) {
          toast(e.message);
        }
      });
    }
    list.appendChild(card);
  });
}
