export const LS_KEY = "ekoia_user_id";

export const app = {
  userId: localStorage.getItem(LS_KEY),
  currentTab: "scanner",
  lastAssertion: null,
};

export function setUserId(id) {
  app.userId = id;
  if (id) localStorage.setItem(LS_KEY, id);
  else localStorage.removeItem(LS_KEY);
}

export function setLastAssertion(assertion) {
  app.lastAssertion = assertion;
}
