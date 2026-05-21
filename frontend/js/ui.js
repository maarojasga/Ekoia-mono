import { api } from "./api.js";
import { app } from "./state.js";

export const $ = (sel) => document.querySelector(sel);

export function toast(msg) {
  const t = document.createElement("div");
  t.className = "toast";
  t.textContent = msg;
  document.body.appendChild(t);
  setTimeout(() => t.remove(), 3200);
}

export function showApp(show) {
  $("#view-onboard").hidden = show;
  $("#view-app").hidden = !show;
  $("#nav").hidden = !show;
  $("#btn-logout").hidden = !show;
}

export function setTab(name) {
  app.currentTab = name;
  document.querySelectorAll(".tabs button").forEach((b) => {
    b.classList.toggle("active", b.dataset.tab === name);
  });
  document.querySelectorAll(".tab-panels .tab").forEach((p) => {
    p.hidden = p.dataset.panel !== name;
  });
}

export async function refreshState() {
  if (!app.userId) return;
  const s = await api(`/api/users/${app.userId}/state`);
  $("#stats-bar").innerHTML = `
    <div class="stat-pill"><strong>${s.ekopoints}</strong> EkoPuntos</div>
    <div class="stat-pill">Racha <strong>${s.streak_current}</strong> días (mejor ${s.streak_best})</div>
    <div class="stat-pill">Misiones <strong>${s.missions_completed}</strong></div>
    <div class="stat-pill">Skills tocadas <strong>${s.unique_skills_touched}</strong></div>
    <div class="stat-pill">${s.has_certificate ? "🎖️ Certificado" : s.certificate_eligible ? "✓ Elegible GDS" : "Certificado pendiente"}</div>
  `;
  return s;
}
