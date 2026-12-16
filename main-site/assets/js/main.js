/* Trinity Buildmart — Production Motion & Interactivity */
document.addEventListener('DOMContentLoaded', () => {
  const navbar = document.getElementById('navbar');
  const isHomeHero = Boolean(document.getElementById('hero-section'));

  function updateNavbar() {
    if (!navbar) return;
    if (!isHomeHero || window.scrollY > 60) navbar.classList.add('scrolled');
    else navbar.classList.remove('scrolled');
  }
  updateNavbar();

  window.addEventListener('scroll', () => {
    updateNavbar();
    const parallax = document.getElementById('hero-parallax');
    if (parallax && window.scrollY < window.innerHeight) {
      parallax.style.transform = 'translateY(' + (window.scrollY * 0.16) + 'px)';
    }
  }, { passive: true });

  // Mobile Menu & Solutions Dropdown
  const menuToggle = document.getElementById('menu-toggle');
  const navLinks = document.getElementById('nav-links');
  if (menuToggle && navLinks) {
    menuToggle.setAttribute('aria-controls', 'nav-links');
    menuToggle.setAttribute('aria-expanded', 'false');
    const setMenu = (open) => {
      navLinks.classList.toggle('open', open);
      if (navbar) navbar.classList.toggle('menu-open', open);
      menuToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      menuToggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      menuToggle.innerHTML = open ? '&#10005;' : '&#9776;';
    };
    setMenu(false);
    menuToggle.addEventListener('click', (e) => {
      e.stopPropagation();
      setMenu(!navLinks.classList.contains('open'));
    });
    navLinks.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => setMenu(false)));
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setMenu(false); });
    document.addEventListener('click', (e) => {
      if (navLinks.classList.contains('open') && navbar && !navbar.contains(e.target)) setMenu(false);
    });
    const wide = window.matchMedia('(min-width: 1024px)');
    const onWide = () => { if (wide.matches) setMenu(false); };
    if (wide.addEventListener) wide.addEventListener('change', onWide); else if (wide.addListener) wide.addListener(onWide);
  }

  const solTrigger = document.getElementById('solutions-trigger');
  const solDropdown = document.getElementById('solutions-dropdown');
  if (solTrigger && solDropdown) {
    solTrigger.addEventListener('click', (e) => {
      e.stopPropagation();
      const open = solDropdown.classList.toggle('open');
      solTrigger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('click', (e) => {
      if (!solDropdown.contains(e.target)) {
        solDropdown.classList.remove('open');
        solTrigger.setAttribute('aria-expanded', 'false');
      }
    });
  }

  // Hero Material Switcher
  // logo: the brand's official logo file; plate: true puts a white plate behind it
  const HERO_META = [
    { name: 'VOX', logo: 'assets/img/brands/vox.svg', brand: 'No. 1 Official VOX Reseller in Kerala', title: 'VOX SPC Flooring, Wall Panels & Ceilings', tags: ['100% Waterproof', 'Termite-Proof', 'European Polymer'], href: 'vox-kerala.html', img: 'https://images.unsplash.com/photo-1618221195710-dd6b41faaea6?auto=format&fit=crop&w=1000&q=80', desc: 'Genuine European VOX SPC rigid-core flooring, Linerio acoustic slats, Kerradeco walls, and Infratop soffits backed by official warranty.', matName: 'VOX SPC & Ceilings' },
    { name: 'Quick-Step', logo: 'assets/img/brands/quick-step.svg', brand: 'Belgian Engineering • Quick-Step', title: 'Quick-Step Laminate Flooring', tags: ['HydroSeal', '10x Scratch Guard', 'Uniclic Lock'], href: 'quick-step-laminate.html', img: 'https://images.unsplash.com/photo-1581858726788-75bc0f6a952d?auto=format&fit=crop&w=1000&q=80', desc: 'Capture Brushed Oak Natural (SIG4763) and Impressive Design Herringbone with watertight HydroSeal joints and 10x Scratch Guard.', matName: 'Quick-Step Laminate' },
    { name: '', logo: '', brand: 'Both Natural Wood & WPC Available', title: 'Natural Wood & WPC Decking', tags: ['Kiln-Dried Wood', 'Co-Extruded WPC', 'UV-Protected'], href: 'decking.html', img: 'https://images.unsplash.com/photo-1600585152220-90363fe7e115?auto=format&fit=crop&w=1000&q=80', desc: 'Seasoned Natural Wood Decking and co-extruded WPC Decking engineered for Kerala monsoons, pool decks, villas, and resorts.', matName: 'Natural Wood Decking' },
    { name: 'Saint-Gobain', logo: 'assets/img/brands/saint-gobain.webp', plate: true, brand: 'Precision Safety Glazing • Saint-Gobain', title: 'Glass Partitions, Cubicles & Railings', tags: ['Toughened Glass', 'Acoustic Control', 'SS 316 Hardware'], href: 'glass-solutions.html', img: 'https://images.unsplash.com/photo-1600607687644-c7171b42498f?auto=format&fit=crop&w=1000&q=80', desc: 'Toughened acoustic office partitions, frameless shower cubicles, and SS 316 marine-grade balcony & staircase hand railings.', matName: 'Saint-Gobain Glass' }
  ];

  // Hover-to-pause only where there is a real mouse: on touch screens a tap would otherwise leave things paused
  const canHover = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  const specCard = document.querySelector('.hero-spec-card');
  if (specCard) {
    let currentSlide = 0;
    let heroTimer = null;
    let hovering = false;
    HERO_META.forEach((m) => { if (m.logo) new Image().src = m.logo; }); // ready before the first change
    const logoEl = document.getElementById('spec-logo');
    const fillCard = (m) => {
      logoEl.textContent = '';
      if (m.logo) {
        const el = document.createElement('img');
        el.src = m.logo;
        el.alt = m.name;
        if (m.plate) el.className = 'on-plate';
        logoEl.appendChild(el);
      }
      document.getElementById('spec-brand').textContent = m.brand;
      document.getElementById('spec-title').textContent = m.title;
      document.getElementById('spec-tags').innerHTML = m.tags.map((t) => '<span>' + t + '</span>').join('');
      document.getElementById('spec-btn').setAttribute('href', m.href);
    };
    // Every slide gets the height of the tallest one, so the arrows stay put while people click through
    const levelCard = () => {
      specCard.style.minHeight = '';
      let tallest = 0;
      HERO_META.forEach((m) => { fillCard(m); tallest = Math.max(tallest, specCard.offsetHeight); });
      fillCard(HERO_META[currentSlide]);
      specCard.style.minHeight = tallest + 'px';
    };
    function setHeroSlide(idx) {
      currentSlide = (idx + HERO_META.length) % HERO_META.length;
      fillCard(HERO_META[currentSlide]);
      document.dispatchEvent(new CustomEvent('hero:slide', { detail: currentSlide }));
    }
    function startAuto() {
      clearInterval(heroTimer);
      if (!hovering) heroTimer = setInterval(() => setHeroSlide(currentSlide + 1), 6000);
    }
    const step = (by) => {
      specCard.setAttribute('aria-live', 'polite'); // announce changes people ask for, not the automatic ones
      setHeroSlide(currentSlide + by);
      startAuto();
      setTimeout(() => specCard.removeAttribute('aria-live'), 1000);
    };
    document.getElementById('spec-prev').addEventListener('click', () => step(-1));
    document.getElementById('spec-next').addEventListener('click', () => step(1));
    const heroSection = document.getElementById('hero-section');
    if (heroSection && canHover) {
      heroSection.addEventListener('mouseenter', () => { hovering = true; clearInterval(heroTimer); });
      heroSection.addEventListener('mouseleave', () => { hovering = false; startAuto(); });
    }
    let cardWidth = specCard.offsetWidth;
    levelCard();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(levelCard);
    window.addEventListener('resize', () => {
      if (specCard.offsetWidth !== cardWidth) { cardWidth = specCard.offsetWidth; levelCard(); }
    });
    startAuto();
  }

  // Hero Film — one muted loop per material, played in sequence with crossfades.
  // Follows the spec card when it changes; keeps cycling on its own while the card timer is paused,
  // except while the pointer rests on the spec card (then it loops the material being read).
  const heroStack = document.getElementById('hero-video-stack');
  if (heroStack) {
    const vids = Array.from(heroStack.querySelectorAll('video.hero-video'));
    const conn = navigator.connection || {};
    const posterOnly = window.matchMedia('(prefers-reduced-motion: reduce)').matches ||
      conn.saveData === true || /2g$/.test(conn.effectiveType || '');
    const FADE_MS = 1100;
    let active = 0;
    let leaveTimer = null;
    let pinned = false;
    let inView = true;

    const usePoster = (v) => {
      if (v.dataset.poster && !v.getAttribute('poster')) v.setAttribute('poster', v.dataset.poster);
    };
    const load = (v) => {
      usePoster(v);
      if (posterOnly || v.dataset.loaded) return;
      v.dataset.loaded = '1';
      v.preload = 'auto';
      v.load();
    };
    const play = (v) => {
      if (posterOnly || !inView || document.hidden) return;
      const p = v.play();
      if (p && typeof p.catch === 'function') p.catch(() => {}); // autoplay refused: the poster stays up
    };
    const show = (idx) => {
      idx = (idx + vids.length) % vids.length;
      if (idx === active) return;
      const prev = vids[active];
      const next = vids[idx];
      vids.forEach((v, k) => {
        if (k !== active && k !== idx) { v.classList.remove('is-active', 'is-leaving'); v.pause(); }
      });
      load(next);
      try { next.currentTime = 0; } catch (e) { /* metadata not ready yet */ }
      play(next);
      prev.classList.remove('is-active');
      prev.classList.add('is-leaving');
      next.classList.remove('is-leaving');
      void next.offsetWidth;
      next.classList.add('is-active');
      active = idx;
      clearTimeout(leaveTimer);
      leaveTimer = setTimeout(() => { prev.classList.remove('is-leaving'); prev.pause(); }, FADE_MS);
      load(vids[(idx + 1) % vids.length]); // buffer the next clip so the following crossfade never waits
    };

    if (posterOnly) {
      vids.forEach(usePoster);
      const first = vids[0];
      first.removeAttribute('autoplay');
      first.pause();
      first.querySelectorAll('source').forEach((s) => s.remove());
      first.load(); // no sources left: the poster is shown
    } else {
      vids[0].dataset.loaded = '1';
      let primed = false;
      const primeNext = () => { if (!primed) { primed = true; load(vids[1]); } };
      vids[0].addEventListener('canplaythrough', primeNext, { once: true });
      window.addEventListener('load', () => setTimeout(primeNext, 3000), { once: true });
      play(vids[0]);
      vids.forEach((v, k) => v.addEventListener('timeupdate', () => {
        if (k !== active || pinned || !v.duration) return;
        if (v.duration - v.currentTime < 0.3) show(k + 1);
      }));
    }

    document.addEventListener('hero:slide', (e) => show(e.detail));
    if (canHover) {
      document.querySelectorAll('.hero-spec-card').forEach((el) => {
        el.addEventListener('mouseenter', () => { pinned = true; });
        el.addEventListener('mouseleave', () => { pinned = false; });
      });
    }
    const syncPlayback = () => {
      const v = vids[active];
      if (inView && !document.hidden) play(v); else v.pause();
    };
    document.addEventListener('visibilitychange', syncPlayback);
    if ('IntersectionObserver' in window) {
      new IntersectionObserver((entries) => {
        inView = entries[0].isIntersecting;
        syncPlayback();
      }, { threshold: 0.05 }).observe(heroStack);
    }
  }

  // Slide-Over Quick Spec Drawer
  let activeDrawerDeck = 'wood';
  const drawerAreaInput = document.getElementById('drawer-area');
  if (drawerAreaInput) {
    drawerAreaInput.addEventListener('input', () => {
      document.getElementById('drawer-area-val').textContent = Number(drawerAreaInput.value).toLocaleString() + ' sq.ft.';
    });
  }

  window.openSpecDrawer = function(idx) {
    const m = HERO_META[idx];
    const drawer = document.getElementById('spec-drawer');
    if (!m || !drawer) return;
    document.getElementById('drawer-brand').textContent = m.brand;
    document.getElementById('drawer-title').textContent = m.title;
    document.getElementById('drawer-img').src = m.img;
    document.getElementById('drawer-desc').textContent = m.desc;
    document.getElementById('drawer-decking-switch').style.display = idx === 2 ? 'block' : 'none';
    document.getElementById('drawer-page-btn').setAttribute('href', m.href);
    document.getElementById('drawer-quote-btn').onclick = () => {
      const chosenMat = (idx === 2 && activeDrawerDeck === 'wpc') ? 'WPC Decking' : m.matName;
      selectedMats.clear();
      selectedMats.add(chosenMat);
      document.querySelectorAll('#hub-pills .q-pill').forEach((p) => {
        p.classList.toggle('selected', p.getAttribute('data-mat') === chosenMat);
      });
      if (sqftInput && drawerAreaInput) {
        sqftInput.value = drawerAreaInput.value;
        sqftVal.textContent = Number(sqftInput.value).toLocaleString() + ' sq.ft.';
      }
      window.closeSpecDrawer();
      const hub = document.getElementById('quote-hub-section');
      if (hub) hub.scrollIntoView({ behavior: 'smooth' });
    };
    document.getElementById('drawer-backdrop').classList.add('open');
    drawer.classList.add('open');
    drawer.setAttribute('aria-hidden', 'false');
  };

  window.closeSpecDrawer = function() {
    const bd = document.getElementById('drawer-backdrop');
    const dr = document.getElementById('spec-drawer');
    if (bd) bd.classList.remove('open');
    if (dr) { dr.classList.remove('open'); dr.setAttribute('aria-hidden', 'true'); }
  };

  window.switchDrawerDeck = function(type) {
    activeDrawerDeck = type;
    document.getElementById('dr-wood-btn').classList.toggle('active', type === 'wood');
    document.getElementById('dr-wpc-btn').classList.toggle('active', type === 'wpc');
    document.getElementById('dr-deck-note').textContent = type === 'wood'
      ? 'Kiln-dried hardwood delivering rich organic warmth and 15–25+ year lifespan.'
      : 'Co-extruded, termite-proof, splinter-free WPC decking engineered for Kerala monsoons.';
  };

  // Scroll Reveals & Climate Progress
  const revealEls = document.querySelectorAll('.reveal-up, .curtain-reveal');
  if ('IntersectionObserver' in window && revealEls.length) {
    // A curtain starts fully clipped (no visible area), which current browsers never report as on screen,
    // so for a curtain the observer watches its parent and opens the curtain when the parent appears.
    const revealOn = new Map();
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        (revealOn.get(entry.target) || []).forEach((el) => el.classList.add('in-view'));
        io.unobserve(entry.target);
      });
    }, { threshold: 0.14 });
    revealEls.forEach((el) => {
      const watch = el.classList.contains('curtain-reveal') && el.parentElement ? el.parentElement : el;
      if (!revealOn.has(watch)) revealOn.set(watch, []);
      revealOn.get(watch).push(el);
      io.observe(watch);
    });
  } else {
    revealEls.forEach((el) => el.classList.add('in-view'));
  }

  const climateCards = document.querySelectorAll('.climate-card');
  const climateFill = document.getElementById('climate-progress');
  if ('IntersectionObserver' in window && climateCards.length) {
    const cObs = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          const step = Number(entry.target.getAttribute('data-step'));
          climateCards.forEach((c) => c.classList.toggle('active-feature', c === entry.target));
          if (climateFill) climateFill.style.height = (step * 25) + '%';
        }
      });
    }, { threshold: 0.55 });
    climateCards.forEach((c) => cObs.observe(c));
  }

  // 10-Year Timeline
  const TL_DATA = {
    '1': ['Year 1 — Precision Fit & Certified Quality', 'VOX, Quick-Step, certified Wood/WPC decking, and Saint-Gobain glass install cleanly with factory-calibrated joints and full manufacturer warranty.', 'Year 1 — Looks Similar on Day One', 'Unbranded imports mimic surface patterns initially, hiding low-density cores, thin wear layers, and weak locking profiles.'],
    '2-3': ['Year 2–3 — Unaffected by Kerala Monsoons', 'HydroSeal joints, waterproof VOX cores, and UV-stabilized decking resist humidity and heavy traffic with zero repair bills.', 'Year 2–3 — Failures & Soaring Maintenance', 'Cheap non-branded & Chinese imports begin warping, swelling, fading, and delaminating—triggering expensive repairs and downtime.'],
    '5': ['Year 5 — Still Under Manufacturer Warranty', 'Routine cleaning keeps surfaces looking new across homes, offices, and hotels with predictable, minimal upkeep.', 'Year 5 — Tear-Out & Replacement Required', 'Discontinued cheap batches cannot be color-matched, forcing premature full replacement of rooms or decks.'],
    '10': ['Year 10+ — Lowest Total Cost of Ownership', 'Reputed branded materials preserve property value and deliver the lowest cost per sq.ft. over a decade.', 'Year 10+ — 2x to 3x Total Spend', 'Multiple replacement cycles, labor, and operational disruption end up costing far more than choosing branded quality initially.']
  };
  document.querySelectorAll('.tl-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.tl-btn').forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
      const d = TL_DATA[btn.getAttribute('data-yr')];
      if (!d) return;
      document.getElementById('tl-good-title').textContent = d[0];
      document.getElementById('tl-good-text').textContent = d[1];
      document.getElementById('tl-bad-title').textContent = d[2];
      document.getElementById('tl-bad-text').textContent = d[3];
    });
  });

  // Decking Page Switcher
  document.querySelectorAll('.deck-tab[data-dt]').forEach((tab) => {
    tab.addEventListener('click', () => {
      const val = tab.getAttribute('data-dt');
      document.querySelectorAll('.deck-tab[data-dt]').forEach((t) => t.classList.toggle('active', t === tab));
      document.querySelectorAll('[data-dp]').forEach((p) => {
        p.style.display = p.getAttribute('data-dp') === val ? 'grid' : 'none';
      });
    });
  });

  // FAQ Accordion
  document.querySelectorAll('.faq-q').forEach((q) => {
    q.addEventListener('click', () => {
      const item = q.closest('.faq-item');
      const open = item.classList.contains('open');
      document.querySelectorAll('.faq-item').forEach((i) => i.classList.remove('open'));
      if (!open) item.classList.add('open');
    });
  });

  // Consolidated Quote Hub
  const selectedMats = new Set();
  document.querySelectorAll('#hub-pills .q-pill').forEach((p) => {
    p.addEventListener('click', () => {
      const m = p.getAttribute('data-mat');
      if (selectedMats.has(m)) { selectedMats.delete(m); p.classList.remove('selected'); }
      else { selectedMats.add(m); p.classList.add('selected'); }
    });
  });

  const sqftInput = document.getElementById('hub-sqft');
  const sqftVal = document.getElementById('hub-sqft-val');
  if (sqftInput && sqftVal) {
    sqftInput.addEventListener('input', () => {
      sqftVal.textContent = Number(sqftInput.value).toLocaleString() + ' sq.ft.';
    });
  }

  function buildHubMessage() {
    const mats = selectedMats.size ? Array.from(selectedMats).join(', ') : 'General Inquiry';
    const name = (document.getElementById('hub-name')?.value || '').trim() || 'Customer';
    const phone = (document.getElementById('hub-phone')?.value || '').trim() || 'N/A';
    const loc = (document.getElementById('hub-loc')?.value || '').trim() || 'Kerala';
    const type = document.getElementById('hub-type')?.value || 'Home';
    const area = sqftInput ? (sqftInput.value + ' sq.ft.') : 'Not specified';
    return 'Hello Trinity Buildmart,\n\nQuote Request:\n- Name: ' + name + '\n- Phone: ' + phone + '\n- Location: ' + loc + '\n- Project Type: ' + type + '\n- Materials: ' + mats + '\n- Approx. Area: ' + area;
  }

  const waBtn = document.getElementById('hub-wa-btn');
  if (waBtn) {
    waBtn.addEventListener('click', () => {
      window.open('https://wa.me/917034911555?text=' + encodeURIComponent(buildHubMessage()), '_blank', 'noopener');
    });
  }

  const quoteForm = document.getElementById('home-quote-form');
  if (quoteForm) {
    quoteForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const ref = 'TBM-' + Math.floor(100000 + Math.random() * 900000);
      document.getElementById('hub-ref').textContent = ref;
      document.getElementById('hub-mailto').href = 'mailto:sales@trinitybuildmart.com,trinitybuildmartsales@gmail.com?subject=' + encodeURIComponent('Estimate Request [' + ref + '] — Trinity Buildmart') + '&body=' + encodeURIComponent(buildHubMessage());
      document.getElementById('hub-result').style.display = 'block';
    });
  }
});
