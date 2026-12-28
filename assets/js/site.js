(() => {
  const root = document.documentElement;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Theme: light first, remembered, and the new theme grows from the button. */
  const showTheme = () => {
    const dark = root.classList.contains('dark');
    $$('[data-theme-toggle]').forEach((b) => b.setAttribute('aria-pressed', dark));
    $('meta[name="theme-color"]')?.setAttribute('content', dark ? '#0a0a0a' : '#f4f1ea');
  };
  $$('[data-theme-toggle]').forEach((b) =>
    b.addEventListener('click', () => {
      const flip = () => {
        const dark = root.classList.toggle('dark');
        try { localStorage.setItem('theme', dark ? 'dark' : 'light'); } catch {}
        showTheme();
      };
      if (!document.startViewTransition || calm()) return flip();
      const r = b.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
      root.style.setProperty('--vt-x', `${x}px`);
      root.style.setProperty('--vt-y', `${y}px`);
      root.style.setProperty('--vt-r', `${Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y))}px`);
      document.startViewTransition(flip);
    }),
  );
  showTheme();

  /* Header slides away on scroll down on small screens. */
  const header = $('[data-site-header]');
  let lastY = scrollY;
  addEventListener('scroll', () => {
    const d = scrollY - lastY;
    if (Math.abs(d) < 8) return;
    header.dataset.hidden = innerWidth < 1024 && scrollY > 120 && d > 0;
    lastY = scrollY;
  }, { passive: true });
  header.addEventListener('focusin', () => (header.dataset.hidden = false));

  /* Hovering a control fills it with one of the four accents, never the same twice in a row, as on the portfolio. */
  const accents = [['primary', 'on-primary', 'primary'], ['block-yellow', 'on-block', 'on-block'], ['block-orange', 'on-block', 'on-block'], ['block-green', 'on-block', 'on-block']];
  let last = -1;
  addEventListener('pointerover', (e) => {
    const el = e.target.closest?.('.hover-fill');
    if (!el || el.contains(e.relatedTarget)) return;
    const pool = accents.map((_, i) => i).filter((i) => i !== last && !(i === 0 && el.classList.contains('hover-fill-no-primary')));
    last = pool[Math.floor(Math.random() * pool.length)];
    ['--hv', '--on-hv', '--hv-border'].forEach((name, i) => el.style.setProperty(name, `var(--${accents[last][i]})`));
  }, { passive: true });

  /* Back to top. The focus goes to the page, because the button hides again. */
  const toTop = $('[data-to-top]');
  const showTop = () => (toTop.hidden = scrollY <= 520);
  addEventListener('scroll', showTop, { passive: true });
  showTop();
  toTop.addEventListener('click', () => {
    $('#main').focus({ preventScroll: true });
    scrollTo({ top: 0 });
  });

  /* Pictures in a guide open larger. */
  const shots = $$('.prose figure img');
  if (shots.length) {
    const box = document.createElement('dialog'), close = document.createElement('button'), pan = document.createElement('div');
    const big = document.createElement('img'), text = document.createElement('p');
    box.className = 'viewer'; box.setAttribute('aria-label', 'Picture');
    close.type = 'button'; close.className = 'btn label hover-fill'; close.dataset.close = ''; close.textContent = 'Close';
    pan.className = 'viewer-pan'; pan.tabIndex = 0; pan.setAttribute('role', 'group'); pan.setAttribute('aria-label', 'Picture, scroll to see all of it');
    pan.append(big); box.append(close, pan, text); document.body.append(box);
    pan.addEventListener('click', (e) => e.target === pan && box.close());
    shots.forEach((img) => {
      const b = document.createElement('button'), tip = document.createElement('span');
      b.type = 'button'; b.className = 'zoom'; b.setAttribute('aria-haspopup', 'dialog');
      b.setAttribute('aria-label', `Enlarge: ${img.alt}`);
      tip.className = 'label'; tip.textContent = 'Enlarge';
      img.replaceWith(b); b.append(img, tip);
      b.addEventListener('click', () => {
        big.src = img.src; big.alt = img.alt;
        big.width = img.getAttribute('width'); big.height = img.getAttribute('height');
        box.classList.toggle('wide', big.width > big.height);
        text.textContent = b.closest('figure').querySelector('figcaption')?.textContent || '';
        box.showModal();
      });
    });
  }

  /* Dialogs */
  const menu = $('[data-menu]'), search = $('[data-search]');
  /* The sidebar is in the page once. The menu borrows it and gives it back. */
  const nav = $('[data-nav]'), navHome = $('[data-nav-home]');
  $$('[data-menu-open]').forEach((b) => b.addEventListener('click', () => {
    $('[data-nav-slot]').append(nav);
    menu.showModal();
    $('[aria-current]', nav)?.scrollIntoView({ block: 'center', behavior: 'instant' });
  }));
  menu.addEventListener('close', async () => {
    await Promise.allSettled(menu.getAnimations().map((a) => a.finished));
    if (!menu.open) navHome.append(nav);
  });
  matchMedia('(min-width: 1024px)').addEventListener('change', (e) => e.matches && menu.close());
  $$('dialog').forEach((d) => {
    $$('[data-close]', d).forEach((b) => b.addEventListener('click', () => d.close()));
    d.addEventListener('click', (e) => e.target === d && d.close());
  });
  menu.addEventListener('click', (e) => e.target.closest('a') && menu.close());

  /* Sidebar tree: open and close, and remember it. */
  nav.addEventListener('click', (e) => {
    if (!nav.classList.contains('moves')) {
      nav.classList.add('moves');
      // Resolve the initial layout before the first branch changes height.
      nav.getBoundingClientRect();
    }
    const b = e.target.closest('.nav-toggle');
    if (!b) return;
    const open = b.getAttribute('aria-expanded') !== 'true';
    b.setAttribute('aria-expanded', open);
    document.getElementById(b.getAttribute('aria-controls')).hidden = !open;
  });
  nav.addEventListener('toggle', () => {
    const closed = $$('[data-group]:not([open])', nav).map((d) => d.dataset.group);
    try { localStorage.setItem('nav-closed', JSON.stringify(closed)); } catch {}
  }, true);
  addEventListener('pagehide', () => { try { sessionStorage.setItem('nav-y', nav.scrollTop); } catch {} });
  $$('.toc-inline a').forEach((a) => a.addEventListener('click', () => (a.closest('details').open = false)));

  /* Search. The index is loaded the first time somebody opens it. */
  const input = $('#q'), list = $('#results'), note = $('[data-search-note]');
  const base = window.SITE_BASE || '';
  let loading;
  const load = () =>
    (loading ??= window.DOCS_INDEX
      ? Promise.resolve()
      : new Promise((ok, no) => {
          const s = document.createElement('script');
          s.src = `${base}/assets/js/search-index.js`;
          s.onload = ok;
          s.onerror = () => { loading = undefined; no(); };
          document.head.append(s);
        }));
  const mark = (text, words) => {
    const out = document.createDocumentFragment();
    if (!words.length) { out.append(text); return out; }
    const re = new RegExp(`(${words.map((w) => w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|')})`, 'gi');
    text.split(re).forEach((part, i) => {
      if (i % 2) { const m = document.createElement('mark'); m.textContent = part; out.append(m); }
      else out.append(part);
    });
    return out;
  };
  const show = (d, words, part) => {
    const li = document.createElement('li'), a = document.createElement('a');
    const name = document.createElement('span'), title = document.createElement('b'), text = document.createElement('span');
    a.href = base + d.u + (part?.i ? `#${part.i}` : '');
    name.className = 'label'; name.textContent = part?.i && d.t !== d.p ? `${d.p} / ${d.t}` : part?.i || d.t !== d.p ? d.p : '';
    title.append(mark(part?.h || d.t, words));
    const cut = (s, n) => (s.length > n ? `${s.slice(0, s.lastIndexOf(' ', n))} …` : s);
    const body = part?.x || '', at = words.length ? body.toLowerCase().indexOf(words.find((w) => body.toLowerCase().includes(w))) : -1;
    text.className = 'snip';
    const from = at > 50 ? body.lastIndexOf(' ', at - 50) + 1 : 0;
    text.append(mark(at < 0 ? (part?.i && body ? cut(body, 160) : d.d) : `${from ? '… ' : ''}${cut(body.slice(from), at - from + 110)}`, words));
    if (name.textContent) a.append(name);
    a.append(title, text);
    li.append(a);
    list.append(li);
  };
  const run = () => {
    const words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    list.replaceChildren();
    if (!window.DOCS_INDEX) return;
    list.scrollTop = 0;
    if (!words.length) {
      note.textContent = 'Type a project, a command or an error, or pick a project.';
      return window.DOCS_INDEX.filter((d) => d.r).forEach((d) => show(d, words));
    }
    const hits = window.DOCS_INDEX.map((d) => {
      const t = d.t.toLowerCase(), p = d.p.toLowerCase(), s = d.d.toLowerCase(), x = d.s.map((o) => `${o.h} ${o.x}`).join(' ').toLowerCase();
      let score = 0;
      for (const w of words) {
        const n = (p.startsWith(w) ? 12 : p.includes(w) ? 6 : 0) + (t.includes(w) ? 8 : 0) + (s.includes(w) ? 4 : 0) + Math.min(3, x.split(w).length - 1);
        if (!n) return null;
        score += n;
      }
      /* Go to the section that holds the words, unless the name of the page already does. */
      const worth = (o) => words.reduce((sum, w) => sum + (o.h.toLowerCase().includes(w) ? 3 : 0) + (o.x.toLowerCase().includes(w) ? 2 : 0), 0);
      const part = words.every((w) => t.includes(w) || p.includes(w)) ? undefined : d.s.reduce((a, b) => (worth(b) > worth(a) ? b : a));
      return { d, score, part };
    }).filter(Boolean).sort((a, b) => b.score - a.score).slice(0, 12);
    note.textContent = hits.length ? `${hits.length} ${hits.length === 1 ? 'page' : 'pages'}` : 'Nothing found. Try one shorter word.';
    for (const { d, part } of hits) show(d, words, part);
  };
  const openSearch = () => {
    if (menu.open) menu.close();
    if (!search.open) search.showModal();
    input.focus();
    input.select();
    note.textContent = 'Loading…';
    load().then(run, () => (note.textContent = 'Search could not load. Check your connection and open it again.'));
  };
  $$('[data-search-open]').forEach((b) => b.addEventListener('click', openSearch));
  input.addEventListener('input', run);
  search.addEventListener('keydown', (e) => {
    const links = $$('a', list), i = links.indexOf(document.activeElement);
    if (e.key === 'ArrowDown') { e.preventDefault(); links[Math.min(i + 1, links.length - 1)]?.focus(); }
    if (e.key === 'ArrowUp') { e.preventDefault(); i > 0 ? links[i - 1].focus() : input.focus(); }
    if (e.key === 'Enter' && document.activeElement === input) links[0]?.click();
  });
  list.addEventListener('click', (e) => e.target.closest('a') && search.close());
  addEventListener('keydown', (e) => {
    const typing = /^(input|textarea|select)$/i.test(e.target.tagName);
    if ((e.key === '/' && !typing && !e.ctrlKey && !e.metaKey && !e.altKey) || (e.key.toLowerCase() === 'k' && (e.ctrlKey || e.metaKey))) {
      e.preventDefault();
      openSearch();
    }
  });

  /* Copy buttons */
  const copies = (b, text) => {
    const word = b.textContent;
    b.addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(text()); b.textContent = 'Copied'; b.classList.add('done'); }
      catch { b.textContent = 'Select it to copy'; }
      setTimeout(() => { b.textContent = word; b.classList.remove('done'); }, 1600);
    });
  };
  $$('[data-copy]').forEach((b) => { b.hidden = false; copies(b, () => b.dataset.copy); });

  /* Code blocks: language and copy button. */
  $$('.prose pre').forEach((pre) => {
    pre.tabIndex = 0;
    const box = pre.closest('div.highlighter-rouge');
    if (!box) return;
    const lang = document.createElement('span'), b = document.createElement('button');
    lang.className = 'code-lang label';
    lang.textContent = [...box.classList].find((c) => c.startsWith('language-'))?.slice(9).replace('plaintext', 'text') || 'text';
    b.type = 'button'; b.className = 'copy label hover-fill'; b.textContent = 'Copy';
    b.setAttribute('aria-live', 'polite');
    copies(b, () => pre.innerText.trimEnd());
    box.prepend(lang, b);
  });
  $$('.prose table').forEach((t) => {
    const w = document.createElement('div');
    w.className = 'table';
    t.replaceWith(w); w.append(t);
    if (w.scrollWidth > w.clientWidth) w.tabIndex = 0;
  });

  /* Headings: a link to each one, and the one being read is marked in both menus. */
  const heads = $$('main :is(h2, h3)[id]');
  $$('.prose :is(h2, h3)[id]').forEach((h) => {
    const a = document.createElement('a');
    a.className = 'anchor'; a.href = `#${h.id}`; a.textContent = '#';
    a.setAttribute('aria-label', `Link to ${h.textContent}`);
    h.append(a);
  });
  const marks = $$('[data-toc] li a, [data-nav] li li a').filter((a) => a.hash && a.pathname === location.pathname);
  if (heads.length && marks.length) {
    let waiting;
    const spy = () => {
      waiting = false;
      const line = innerHeight * .25, end = scrollY > 0 && scrollY + innerHeight >= root.scrollHeight - 2;
      const now = (hs) => (end ? hs.at(-1) : hs.findLast((h) => h.getBoundingClientRect().top <= line))?.id;
      const any = now(heads), top = now(heads.filter((h) => h.tagName === 'H2'));
      marks.forEach((a) => {
        const id = decodeURIComponent(a.hash.slice(1));
        if (id === (nav.contains(a) ? top : any)) a.setAttribute('aria-current', 'location');
        else a.removeAttribute('aria-current');
      });
    };
    addEventListener('scroll', () => { if (!waiting) { waiting = true; requestAnimationFrame(spy); } }, { passive: true });
    spy();
  }
})();
