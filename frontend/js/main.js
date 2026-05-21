import { api } from "./api.js";
import { loadAlerts } from "./alerts.js";
import { loadCert } from "./cert.js";
import { loadMissions } from "./missions.js";
import { bindOnboard } from "./onboard.js";
import { bindScanner } from "./scanner.js";
import { app, setUserId } from "./state.js";
import { loadWrapped } from "./wrapped.js";
import { refreshState, setTab, showApp, toast, $ } from "./ui.js";

function bindTabs() {
  document.querySelectorAll(".tabs button").forEach((btn) => {
    btn.addEventListener("click", async () => {
      setTab(btn.dataset.tab);
      if (btn.dataset.tab === "missions") await loadMissions();
      if (btn.dataset.tab === "alerts") await loadAlerts();
      if (btn.dataset.tab === "wrapped") await loadWrapped();
      if (btn.dataset.tab === "cert") await loadCert();
    });
  });
}

function bindCertDownload() {
  $("#download-badge").addEventListener("click", () => {
    if (!app.lastAssertion) return;
    const blob = new Blob([JSON.stringify(app.lastAssertion, null, 2)], {
      type: "application/json",
    });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "ekoia-open-badge-assertion.json";
    a.click();
    URL.revokeObjectURL(a.href);
  });
}

function bindLogout() {
  $("#btn-logout").addEventListener("click", () => {
    setUserId(null);
    showApp(false);
    $("#scanner-result").hidden = true;
    toast("Sesión local borrada (crea otro usuario para probar de nuevo)");
  });
}

async function initSession() {
  if (!app.userId) return;
  try {
    await api(`/api/users/${app.userId}/state`);
    showApp(true);
    setTab("scanner");
    await refreshState();
    await loadAlerts();
  } catch {
    setUserId(null);
    showApp(false);
  }
}

bindOnboard();
bindScanner();
bindTabs();
bindCertDownload();
bindLogout();
initSession();
