(function () {
  'use strict';

  // ---- Theme toggle (stored per viewer, safe if storage is blocked)
  var themeBtn = document.getElementById('theme');
  if (themeBtn) themeBtn.addEventListener('click', function () {
    var next = document.documentElement.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
    document.documentElement.setAttribute('data-theme', next);
    try { localStorage.setItem('collex-theme', next); } catch (e) {}
  });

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

  // ---- Chat demo: a user runs commands and Collex answers
  var msgs = document.getElementById('dc-msgs');
  if (!msgs) return;
  var inputEl = document.getElementById('dc-text'), typing = document.getElementById('dc-typing');
  var tabs = document.querySelectorAll('.dc-tabs button');
  var USER = 'modder';
  var ICON = {
    file: '<svg width="30" height="34" viewBox="0 0 24 28" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" d="M4 2h10l6 6v18H4z"/><path fill="none" stroke="currentColor" stroke-width="1.8" d="M14 2v6h6"/></svg>',
    img: '<svg width="30" height="34" viewBox="0 0 24 28" aria-hidden="true"><rect x="3" y="4" width="18" height="20" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="9" cy="11" r="2" fill="currentColor"/><path d="M4 22l5-6 4 4 3-3 4 5" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'
  };
  var SCENES = [
    [
      { who: 'user', text: '!find shelly geo' },
      { who: 'bot', embed: { title: 'Search results: shelly geo', items: ['shelly_geo.glb', 'shelly_redux_geo.glb'], foot: 'Executed by ' + USER + ' | send a result with !send <number>' } },
      { who: 'user', text: '!send 1' },
      { who: 'bot', text: 'Here is your file.', file: { name: 'shelly_geo.glb', icon: 'file' } }
    ],
    [
      { who: 'user', file: { name: 'shelly_geo.glb', icon: 'file' } },
      { who: 'user', text: '!glb2fbx', reply: USER },
      { who: 'bot', text: 'Converted GLB to FBX.', file: { name: 'shelly_geo.fbx', icon: 'file' }, foot: 'Executed by ' + USER }
    ],
    [
      { who: 'user', text: '!faceraw colette' },
      { who: 'bot', text: 'Transparent face cutout ready.', file: { name: 'colette.png', icon: 'img' }, foot: 'Executed by ' + USER }
    ]
  ];
  var BOT_AV = '<img src="' + (document.querySelector('link[rel=icon]') || { href: '' }).getAttribute('href') + '" alt="">';
  var token = 0, minute = 12, shown = false, visible = true;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  function sleep(ms, t) { return new Promise(function (r) { setTimeout(function () { r(t === token); }, ms); }); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function time() { minute++; return 'Today at 4:' + (minute < 10 ? '0' : '') + minute + ' PM'; }

  function fileHtml(f) {
    return '<div class="file">' + ICON[f.icon] + '<div><a href="#" tabindex="-1">' + esc(f.name) + '</a><small>Attachment</small></div></div>';
  }
  function msgHtml(s) {
    var bot = s.who === 'bot';
    var body = '';
    body = '<div class="mh"><b>' + (bot ? 'Collex' : USER) + '</b>' + (bot ? '<span class="tag">BOT</span>' : '') + '<time>' + time() + '</time></div>';
    if (s.reply) body = '<div class="rep"><span>Replying to <b>' + esc(s.reply) + '</b> shelly_geo.glb</span></div>' + body;
    if (s.text) body += '<div class="mt">' + (/^[!]/.test(s.text) ? '<code>' + esc(s.text) + '</code>' : esc(s.text)) + '</div>';
    if (s.embed) {
      body += '<div class="emb"><h4>' + esc(s.embed.title) + '</h4><ol>' + s.embed.items.map(function (i) { return '<li>' + esc(i) + '</li>'; }).join('') + '</ol><div class="ft">' + esc(s.embed.foot) + '</div></div>';
    }
    if (s.file) body += fileHtml(s.file);
    if (s.foot && !s.embed) body += '<div class="emb ft-only" style="border-left-color:var(--green);margin-top:6px;padding:6px 10px"><div class="ft" style="margin:0">' + esc(s.foot) + '</div></div>';
    var av = bot ? '<div class="av bot">' + BOT_AV + '</div>' : '<div class="av" style="background:#e07a5f">M</div>';
    return '<div class="m">' + av + '<div class="mb">' + body + '</div></div>';
  }
  function append(s) {
    msgs.insertAdjacentHTML('beforeend', msgHtml(s));
    while (msgs.children.length > 5) msgs.removeChild(msgs.firstChild);
  }
  function showStatic(i) {
    msgs.innerHTML = ''; inputEl.textContent = ''; typing.classList.remove('on'); minute = 12;
    SCENES[i].forEach(append);
  }

  async function play(i) {
    var t = ++token;
    while (t === token) {
      msgs.innerHTML = ''; inputEl.textContent = ''; minute = 12;
      if (!(await sleep(500, t))) return;
      for (var k = 0; k < SCENES[i].length; k++) {
        var s = SCENES[i][k];
        while (!visible) { if (!(await sleep(400, t))) return; }
        if (s.who === 'user') {
          if (s.text) {
            for (var c = 1; c <= s.text.length; c++) {
              inputEl.textContent = s.text.slice(0, c);
              if (!(await sleep(55 + Math.random() * 45, t))) return;
            }
            if (!(await sleep(350, t))) return;
          } else if (!(await sleep(500, t))) return;
          inputEl.textContent = '';
          append(s);
          if (!(await sleep(450, t))) return;
        } else {
          typing.classList.add('on');
          if (!(await sleep(1000, t))) return;
          typing.classList.remove('on');
          append(s);
          if (!(await sleep(1100, t))) return;
        }
      }
      if (!(await sleep(3800, t))) return;
    }
  }

  function select(i) {
    tabs.forEach(function (b, n) { b.classList.toggle('on', n === i); b.setAttribute('aria-selected', n === i ? 'true' : 'false'); });
    token++;
    if (reduce) showStatic(i); else play(i);
  }
  tabs.forEach(function (b, n) { b.addEventListener('click', function () { select(n); }); });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (e) { visible = e[0].isIntersecting; }, { threshold: 0.2 }).observe(document.getElementById('dc'));
  }
  select(0);
})();
