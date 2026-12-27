// Visitor stats (goatcounter.com, no cookies): views of each page, plus clicks on the links in CLICKS.
// A deck opened in the finder (#id) counts under the same name as its own page (decks/name/).
// ?dontcount on any page leaves this browser out; ?docount puts it back.
(function () {
  var CLICKS = [
    [/^https:\/\/schlomorabinowitz\.github\.io\/bread\//, 'click-bread'],
    [/^https:\/\/ohcomeon\.org\//, 'click-ohcomeon'],
    [/^https:\/\/docs\.google\.com\/forms\//, 'click-send-us-a-note'],
    [/^https?:\/\/(?!schlomorabinowitz\.github\.io\/|docs\.google\.com\/forms\/|skfb\.ly\/|creativecommons\.org\/)/, 'click-to-maker-or-shop'],
  ];
  try {
    if (/[?&]dontcount\b/.test(location.search)) localStorage.setItem('skipgc', 't');
    if (/[?&]docount\b/.test(location.search)) localStorage.removeItem('skipgc');
  } catch (e) {}
  if (navigator.webdriver || location.hostname !== 'schlomorabinowitz.github.io') return;   // no automated browsers, no local copies

  // the same rule as slug() in tools/build-pages.py
  function slug(name) {
    return name.replace(/&amp;/g, '&').replace(/(\d)\.(?=\d)/g, '$1-').replace(/\(used\)|^The |['.!]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
  }
  function page() {
    var path = location.pathname.replace(/^\/first-deck/, '').replace(/index\.html$/, '') || '/';
    if (path !== '/') return path;
    var h = location.hash.slice(1), deck = typeof by === 'function' && by(h);   // by() finds a deck on the homepage
    return deck ? '/decks/' + slug(deck.name) + '/' : h === 'decks' ? '/decks/' : h === 'questions' ? '/questions' : h === 'fits' ? '/decks-that-fit' : '/';
  }
  var last = page();
  window.goatcounter = { path: page };
  addEventListener('hashchange', function () {   // the homepage changes view without loading a new page
    var now = page();
    if (now === last) return;
    last = now;
    if (window.goatcounter.count) window.goatcounter.count({ referrer: function () { return ''; } });
  });
  function onClick(e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || e.button === 2 || !window.goatcounter.count) return;
    CLICKS.forEach(function (c) {
      if (c[0].test(a.href)) window.goatcounter.count({ event: true, path: function () { return c[1]; }, title: c[1], referrer: page });
    });
  }
  document.addEventListener('click', onClick, true);
  document.addEventListener('auxclick', onClick, true);
  var s = document.createElement('script');
  s.async = true; s.src = 'https://gc.zgo.at/count.js';
  s.setAttribute('data-goatcounter', 'https://firstdeck.goatcounter.com/count');
  document.head.appendChild(s);
})();
