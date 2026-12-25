// filter the list of tags while typing
document.addEventListener("DOMContentLoaded", function () {
  const input = document.querySelector(".filterinput");
  const tags = document.querySelectorAll(".list-of-tags .tag");

  input.addEventListener("input", function () {
    const filter = input.value.trim().toLowerCase();
    tags.forEach(function (tag) {
      tag.style.display = tag.textContent.toLowerCase().includes(filter) ? "" : "none";
    });
  });

  // there is nothing to submit, enter should not reload the page
  input.form.addEventListener("submit", function (event) {
    event.preventDefault();
  });
});
