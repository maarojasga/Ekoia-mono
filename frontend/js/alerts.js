import { api } from "./api.js";
import { app } from "./state.js";
import { $ } from "./ui.js";

export async function loadAlerts() {
  const box = $("#alerts-list");
  const { alerts } = await api(`/api/users/${app.userId}/alerts`);
  box.innerHTML = alerts
    .map(
      (a) => `
    <div class="alert ${a.severity === "warn" ? "warn" : ""}">
      <strong>${a.title}</strong>
      <p class="muted" style="margin:0.35rem 0 0">${a.body}</p>
    </div>`
    )
    .join("");
}
