(function () {
  'use strict';

  // ---- Theme toggle (stored per viewer, safe if storage is blocked)
  var themeBtn = document.getElementById('theme');
  if (themeBtn) themeBtn.addEventListener('click', function () {
    var next = document.documentElement.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
    document.documentElement.setAttribute('data-theme', next);
    try { localStorage.setItem('collex-theme', next); } catch (e) {}
  });

  // ---- Mobile menu
  var header = document.querySelector('.site-header'), burger = document.getElementById('burger');
  function setMenu(open) {
    header.classList.toggle('open', open);
    document.body.classList.toggle('menu-open', open);
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  }
  if (burger) {
    burger.addEventListener('click', function () { setMenu(!header.classList.contains('open')); });
    document.querySelectorAll('#nav a').forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
    document.addEventListener('click', function (e) { if (header.classList.contains('open') && !header.contains(e.target)) setMenu(false); });
    window.addEventListener('resize', function () { if (innerWidth > 760) setMenu(false); });
  }
  // Docs sidebar starts collapsed on small screens
  var sideDetails = document.querySelector('.side-toggle');
  if (sideDetails && window.matchMedia && matchMedia('(max-width: 900px)').matches) sideDetails.removeAttribute('open');

  // ---- Copy buttons on code blocks
  document.querySelectorAll('.prose pre').forEach(function (pre) {
    var b = document.createElement('button');
    b.className = 'copy'; b.type = 'button'; b.textContent = 'Copy';
    b.addEventListener('click', function () {
      var t = pre.querySelector('code') ? pre.querySelector('code').innerText : pre.innerText;
      (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function () {
        b.textContent = 'Copied'; setTimeout(function () { b.textContent = 'Copy'; }, 1500);
      }).catch(function () { b.textContent = 'Press Ctrl+C'; });
    });
    pre.appendChild(b);
  });

  // ---- Command finder
  var dataEl = document.getElementById('cmd-data');
  if (dataEl) (function () {
    var cmds = JSON.parse(dataEl.textContent);
    var q = document.getElementById('q'), list = document.getElementById('results'), count = document.getElementById('count');
    var chips = document.querySelectorAll('.chip'), cat = '';
    function render() {
      var words = q.value.trim().toLowerCase().replace(/^[!?.]/, '').split(/\s+/).filter(Boolean);
      var out = cmds.filter(function (c) {
        if (cat && c.category !== cat) return false;
        var hay = (c.name + ' ' + c.aliases.join(' ') + ' ' + c.summary + ' ' + c.category).toLowerCase();
        return words.every(function (w) { return hay.indexOf(w) !== -1; });
      });
      list.innerHTML = '';
      out.slice(0, 60).forEach(function (c) {
        var li = document.createElement('li'), btn = document.createElement('button');
        btn.className = 'res'; btn.type = 'button'; btn.title = 'Copy ' + c.usage;
        var left = document.createElement('span');
        var b = document.createElement('b'); b.textContent = '!' + c.name;
        var s = document.createElement('small');
        s.textContent = c.summary + (c.aliases.length ? ' Aliases: ' + c.aliases.join(', ') : '');
        left.appendChild(b); left.appendChild(s);
        var tag = document.createElement('span'); tag.className = 'tag'; tag.textContent = 'Copy example';
        btn.appendChild(left); btn.appendChild(tag);
        btn.addEventListener('click', function () {
          if (navigator.clipboard) navigator.clipboard.writeText(c.usage).then(function () {
            tag.textContent = 'Copied'; setTimeout(function () { tag.textContent = 'Copy example'; }, 1400);
          });
        });
        li.appendChild(btn); list.appendChild(li);
      });
      count.textContent = out.length + (out.length === 1 ? ' command' : ' commands') + (out.length > 60 ? ' (showing 60)' : '');
    }
    q.addEventListener('input', render);
    chips.forEach(function (ch) {
      ch.addEventListener('click', function () {
        chips.forEach(function (x) { x.classList.remove('on'); });
        ch.classList.add('on'); cat = ch.getAttribute('data-cat'); render();
      });
    });
    render();
  })();

})();
