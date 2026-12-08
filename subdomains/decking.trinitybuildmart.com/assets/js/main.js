/* Trinity Build Mart — Architectural Motion & Interactive Controls */
document.addEventListener('DOMContentLoaded', () => {
  // 1. Sticky Header Scroll State
  const header = document.querySelector('.site-header');
  if (header) {
    window.addEventListener('scroll', () => {
      header.classList.toggle('scrolled', window.scrollY > 20);
    }, { passive: true });
  }

  // 2. Mobile Navigation Toggle
  const menuToggle = document.querySelector('.menu-toggle');
  const navLinks = document.querySelector('.nav-links');
  if (menuToggle && navLinks) {
    menuToggle.addEventListener('click', () => {
      navLinks.classList.toggle('open');
      const expanded = navLinks.classList.contains('open');
      menuToggle.setAttribute('aria-expanded', expanded ? 'true' : 'false');
    });
  }

  // 3. Scroll Reveal Observer
  const reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && reveals.length) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    reveals.forEach((el) => observer.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add('visible'));
  }

  // 4. Animated Hero Stage (Homepage)
  const heroStage = document.querySelector('[data-hero-stage]');
  if (heroStage) {
    const slides = heroStage.querySelectorAll('.hero-slide');
    const tabs = heroStage.querySelectorAll('.hero-tab-btn');
    const prevBtn = heroStage.querySelector('[data-hero-prev]');
    const nextBtn = heroStage.querySelector('[data-hero-next]');
    const specLabel = heroStage.querySelector('[data-spec-label]');
    const specTitle = heroStage.querySelector('[data-spec-title]');
    const specPills = heroStage.querySelector('[data-spec-pills]');
    const specLink = heroStage.querySelector('[data-spec-link]');

    const slideMeta = [
      {
        label: 'No. 1 Official VOX Reseller in Kerala',
        title: 'VOX Architectural Wall Panels & Ceilings',
        pills: ['European Polymer Tech', '100% Moisture Resistant', 'Zero Termite Risk'],
        href: 'vox-kerala.html'
      },
      {
        label: 'Official Quick-Step Partner',
        title: 'Quick-Step Belgian Laminate Flooring',
        pills: ['HydroSeal Water-Resistant', 'Scratch Guard 10x', 'Uniclic Lock System'],
        href: 'quick-step-laminate.html'
      },
      {
        label: 'Outdoor Architectural Surfaces',
        title: 'Natural Wood & WPC Decking',
        pills: ['Natural Hardwood & WPC', 'UV & Monsoon Ready', 'Anti-Slip Profile'],
        href: 'decking.html'
      },
      {
        label: 'Precision Interior & Facade Glazing',
        title: 'Architectural Glass Solutions',
        pills: ['Toughened Safety Glass', 'Acoustic Partitions', 'Custom Hardware'],
        href: 'glass-solutions.html'
      }
    ];

    let current = 0;
    let timer = null;

    const activateSlide = (index) => {
      current = (index + slides.length) % slides.length;
      slides.forEach((s, i) => s.classList.toggle('active', i === current));
      tabs.forEach((t, i) => {
        t.classList.remove('active');
        void t.offsetWidth; // reset progress bar animation
        if (i === current) t.classList.add('active');
      });
      const meta = slideMeta[current];
      if (meta && specLabel && specTitle && specPills && specLink) {
        specLabel.textContent = meta.label;
        specTitle.textContent = meta.title;
        specPills.innerHTML = meta.pills.map((p) => `<span>${p}</span>`).join('');
        specLink.setAttribute('href', meta.href);
      }
    };

    const startAuto = () => {
      clearInterval(timer);
      timer = setInterval(() => activateSlide(current + 1), 6000);
    };

    tabs.forEach((tab, idx) => {
      tab.addEventListener('click', () => {
        activateSlide(idx);
        startAuto();
      });
    });

    if (prevBtn) prevBtn.addEventListener('click', () => { activateSlide(current - 1); startAuto(); });
    if (nextBtn) nextBtn.addEventListener('click', () => { activateSlide(current + 1); startAuto(); });

    heroStage.addEventListener('mouseenter', () => clearInterval(timer));
    heroStage.addEventListener('mouseleave', startAuto);

    activateSlide(0);
    startAuto();
  }

  // 5. Interactive 10-Year Ownership & Maintenance Timeline (Branded vs Cheap Imports)
  const timelineBtns = document.querySelectorAll('[data-timeline-year]');
  const timelineGoodTitle = document.querySelector('[data-tl-good-title]');
  const timelineGoodText = document.querySelector('[data-tl-good-text]');
  const timelineBadTitle = document.querySelector('[data-tl-bad-title]');
  const timelineBadText = document.querySelector('[data-tl-bad-text]');

  const timelineData = {
    '1': {
      goodTitle: 'Year 1 — Precision Fit & Zero VOC',
      goodText: 'Authentic Quick-Step, VOX, and branded decking lock tightly with factory-calibrated joints, delivering crisp aesthetics across homes, offices, and hotels.',
      badTitle: 'Year 1 — Looks Similar on Day One',
      badText: 'Cheap non-branded and Chinese imports often mimic surface patterns initially, hiding low-density cores, thin wear layers, and weak locking tongues.'
    },
    '2-3': {
      goodTitle: 'Year 2–3 — Unaffected by Kerala Monsoons',
      goodText: 'HydroSeal joints, UV-stabilized surfaces, and branded cores resist humidity swelling, color fading, and daily commercial foot traffic with zero repair cost.',
      badTitle: 'Year 2–3 — Failures & Rising Maintenance Costs',
      badText: 'Cheap non-branded products start showing edge swelling, delamination, warping, and fading after 2–3 years—triggering costly repairs, downtime, and repeated service bills.'
    },
    '5': {
      goodTitle: 'Year 5 — Still Under Manufacturer Warranty',
      goodText: 'Surfaces retain original sheen and structural stability. Routine dry/damp cleaning is all that is needed—protecting hotel, office, and residential budgets.',
      badTitle: 'Year 5 — Partial or Full Replacement Required',
      badText: 'Discontinued cheap batches cannot be color-matched. Property owners end up ripping out entire rooms or decks, spending 2x–3x the original budget.'
    },
    '10': {
      goodTitle: 'Year 10+ — Lowest Total Cost of Ownership',
      goodText: 'Reputed branded materials outlast a decade of heavy use, preserving property value and delivering dramatically lower lifetime cost per sq.ft.',
      badTitle: 'Year 10+ — Multiple Replacement Cycles',
      badText: 'By Year 10, cheap imports typically require 2 to 3 full replacement cycles plus labor, waste disposal, and operational disruption.'
    }
  };

  timelineBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      const yr = btn.getAttribute('data-timeline-year');
      timelineBtns.forEach((b) => b.classList.toggle('active', b === btn));
      const d = timelineData[yr];
      if (d && timelineGoodTitle) {
        timelineGoodTitle.textContent = d.goodTitle;
        timelineGoodText.textContent = d.goodText;
        timelineBadTitle.textContent = d.badTitle;
        timelineBadText.textContent = d.badText;
      }
    });
  });

  // 6. Natural Wood vs. WPC Decking Switcher
  const deckBtns = document.querySelectorAll('[data-deck-tab]');
  const deckPanels = document.querySelectorAll('[data-deck-panel]');
  deckBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      const target = btn.getAttribute('data-deck-tab');
      deckBtns.forEach((b) => b.classList.toggle('active', b === btn));
      deckPanels.forEach((p) => {
        p.style.display = p.getAttribute('data-deck-panel') === target ? 'grid' : 'none';
      });
    });
  });

  // 7. FAQ Accordion
  document.querySelectorAll('.faq-question').forEach((q) => {
    q.addEventListener('click', () => {
      const item = q.closest('.faq-item');
      const isOpen = item.classList.contains('open');
      document.querySelectorAll('.faq-item').forEach((i) => i.classList.remove('open'));
      if (!isOpen) item.classList.add('open');
    });
  });

  // 8. Quote Builder (Dual Form + WhatsApp)
  const pillOptions = document.querySelectorAll('.pill-option');
  const productHidden = document.querySelector('#selected-products');
  const selectedSet = new Set();

  pillOptions.forEach((pill) => {
    pill.addEventListener('click', () => {
      const val = pill.getAttribute('data-product');
      if (selectedSet.has(val)) {
        selectedSet.delete(val);
        pill.classList.remove('selected');
      } else {
        selectedSet.add(val);
        pill.classList.add('selected');
      }
      if (productHidden) {
        productHidden.value = Array.from(selectedSet).join(', ');
      }
    });
  });

  const areaSlider = document.querySelector('#area-slider');
  const areaDisplay = document.querySelector('#area-display');
  if (areaSlider && areaDisplay) {
    areaSlider.addEventListener('input', () => {
      areaDisplay.textContent = `${Number(areaSlider.value).toLocaleString()} sq.ft.`;
    });
  }

  const quoteForm = document.querySelector('#trinity-quote-form');
  const waSendBtn = document.querySelector('#send-whatsapp-quote');

  const buildQuoteMessage = () => {
    const name = (document.querySelector('#q-name')?.value || '').trim();
    const phone = (document.querySelector('#q-phone')?.value || '').trim();
    const location = (document.querySelector('#q-location')?.value || 'Ernakulam / Kerala').trim();
    const projectType = (document.querySelector('#q-type')?.value || 'Residential').trim();
    const products = Array.from(selectedSet).length ? Array.from(selectedSet).join(', ') : 'General Product Inquiry';
    const area = areaSlider ? `${areaSlider.value} sq.ft.` : 'Not specified';
    const notes = (document.querySelector('#q-notes')?.value || '').trim();
    return `Hello Trinity Build Mart,%0A%0AI would like a quote for genuine branded materials:%0A• Name: ${encodeURIComponent(name || 'Customer')}%0A• Phone: ${encodeURIComponent(phone || 'N/A')}%0A• Location: ${encodeURIComponent(location)}%0A• Property Type: ${encodeURIComponent(projectType)}%0A• Products: ${encodeURIComponent(products)}%0A• Approx. Area: ${encodeURIComponent(area)}%0A• Notes: ${encodeURIComponent(notes || 'None')}`;
  };

  if (waSendBtn) {
    waSendBtn.addEventListener('click', () => {
      const url = `https://wa.me/917034911555?text=${buildQuoteMessage()}`;
      window.open(url, '_blank', 'noopener');
    });
  }

  if (quoteForm) {
    quoteForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const ref = 'TBM-' + Math.floor(100000 + Math.random() * 900000);
      const box = document.querySelector('#quote-success-box');
      if (box) {
        const refEl = box.querySelector('#quote-ref-id');
        const mailFallback = box.querySelector('#quote-email-fallback');
        if (refEl) refEl.textContent = ref;
        if (mailFallback) {
          const subject = encodeURIComponent(`Quote Request [${ref}] — Trinity Build Mart`);
          const body = buildQuoteMessage().replace(/%0A/g, '\n');
          mailFallback.href = `mailto:sales@trinitybuildmart.com,trinitybuildmartsales@gmail.com?subject=${subject}&body=${encodeURIComponent(decodeURIComponent(body))}`;
        }
        box.style.display = 'block';
        box.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      }
    });
  }
});
