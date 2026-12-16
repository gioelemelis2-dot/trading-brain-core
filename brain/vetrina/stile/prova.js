/* Prova incorporata: riempie ogni [data-numero] dal file dei numeri e gli attacca la provenienza.
   Non legge dati di mercato; non scarica nulla. In stampa i numeri diventano note in fondo. */
(function () {
  var N = window.NUMERI; if (!N) return;
  var elenco = []; var visti = {};
  document.querySelectorAll("[data-numero]").forEach(function (el) {
    var id = el.getAttribute("data-numero"); var v = N.voci[id];
    if (!v) { el.textContent = "?"; el.title = "numero mancante nel file dei numeri: " + id; return; }
    if (!visti[id]) { elenco.push(v); visti[id] = elenco.length; }
    var n = visti[id];
    var b = document.createElement("button");
    b.className = "numero"; b.type = "button"; b.setAttribute("aria-expanded", "false"); b.setAttribute("data-nota", n);
    var pid = "prov-" + id + "-" + Math.random().toString(36).slice(2, 7);
    b.innerHTML = v.valore + '<span class="provenienza" role="note" id="' + pid + '"><b>[' + v.classe + ']</b> ' + v.testo +
      '.<br>Fonte: ' + v.fonte + '.<br>Data ' + v.data + ', commit <span class="impronta">' + v.commit +
      '</span>.<br>Controllo: ' + v.controllo + '.</span>';
    b.setAttribute("aria-describedby", pid);
    b.addEventListener("click", function () { b.setAttribute("aria-expanded", b.getAttribute("aria-expanded") === "true" ? "false" : "true"); });
    b.addEventListener("keydown", function (e) { if (e.key === "Escape") b.setAttribute("aria-expanded", "false"); });
    el.replaceWith(b);
  });
  var f = document.getElementById("fonti");
  if (f && elenco.length) {
    f.innerHTML = "<h2>Fonti dei numeri</h2><ol>" + elenco.map(function (v) {
      return "<li>[" + v.classe + "] " + v.testo + ": " + v.fonte + "; " + v.data + ", commit " + v.commit + ".</li>";
    }).join("") + "</ol><p>Numeri aggiornati al " + N.aggiornati + ".</p>";
  }
})();
