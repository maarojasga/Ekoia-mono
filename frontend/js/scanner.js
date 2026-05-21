import { api } from "./api.js";
import { app } from "./state.js";
import { loadAlerts } from "./alerts.js";
import { refreshState, toast, $ } from "./ui.js";

export function bindScanner() {
  $("#form-scanner").addEventListener("submit", async (ev) => {
    ev.preventDefault();
    const fd = new FormData(ev.target);
    const payload = {
      unread_emails: Number(fd.get("unread_emails") || 0),
      cloud_storage_gb: Number(fd.get("cloud_storage_gb") || 0),
      old_files_gb_estimate: Number(fd.get("old_files_gb_estimate") || 0),
      streaming_hours_week: Number(fd.get("streaming_hours_week") || 0),
      streaming_quality: fd.get("streaming_quality"),
      ai_prompts_week: Number(fd.get("ai_prompts_week") || 0),
    };
    try {
      const data = await api(`/api/users/${app.userId}/scanner`, {
        method: "POST",
        body: JSON.stringify(payload),
      });
      const el = $("#scanner-result");
      el.hidden = false;
      el.innerHTML = `
      <p><strong>${data.summary.message}</strong></p>
      <p class="muted">Total estimado semanal: ~${data.summary.total_kg_co2e_week_estimate} kg CO₂e (orden de magnitud).</p>
      <div class="hl">
        ${data.highlights
          .map(
            (h) => `
          <div class="hl-item">
            <h4>${h.emoji} ${h.title}</h4>
            <div>${h.value}</div>
            <p class="muted" style="margin:0.35rem 0 0">${h.comparison}</p>
          </div>`
          )
          .join("")}
      </div>
      <p class="muted"><strong>Tips:</strong> ${data.tips.join(" · ")}</p>
    `;
      await refreshState();
      await loadAlerts();
      toast("Huella actualizada");
    } catch (e) {
      toast(e.message);
    }
  });
}
