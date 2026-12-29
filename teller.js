/* Bezoekersteller (GoatCounter): geen cookies, geen persoonsgegevens.
   Eigen bezoeken niet meetellen: open de site een keer met ?tel-mij-niet (weer aanzetten: ?tel-mij-wel). */
(() => {
  const DOEL = "https://studiorobi.goatcounter.com/count";
  if (!/(^|\.)studiorobi\.(nl|de)$/.test(location.hostname) || navigator.webdriver) return;
  let uit = false;
  try {
    if (/[?&]tel-mij-niet\b/.test(location.search)) localStorage.setItem("tel-mij-niet", "1");
    if (/[?&]tel-mij-wel\b/.test(location.search)) localStorage.removeItem("tel-mij-niet");
    uit = localStorage.getItem("tel-mij-niet") === "1";
  } catch (_) {}
  if (uit) return;
  const stuur = (p, t, extra) => {
    const q = new URLSearchParams({ p, t, ...extra, rnd: Math.random().toString(36).slice(2, 8) });
    const url = DOEL + "?" + q;
    if (!(navigator.sendBeacon && navigator.sendBeacon(url))) new Image().src = url;
  };
  const eigen = r => { try { return /(^|\.)studiorobi\.(nl|de)$/.test(new URL(r).hostname); } catch (_) { return true; } };
  const bezoek = () => {
    const r = document.referrer, x = {};
    if (r && !eigen(r)) x.r = r.split("?")[0];
    const utm = [...new URLSearchParams(location.search)].filter(([k]) => /^utm_/.test(k));
    if (utm.length) x.q = "?" + new URLSearchParams(utm);
    stuur(location.pathname, document.title, x);
  };
  // even wachten: wie wordt doorgestuurd naar zijn eigen taal, telt zo maar een keer
  const start = () => setTimeout(bezoek, 900);
  if (document.visibilityState === "visible") start();
  else document.addEventListener("visibilitychange", start, { once: true });
  // acties: aanvraag verstuurd, klik op WhatsApp, telefoon of e-mail
  const actie = window.telActie = (naam, titel) => stuur(naam, titel, { e: "true" });
  document.addEventListener("click", ev => {
    const a = ev.target.closest && ev.target.closest("a[href]"); if (!a) return;
    const h = a.getAttribute("href");
    if (/^https:\/\/wa\.me\//.test(h)) actie("klik-whatsapp", "Klik op WhatsApp");
    else if (/^tel:/.test(h)) actie("klik-telefoon", "Klik op telefoonnummer");
    else if (/^mailto:/.test(h)) actie("klik-email", "Klik op e-mailadres");
  }, true);
})();
