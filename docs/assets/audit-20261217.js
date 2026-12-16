(function () {
  var b = document.body, cur = b.dataset.cur, a = +b.dataset.a, t = +b.dataset.b, fr = b.dataset.lang === 'fr';
  function fmt(n) { var s = Math.round(n).toLocaleString(fr ? 'fr-FR' : 'en-GB'); return fr ? s + ' ' + cur : cur + s; }
  var input = document.querySelector('.calc input');
  function calc() {
    var rev = +input.value, d = t - a;
    document.querySelector('.rev').textContent = fmt(rev) + (fr ? ' par mois' : ' a month');
    document.querySelector('.gain').textContent = d > 0 ? '+' + fmt(rev * d * 0.05) + (fr ? ' à ' : ' to ') + fmt(rev * d * 0.09) + (fr ? ' par mois' : ' a month') : '';
  }
  if (input) { input.addEventListener('input', calc); calc(); }
  var btn = document.querySelector('.btn2');
  if (btn) btn.addEventListener('click', function () {
    var c = document.querySelector('.copied');
    function show(full) { c.hidden = false; if (full) c.textContent = btn.dataset.prompt; }
    try { navigator.clipboard.writeText(btn.dataset.prompt).then(function () { show(false); }, function () { show(true); }); } catch (e) { show(true); }
  });
  // One visit per page view for the outreach pilot tracker. No cookies, no identifiers beyond the page's own id.
  try {
    var qa = /BabyRockQA|HeadlessChrome/.test(navigator.userAgent) || /[?&](qa|preview)=/.test(location.search);
    if (!qa && !navigator.globalPrivacyControl && b.dataset.p) {
      var send = function () {
        fetch('https://app.babyrock.ai/api/outreach-pilot/visit', { method: 'POST', body: new URLSearchParams({ p: b.dataset.p }), keepalive: true, credentials: 'omit', mode: 'cors' }).catch(function () {});
      };
      if (document.visibilityState === 'visible') send();
      else document.addEventListener('visibilitychange', function once() { if (document.visibilityState === 'visible') { document.removeEventListener('visibilitychange', once); send(); } });
    }
  } catch (e) {}
})();
