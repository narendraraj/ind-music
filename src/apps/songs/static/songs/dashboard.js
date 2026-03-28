document.addEventListener("DOMContentLoaded", () => {
  const toggle = document.querySelector("[data-js='toggle-details']");
  if (toggle) {
    toggle.addEventListener("click", (event) => {
      event.preventDefault();
      const target = document.querySelector(toggle.dataset.target);
      if (target) {
        target.classList.toggle("hidden");
      }
    });
  }
});
