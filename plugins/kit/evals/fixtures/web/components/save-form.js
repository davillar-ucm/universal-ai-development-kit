export function saveForm(form, address, message) {
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const body = JSON.stringify(Object.fromEntries(new FormData(form)));
    const response = await fetch(address, { method: "POST", body });
    message.textContent = response.ok ? "Saved" : "It could not be saved";
  });
}
