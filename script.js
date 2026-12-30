(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  /* header state */
  const header = $('.site-header');
  const onScroll = () => header.classList.toggle('is-scrolled', window.scrollY > 40);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  /* mobile nav */
  const nav = $('.nav');
  const toggle = $('.nav-toggle');
  toggle.addEventListener('click', () => {
    const open = !nav.classList.contains('is-open');
    nav.classList.toggle('is-open', open);
    toggle.setAttribute('aria-expanded', open);
    document.body.style.overflow = open ? 'hidden' : '';
  });
  $$('#nav-list a').forEach(a => a.addEventListener('click', () => {
    nav.classList.remove('is-open');
    toggle.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
  }));

  /* reveal on scroll */
  const io = new IntersectionObserver(entries => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
  }, { threshold: 0.15, rootMargin: '0px 0px -40px 0px' });
  $$('.reveal').forEach(el => io.observe(el));

  /* count-up numbers */
  const countIO = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      const el = e.target, end = +el.dataset.count, t0 = performance.now(), dur = 1400;
      const tick = now => {
        const p = Math.min(1, (now - t0) / dur);
        el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3)));
        if (p < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
      countIO.unobserve(el);
    });
  }, { threshold: 0.6 });
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) $$('[data-count]').forEach(el => countIO.observe(el));

  /* approach cycle */
  if ($('#approach')) {
  const steps = $$('#steps li');
  const arc = $('#cycleArc');
  const dots = $$('.cycle-dots circle');
  const label = $('#cycleLabel');
  const year = $('#cycleYear');
  const C = 2 * Math.PI * 160;
  let active = 0, timer, cycles = 1;
  const setStep = (i, user) => {
    if (i === 0 && active === 3 && !user) cycles++;
    active = i;
    steps.forEach((li, n) => li.classList.toggle('is-active', n === i));
    dots.forEach((d, n) => d.classList.toggle('on', n <= i));
    arc.style.strokeDashoffset = C * (1 - i / 4);
    label.textContent = $('.step-t', steps[i]).textContent;
    year.textContent = cycles;
  };
  const auto = () => { clearInterval(timer); timer = setInterval(() => setStep((active + 1) % 4), 4200); };
  steps.forEach((li, i) => $('button', li).addEventListener('click', () => { setStep(i, true); auto(); }));
  const cycleIO = new IntersectionObserver(([e]) => {
    if (e.isIntersecting) { setStep(active); auto(); } else clearInterval(timer);
  }, { threshold: 0.3 });
  cycleIO.observe($('#approach'));
  }

  /* loan filters */
  const bindFilter = (scope, items, onPick) => $$('.chip', scope).forEach(chip => chip.addEventListener('click', () => {
    $$('.chip', scope).forEach(c => c.classList.toggle('is-on', c === chip));
    const f = chip.dataset.filter;
    items.forEach(li => li.classList.toggle('is-hidden', f !== 'all' && !li.dataset.tags.split(' ').includes(f)));
    if (onPick) onPick(chip);
  }));
  if ($('#loans')) bindFilter($('#loans'), $$('.loan-list li'));

  /* team filters */
  if ($('#team')) bindFilter($('#team'), $$('#crew li'), chip => {
    $$('#team .chip').forEach(c => c.setAttribute('aria-pressed', c === chip));
    $('#crewNote').textContent = chip.dataset.note;
  });

  /* calculator */
  if ($('#calcForm')) {
  const fmt = n => '$' + Math.round(n).toLocaleString('en-US');
  const price = $('#price'), down = $('#down'), rate = $('#rate');
  const paint = r => r.style.setProperty('--p', ((r.value - r.min) / (r.max - r.min) * 100) + '%');
  const calc = () => {
    const P = +price.value, d = +down.value, r = +rate.value;
    const term = +$('input[name=term]:checked').value;
    const loan = P * (1 - d / 100), i = r / 100 / 12, n = term * 12;
    const pi = i ? loan * i / (1 - Math.pow(1 + i, -n)) : loan / n;
    const tax = P * 0.011 / 12, ins = 1800 / 12, total = pi + tax + ins;
    $('#vPrice').textContent = fmt(P);
    $('#vDown').textContent = `${d}% · ${fmt(P * d / 100)}`;
    $('#vRate').textContent = r.toFixed(3).replace(/0+$/, '').replace(/\.$/, '') + '%';
    $('#calcTotal').textContent = fmt(total);
    $('#outPI').textContent = fmt(pi);
    $('#outTax').textContent = fmt(tax);
    $('#outIns').textContent = fmt(ins);
    const [a, b, c] = $$('#calcBar .seg');
    a.style.flexBasis = (pi / total * 100) + '%';
    b.style.flexBasis = (tax / total * 100) + '%';
    c.style.flexBasis = (ins / total * 100) + '%';
    [price, down, rate].forEach(paint);
  };
  $('#calcForm').addEventListener('input', calc);
  calc();
  }

  /* testimonials */
  if ($('#qPrev')) {
  const qs = $$('.q');
  let qi = 0;
  const showQ = i => {
    qi = (i + qs.length) % qs.length;
    qs.forEach((q, n) => q.classList.toggle('is-on', n === qi));
    $('#qIdx').textContent = qi + 1;
  };
  $('#qPrev').addEventListener('click', () => showQ(qi - 1));
  $('#qNext').addEventListener('click', () => showQ(qi + 1));
  }

  /* searchable dropdown: upgrades any <select data-search="placeholder">, which keeps the value */
  $$('select[data-search]').forEach(sel => {
    const id = sel.id, opts = [...sel.options].filter(o => o.value);
    const box = document.createElement('div');
    box.className = 'ss';
    box.innerHTML = `<div class="ss-field"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m16.5 16.5 4.5 4.5"/></svg>
      <input id="${id}-input" type="text" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="${id}-list" autocomplete="off" autocapitalize="off" spellcheck="false"></div>
      <ul class="ss-list" id="${id}-list" role="listbox" hidden></ul>`;
    sel.after(box);
    sel.hidden = true;
    const input = $('input', box), list = $('ul', box), label = $(`label[for="${id}"]`);
    input.placeholder = sel.dataset.search;
    if (label) { label.htmlFor = input.id; list.setAttribute('aria-label', label.textContent); }
    let items = [], at = -1;
    const chosen = () => (sel.value ? sel.selectedOptions[0].textContent : '');
    const setActive = i => {
      at = i;
      items.forEach((li, n) => li.classList.toggle('is-active', n === i));
      if (items[i]) {
        input.setAttribute('aria-activedescendant', items[i].id);
        // scroll the list only, never the page or dialog around it
        const li = items[i].getBoundingClientRect(), l = list.getBoundingClientRect();
        if (li.top < l.top) list.scrollTop -= l.top - li.top + 6;
        else if (li.bottom > l.bottom) list.scrollTop += li.bottom - l.bottom + 6;
      } else input.removeAttribute('aria-activedescendant');
    };
    const render = q => {
      q = q.trim().toLowerCase();
      // best first: exact abbreviation, then name starts with, then any later word starts with
      const score = o => {
        const n = o.textContent.toLowerCase();
        if (!q) return 0;
        if (o.value.toLowerCase() === q) return 1;
        return n.startsWith(q) ? 2 : n.includes(` ${q}`) ? 3 : 9;
      };
      const hits = opts.filter(o => score(o) < 9).sort((a, b) => score(a) - score(b));
      items = hits.map((o, i) => {
        const li = document.createElement('li'), name = document.createElement('span'), t = o.textContent;
        const k = !q ? -1 : t.toLowerCase().startsWith(q) ? 0 : t.toLowerCase().indexOf(` ${q}`) + 1 || -1;
        if (k < 0) name.textContent = t;
        else {
          const m = document.createElement('mark');
          m.textContent = t.slice(k, k + q.length);
          name.append(t.slice(0, k), m, t.slice(k + q.length));
        }
        li.append(name);
        li.id = `${id}-opt-${i}`;
        li.setAttribute('role', 'option');
        li.setAttribute('aria-selected', o.value === sel.value);
        li.dataset.value = o.value;
        return li;
      });
      list.replaceChildren(...items);
      if (!items.length) {
        const li = document.createElement('li');
        li.className = 'ss-empty';
        li.setAttribute('role', 'option');
        li.setAttribute('aria-disabled', 'true');
        li.textContent = sel.dataset.empty || 'No matches';
        list.append(li);
      }
      list.scrollTop = 0;
      setActive(q ? (items.length ? 0 : -1) : items.findIndex(li => li.dataset.value === sel.value));
    };
    const open = () => {
      if (!list.hidden) return;
      list.hidden = false;
      box.classList.add('is-open');
      input.setAttribute('aria-expanded', 'true');
      render('');
      input.select();
    };
    const close = () => {
      list.hidden = true;
      box.classList.remove('is-open');
      input.setAttribute('aria-expanded', 'false');
      input.removeAttribute('aria-activedescendant');
      input.value = chosen();
    };
    const choose = li => {
      sel.value = li.dataset.value;
      close();
      sel.dispatchEvent(new Event('change', { bubbles: true }));
    };
    input.addEventListener('click', open);
    input.addEventListener('input', () => { const q = input.value; if (list.hidden) { open(); input.setSelectionRange(q.length, q.length); } render(q); });
    input.addEventListener('blur', close);
    input.addEventListener('keydown', e => {
      const isOpen = !list.hidden;
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault();
        if (!isOpen) return open();
        if (items.length) setActive(e.key === 'ArrowDown' ? (at + 1) % items.length : (at <= 0 ? items.length : at) - 1);
      } else if (e.key === 'Enter') {
        e.preventDefault();
        if (!isOpen) open(); else if (items[at]) choose(items[at]);
      } else if (e.key === 'Escape' && isOpen) {
        e.preventDefault();
        e.stopPropagation();
        close();
      }
    });
    list.addEventListener('mousedown', e => e.preventDefault()); // keep focus in the field
    list.addEventListener('click', e => { const li = e.target.closest('[data-value]'); if (li) choose(li); });
    list.addEventListener('mousemove', e => { const i = items.indexOf(e.target.closest('li')); if (i >= 0 && i !== at) setActive(i); });
    close();
  });

  /* apply flow: goal -> state -> licensed loan officer -> that officer's secure Fairway application */
  const ap = $('#apply');
  const los = $$('#apLos li');
  let goal = '', goalText = '';
  const apStep = n => {
    $$('.ap-step', ap).forEach(s => { s.hidden = +s.dataset.step !== n; });
    ap.dataset.step = n;
    $('#apNum').textContent = n;
    $('#apFill').style.width = `${n / 3 * 100}%`;
    $('#apBack').hidden = n === 1;
    ap.setAttribute('aria-labelledby', `ap-h${n}`);
    ap.scrollTop = 0;
    $(`#ap-h${n}`).focus({ preventScroll: true });
  };
  /* loan officers licensed in the chosen state: specialists first, then the local office */
  const stateSel = $('#apState');
  const SHORT = 4;
  const showLos = all => {
    const st = stateSel.value, name = stateSel.selectedOptions[0].textContent;
    const has = (li, key, v) => ($('.ap-lo', li).dataset[key] || '').split(' ').includes(v);
    const list = !st ? [] : los.filter(li => has(li, 'states', st));
    const rank = li => (has(li, 'goals', goal) ? 0 : 2) + ($('.ap-lo', li).dataset.office === st ? 0 : 1);
    list.sort((a, b) => rank(a) - rank(b));
    los.forEach(li => {
      const lo = $('.ap-lo', li), why = $('.ap-why', li), on = has(li, 'goals', goal);
      why.dataset.role = why.dataset.role || why.textContent;
      lo.classList.toggle('is-match', on);
      why.textContent = on ? lo.dataset.why : why.dataset.role;
      li.hidden = true;
    });
    const cut = !all && list.length > SHORT + 1;
    list.forEach((li, i) => { li.hidden = cut && i >= SHORT; });
    $('#apLos').append(...list);
    $('#apLos').hidden = !list.length;
    $('#apFound').textContent = !list.length ? '' : list.length === 1 ? `Your loan officer for ${name}` : `Choose from ${list.length} loan officers licensed in ${name}`;
    $('#apMore').hidden = !cut;
    $('#apMore').textContent = `Show all ${list.length}`;
    $('#apAny').hidden = list.length < 2 || !list.some(li => $('.ap-lo', li).dataset.name === 'Sheri Arnold');
    $('#apNone').hidden = !st || list.length > 0;
    $('#apHint').hidden = !!st;
    $('#apNoneText').textContent = `We can't match you online for ${name} yet.`;
  };
  stateSel.addEventListener('change', () => showLos());
  $('#apMore').addEventListener('click', () => {
    showLos(true);
    const next = $$('#apLos li:not([hidden]) .ap-lo')[SHORT];
    if (next) next.focus();
  });
  const pick = lo => {
    const place = stateSel.selectedOptions[0].textContent;
    const d = lo.dataset, first = d.name.split(' ')[0];
    $('#apImg').src = $('img', lo).getAttribute('src');
    $('#apName').textContent = d.name;
    $('#apGoal').textContent = `${goalText} · ${place}`;
    $('#apFirst').textContent = first;
    $('#apVa').hidden = goal !== 'va';
    $('#apGo').href = d.url;
    // footer disclosure: no New York applications through this site, so New York gets Sheri's contact details instead
    const ny = stateSel.value === 'NY';
    $('#apOnline').hidden = ny;
    $('#apNy').hidden = !ny;
    $('#ap-h3').textContent = ny ? 'Talk with Sheri about New York.' : "You're ready to apply.";
    $('#apCall').href = `tel:+1${d.phone.replace(/-/g, '')}`;
    $('#apMail').href = `mailto:${d.email}?subject=${encodeURIComponent(`Mortgage question: ${goalText} (${place})`)}`;
    apStep(3);
  };
  $$('[data-apply]').forEach(a => a.addEventListener('click', e => {
    e.preventDefault();
    ap.showModal();
    apStep(1);
    // loan pages already know the goal: data-apply="va" goes straight to the state step
    const known = a.dataset.apply && $(`.ap-goal[data-goal="${a.dataset.apply}"]`, ap);
    if (known) known.click();
  }));
  $$('.ap-goal', ap).forEach(b => b.addEventListener('click', () => {
    goal = b.dataset.goal;
    goalText = b.dataset.label || b.textContent;
    $$('.ap-goal', ap).forEach(x => x.classList.toggle('is-on', x === b));
    showLos();
    apStep(2);
  }));
  $$('.ap-lo', ap).forEach(b => b.addEventListener('click', () => pick(b)));
  $('#apAny').addEventListener('click', () => pick($('.ap-lo[data-name="Sheri Arnold"]')));
  $('#apBack').addEventListener('click', () => apStep(+ap.dataset.step - 1));
  ap.addEventListener('click', e => { if (e.target === ap) ap.close(); });

  /* team bios */
  $$('[data-bio]').forEach(btn => btn.addEventListener('click', () => {
    document.getElementById(btn.dataset.bio).showModal();
  }));
  $$('dialog.bio').forEach(d => d.addEventListener('click', e => { if (e.target === d) d.close(); }));

  $('#yr').textContent = new Date().getFullYear();
})();
