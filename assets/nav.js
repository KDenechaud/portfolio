// Menu mobile uniquement. Le site fonctionne entièrement sans JavaScript.
(function () {
  var b = document.getElementById("burger"), n = document.getElementById("nav");
  if (!b || !n) return;
  b.addEventListener("click", function () {
    var open = n.classList.toggle("open");
    b.setAttribute("aria-expanded", String(open));
  });
})();
