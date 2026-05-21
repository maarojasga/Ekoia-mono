import { api } from "./api.js";
import { app } from "./state.js";
import { toast, $ } from "./ui.js";

export async function loadWrapped() {
  const w = await api(`/api/users/${app.userId}/wrapped`);
  $("#wrapped-card").innerHTML = `
    <div class="muted" style="font-family:var(--font);font-size:0.85rem">${w.month_label}</div>
    <div style="margin-top:0.5rem">${w.user_name}, tu mes en EkoIA</div>
    <p class="big">${w.missions_done} misiones</p>
    <p style="margin:0;font-size:1rem;color:var(--muted)">${w.ekopoints_month} EkoPuntos este mes · racha récord ${w.streak_best} días</p>
    <p style="margin:1rem 0 0;font-size:1.1rem">~${w.co2_kg_avoided_story} kg CO₂e evitados <span style="color:var(--muted);font-size:0.85rem">(estimación educativa)</span></p>
  `;
  $("#copy-share").onclick = async () => {
    await navigator.clipboard.writeText(w.share_line + " " + w.hashtags.join(" "));
    toast("Texto copiado");
  };
}
