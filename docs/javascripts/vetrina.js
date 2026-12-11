/*
 * Modalità di modifica della vetrina (voce 43 della roadmap di my-cv).
 *
 * Attiva soltanto quando la pagina riceve window.VETRINA dal hook hooks/vetrina.py, cioè con
 * VETRINA_MODIFICA=1 e `mkdocs serve` in locale: nella build pubblica questo script non fa niente.
 * Accanto a ogni collegamento a una pagina di progetto aggiunge due comandi, la stella (preferito)
 * e l'occhio (oscurato); un pannello in basso a destra scarica il file data/vetrina.json
 * aggiornato, da salvare nel repository e committare a mano. La selezione in corso resta nel
 * localStorage del browser finché non la si scarica o la si azzera.
 */
(function () {
  "use strict";

  var SEZIONI = ["personal", "company", "academic", "courses"];
  var CHIAVE = "vetrina-bozza";
  var NOTA = "Selezione pubblica della vetrina, scritta dalla modalità di modifica del sito (VETRINA_MODIFICA=1 con mkdocs serve) e committata a mano. Identificativi nella forma <sezione>/<slug>, per esempio personal/my-wedding-day o company/translation-service-portal. Un progetto oscurato non viene generato in nessuna lingua e sparisce da indici, menu, ricerca e collegamenti; un preferito porta la stella e compare in testa alla pagina d'ingresso.";

  function identificativo(href) {
    var url;
    try { url = new URL(href, window.location.href); } catch (e) { return null; }
    if (url.origin !== window.location.origin) return null;
    var parti = url.pathname.replace(/\/index\.html$/, "/").split("/").filter(Boolean);
    for (var i = 0; i < parti.length - 1; i++) {
      if (SEZIONI.indexOf(parti[i]) >= 0 && i === parti.length - 2 && parti[i + 1] !== "index.html") {
        return parti[i] + "/" + parti[i + 1];
      }
    }
    return null;
  }

  function carica() {
    var salvata = window.localStorage.getItem(CHIAVE);
    if (salvata) {
      try { return JSON.parse(salvata); } catch (e) { /* bozza illeggibile: si riparte dal file */ }
    }
    return { preferiti: window.VETRINA.dati.preferiti.slice(), oscurati: window.VETRINA.dati.oscurati.slice() };
  }

  function salva(stato) {
    window.localStorage.setItem(CHIAVE, JSON.stringify(stato));
  }

  function alterna(lista, ident) {
    var i = lista.indexOf(ident);
    if (i >= 0) { lista.splice(i, 1); } else { lista.push(ident); }
  }

  function aggiorna(stato) {
    document.querySelectorAll("[data-vetrina-id]").forEach(function (nodo) {
      var ident = nodo.getAttribute("data-vetrina-id");
      var stella = nodo.querySelector(".vetrina-stella");
      var occhio = nodo.querySelector(".vetrina-occhio");
      var preferito = stato.preferiti.indexOf(ident) >= 0;
      var oscurato = stato.oscurati.indexOf(ident) >= 0;
      stella.textContent = preferito ? "★" : "☆";
      stella.setAttribute("aria-pressed", String(preferito));
      occhio.textContent = oscurato ? "◌" : "◉";
      occhio.setAttribute("aria-pressed", String(oscurato));
      var riga = nodo.closest("tr, li") || nodo;
      riga.classList.toggle("vetrina-oscurato", oscurato);
    });
    var conta = document.querySelector(".vetrina-conta");
    if (conta) {
      conta.textContent = stato.preferiti.length + " preferiti, " + stato.oscurati.length + " oscurati";
    }
  }

  function pannello(stato) {
    var vecchio = document.querySelector(".vetrina-pannello");
    if (vecchio) vecchio.remove();
    var box = document.createElement("div");
    box.className = "vetrina-pannello";
    box.innerHTML = '<strong>Modifica della vetrina</strong><span class="vetrina-conta"></span>' +
      '<button type="button" class="vetrina-scarica">Scarica vetrina.json</button>' +
      '<button type="button" class="vetrina-azzera">Riparti dal file</button>' +
      '<small>Salva il file in data/vetrina.json e committalo.</small>';
    box.querySelector(".vetrina-scarica").addEventListener("click", function () {
      var contenuto = JSON.stringify({ _nota: NOTA, preferiti: stato.preferiti, oscurati: stato.oscurati }, null, 2) + "\n";
      var blob = new Blob([contenuto], { type: "application/json" });
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "vetrina.json";
      a.click();
      URL.revokeObjectURL(a.href);
    });
    box.querySelector(".vetrina-azzera").addEventListener("click", function () {
      window.localStorage.removeItem(CHIAVE);
      window.location.reload();
    });
    document.body.appendChild(box);
  }

  function avvia() {
    if (!window.VETRINA || !window.VETRINA.modifica) return;
    var stato = carica();
    document.querySelectorAll(".md-content article a[href]").forEach(function (a) {
      var ident = identificativo(a.getAttribute("href"));
      if (!ident || a.closest(".vetrina-comandi")) return;
      if (!a.closest("td, li")) return;
      var comandi = document.createElement("span");
      comandi.className = "vetrina-comandi";
      comandi.setAttribute("data-vetrina-id", ident);
      comandi.innerHTML = '<button type="button" class="vetrina-stella" title="Preferito"></button>' +
        '<button type="button" class="vetrina-occhio" title="Oscurato"></button>';
      comandi.querySelector(".vetrina-stella").addEventListener("click", function () {
        alterna(stato.preferiti, ident); salva(stato); aggiorna(stato);
      });
      comandi.querySelector(".vetrina-occhio").addEventListener("click", function () {
        alterna(stato.oscurati, ident); salva(stato); aggiorna(stato);
      });
      a.insertAdjacentElement("afterend", comandi);
    });
    pannello(stato);
    aggiorna(stato);
  }

  if (typeof document$ !== "undefined" && document$.subscribe) {
    document$.subscribe(avvia);
  } else {
    document.addEventListener("DOMContentLoaded", avvia);
  }
})();
