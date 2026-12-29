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

  /* loan filters */
  const bindFilter = (scope, items, onPick) => $$('.chip', scope).forEach(chip => chip.addEventListener('click', () => {
    $$('.chip', scope).forEach(c => c.classList.toggle('is-on', c === chip));
    const f = chip.dataset.filter;
    items.forEach(li => li.classList.toggle('is-hidden', f !== 'all' && !li.dataset.tags.split(' ').includes(f)));
    if (onPick) onPick(chip);
  }));
  bindFilter($('#loans'), $$('.loan-list li'));

  /* team filters */
  bindFilter($('#team'), $$('#crew li'), chip => {
    $$('#team .chip').forEach(c => c.setAttribute('aria-pressed', c === chip));
    $('#crewNote').textContent = chip.dataset.note;
  });

  /* calculator */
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

  /* testimonials */
  const qs = $$('.q');
  let qi = 0;
  const showQ = i => {
    qi = (i + qs.length) % qs.length;
    qs.forEach((q, n) => q.classList.toggle('is-on', n === qi));
    $('#qIdx').textContent = qi + 1;
  };
  $('#qPrev').addEventListener('click', () => showQ(qi - 1));
  $('#qNext').addEventListener('click', () => showQ(qi + 1));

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
    // footer disclosure: no New York applications through this site
    const list = !st || st === 'NY' ? [] : los.filter(li => has(li, 'states', st));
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
    $('#apNoneText').textContent = st === 'NY' ? "We can't take New York applications through this site." : `We can't match you online for ${name} yet.`;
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
    $('#apCall').href = `tel:+1${d.phone.replace(/-/g, '')}`;
    $('#apMail').href = `mailto:${d.email}?subject=${encodeURIComponent(`Mortgage question: ${goalText} (${place})`)}`;
    apStep(3);
  };
  $$('[data-apply]').forEach(a => a.addEventListener('click', e => {
    e.preventDefault();
    ap.showModal();
    apStep(1);
  }));
  $$('.ap-goal', ap).forEach(b => b.addEventListener('click', () => {
    goal = b.dataset.goal;
    goalText = b.textContent;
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
