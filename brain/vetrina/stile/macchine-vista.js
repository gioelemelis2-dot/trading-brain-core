/* Mostra gli stati delle macchine dal file dati/macchine.js: imposta il simbolo di maturità
   su ogni [data-macchina] del disegno e compila l'elenco #elenco-macchine. Nessun dato di mercato. */
(function () {
  var M = window.MACCHINE; if (!M) return;
  document.querySelectorAll("[data-macchina]").forEach(function (g) {
    var v = M.voci[g.getAttribute("data-macchina")]; if (!v) return;
    g.classList.add("st-" + v.stato);
    var u = g.querySelector("use.simbolo"); if (u) u.setAttribute("href", "#m-" + v.stato);
    var t = g.querySelector("title"); if (t) t.textContent = v.nome + ": " + M.livelli[v.stato] + ". " + v.nota + ".";
  });
  var el = document.getElementById("elenco-macchine"); if (!el) return;
  var righe = Object.keys(M.voci).map(function (k) {
    var v = M.voci[k];
    return '<tr><td><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><use href="#m-' + v.stato + '"/></svg></td>' +
      '<th scope="row">' + v.nome + '</th><td>' + v.cosa + '.</td><td><b>' + M.livelli[v.stato] + '</b><br>' + v.nota + '</td>' +
      '<td class="fonte">' + v.fonte + '<br>' + v.data + ', commit <span class="impronta">' + v.commit + '</span></td></tr>';
  }).join("");
  el.innerHTML = '<table class="macchine"><caption>Le macchine, il loro stato e la fonte (stati al ' + M.aggiornate + ')</caption>' +
    '<thead><tr><th scope="col"><span class="salta-vis">Simbolo</span></th><th scope="col">Macchina</th><th scope="col">Che cosa fa</th><th scope="col">Stato</th><th scope="col">Fonte</th></tr></thead><tbody>' + righe + '</tbody></table>';
})();
