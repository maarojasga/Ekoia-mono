import { api } from "./api.js";
import { setUserId } from "./state.js";
import { refreshState, setTab, showApp, toast, $ } from "./ui.js";

export function bindOnboard() {
  $("#form-onboard").addEventListener("submit", async (ev) => {
    ev.preventDefault();
    const fd = new FormData(ev.target);
    const body = Object.fromEntries(fd.entries());
    body.sustainability_interest = Number(body.sustainability_interest || 4);
    try {
      const res = await api("/api/users", { method: "POST", body: JSON.stringify(body) });
      setUserId(res.user_id);
      showApp(true);
      await refreshState();
      setTab("scanner");
      toast(res.message);
    } catch (e) {
      toast(e.message);
    }
  });
}
