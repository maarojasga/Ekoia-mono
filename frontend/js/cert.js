import { api } from "./api.js";
import { app, setLastAssertion } from "./state.js";
import { $ } from "./ui.js";

export async function loadCert() {
  const box = $("#cert-box");
  const dl = $("#download-badge");
  try {
    const assertion = await api(`/api/users/${app.userId}/certificate`);
    setLastAssertion(assertion);
    box.textContent = JSON.stringify(assertion, null, 2);
    dl.hidden = false;
  } catch {
    setLastAssertion(null);
    box.textContent =
      "Aún no tienes el Open Badge. Completa 3+ misiones con 2 habilidades distintas, o alcanza 400 EkoPuntos.";
    dl.hidden = true;
  }
}
