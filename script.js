const root = document.documentElement;
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = (selector, scope = document) => scope.querySelector(selector);
const $$ = (selector, scope = document) => [...scope.querySelectorAll(selector)];

// Menu plein écran. Sans JavaScript, le lien « Menu » descend vers les liens du pied de page.
const menu = $('#menu');
$('.menu-open').addEventListener('click', (event) => { event.preventDefault(); menu.showModal(); });
$('.menu-close').addEventListener('click', () => menu.close());
$$('a', menu).forEach((link) => link.addEventListener('click', () => menu.close()));

// Clair / sombre.
const themeButton = $('.theme');
const isDark = () => (root.dataset.theme
  ? root.dataset.theme === 'dark'
  : matchMedia('(prefers-color-scheme: dark)').matches);
themeButton.setAttribute('aria-pressed', isDark());
themeButton.addEventListener('click', () => {
  root.dataset.theme = isDark() ? 'light' : 'dark';
  themeButton.setAttribute('aria-pressed', isDark());
  try { localStorage.setItem('theme', root.dataset.theme); } catch (e) { /* navigation privée */ }
});

// Images de jeu en fond d'accueil : chargées après coup, avec un bouton pause.
const video = $('.hero-video');
if (video) {
  const toggle = $('.reel-toggle');
  let stopped = calm || Boolean(navigator.connection && navigator.connection.saveData);
  const sync = () => {
    toggle.textContent = stopped ? toggle.dataset.resume : toggle.dataset.pause;
    toggle.setAttribute('aria-label', `${toggle.textContent} : ${toggle.dataset.label}`);
  };
  const play = () => {
    // Version plus légère sur les petits écrans.
    if (!video.src) video.src = matchMedia('(max-width: 900px)').matches ? video.dataset.srcMobile : video.dataset.src;
    video.play().catch((error) => {
      if (error.name !== 'AbortError') { stopped = true; sync(); } // AbortError : pause demandée entre-temps
    });
  };
  toggle.hidden = false;
  toggle.addEventListener('click', () => {
    stopped = !stopped;
    sync();
    if (stopped) video.pause(); else play();
  });
  new IntersectionObserver(([entry]) => {
    if (entry.isIntersecting && !stopped) play(); else video.pause();
  }).observe(video);
  sync();
}

// Carrousel en éventail : l'image active au centre, les voisines tournées en profondeur.
$$('.flow').forEach((box) => {
  const deck = $('.deck', box);
  const slides = [...deck.children];
  const total = slides.length;
  const pause = $('.pause', box);
  const section = box.closest('.featured');
  const auto = box.hasAttribute('data-autoplay');
  let index = 0;
  let paused = calm; // pas de défilement automatique si l'on réduit les animations
  let hover = false;
  let focus = false;
  let visible = false;
  let timer;
  let start = null;
  let swiped = false;

  const segments = slides.map((_, i) => {
    const segment = document.createElement('button');
    segment.type = 'button';
    segment.setAttribute('aria-label', `${i + 1} / ${total}`);
    segment.addEventListener('click', () => go(i));
    $('.segments', box).append(segment);
    return segment;
  });

  function schedule() {
    clearTimeout(timer);
    box.classList.remove('playing');
    if (!auto || paused || hover || focus || !visible) return;
    void box.offsetWidth; // relance la barre de progression depuis zéro
    box.classList.add('playing');
    timer = setTimeout(() => (document.hidden ? schedule() : go(index + 1)), 6000);
  }

  function go(i) {
    index = (i + total) % total;
    slides.forEach((slide, n) => {
      let d = (n - index + total) % total;
      if (d > total / 2) d -= total;
      const active = d === 0;
      slide.style.setProperty('--d', d);
      slide.style.setProperty('--a', Math.abs(d));
      slide.classList.toggle('is-active', active);
      slide.classList.toggle('far', Math.abs(d) > 2);
      slide.setAttribute('aria-hidden', !active);
      $('a', slide).tabIndex = active ? 0 : -1;
    });
    segments.forEach((segment, n) => segment.setAttribute('aria-current', n === index));
    const colour = slides[index].style.getPropertyValue('--c');
    if (section && colour) section.style.setProperty('--c', colour);
    schedule();
  }

  function label() {
    if (pause) pause.textContent = paused ? pause.dataset.resume : pause.dataset.pause;
  }

  // Une image de côté vient au centre au lieu d'ouvrir son lien.
  slides.forEach((slide, n) => slide.addEventListener('click', (event) => {
    if (n === index && !swiped) return;
    event.preventDefault();
    if (!swiped) go(n);
  }));
  // Glisser à la souris ou au doigt.
  deck.addEventListener('pointerdown', (event) => { start = event.clientX; swiped = false; });
  deck.addEventListener('pointerup', (event) => {
    if (start === null) return;
    const distance = event.clientX - start;
    start = null;
    if (Math.abs(distance) < 45) return;
    swiped = true;
    go(index + (distance < 0 ? 1 : -1));
  });
  deck.addEventListener('pointercancel', () => { start = null; });

  $('.prev', box).addEventListener('click', () => go(index - 1));
  $('.next', box).addEventListener('click', () => go(index + 1));
  box.addEventListener('keydown', (event) => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    go(index + (event.key === 'ArrowRight' ? 1 : -1));
  });
  if (pause) pause.addEventListener('click', () => { paused = !paused; label(); schedule(); });
  box.addEventListener('pointerenter', (event) => { if (event.pointerType === 'mouse') { hover = true; schedule(); } });
  box.addEventListener('pointerleave', () => { hover = false; schedule(); });
  // Seul le focus clavier suspend : un clic sur un bouton ne doit pas figer le défilement.
  box.addEventListener('focusin', (event) => { focus = event.target.matches(':focus-visible') && event.target !== pause; schedule(); });
  box.addEventListener('focusout', () => { focus = false; schedule(); });
  new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; schedule(); }, { threshold: 0.4 }).observe(box);

  box.classList.add('ready');
  $('.controls', box).hidden = false;
  label();
  go(0);
});

// Tri des projets. Sans JavaScript, tous les projets restent affichés dans l'ordre des catégories.
const filters = $$('.filters a');
if (filters.length) {
  const list = $('.tiles');
  const tiles = $$('li', list); // l'ordre d'origine sert de tri « Catégorie »
  const genre = $('#genre');
  const sort = $('#sort');
  const orders = {
    recent: (a, b) => b.dataset.date.localeCompare(a.dataset.date),
    old: (a, b) => a.dataset.date.localeCompare(b.dataset.date),
    name: (a, b) => a.dataset.name.localeCompare(b.dataset.name, root.lang),
  };
  let category = '';

  const show = () => {
    filters.forEach((link) => link.setAttribute('aria-current', link.dataset.cat === category));
    const ordered = orders[sort.value] ? [...tiles].sort(orders[sort.value]) : tiles;
    let shown = 0;
    ordered.forEach((tile) => {
      list.append(tile);
      tile.hidden = (Boolean(category) && tile.dataset.cat !== category)
        || (Boolean(genre.value) && tile.dataset.genre !== genre.value);
      tile.classList.remove('enter', 'reveal', 'in');
      if (tile.hidden) return;
      tile.style.setProperty('--i', shown);
      shown += 1;
      void tile.offsetWidth;
      tile.classList.add('enter');
    });
    $('.shown strong').textContent = shown;
    $('.none').hidden = shown > 0;
  };

  filters.forEach((link) => link.addEventListener('click', (event) => {
    event.preventDefault();
    category = link.dataset.cat;
    show();
  }));
  genre.addEventListener('change', show);
  sort.addEventListener('change', show);
  $('.none button').addEventListener('click', () => {
    category = '';
    genre.value = '';
    show();
  });
  $('.sorting').hidden = false;

  // Arrivée depuis une page projet : index.html#ia affiche la catégorie.
  const fromHash = () => {
    const wanted = location.hash.slice(1);
    if (!filters.some((link) => link.dataset.cat && link.dataset.cat === wanted)) return;
    category = wanted;
    genre.value = '';
    show();
    $('#projects').scrollIntoView();
  };
  addEventListener('hashchange', fromHash);
  fromHash();
}

// Apparition au défilement (le contenu reste visible sans JavaScript).
if (!calm) {
  const reveal = new IntersectionObserver((entries) => entries.forEach((entry) => {
    if (!entry.isIntersecting) return;
    entry.target.classList.add('in');
    reveal.unobserve(entry.target);
  }), { rootMargin: '0px 0px -40px 0px' });
  // Les titres sont observés par leur parent : un titre masqué par clip-path ne serait jamais « vu ».
  const titles = new IntersectionObserver((entries) => entries.forEach((entry) => {
    if (!entry.isIntersecting) return;
    $$(':scope > h2', entry.target).forEach((title) => title.classList.add('in'));
    titles.unobserve(entry.target);
  }), { rootMargin: '0px 0px -40px 0px' });

  $$('main h2').forEach((title) => { title.classList.add('reveal'); titles.observe(title.parentElement); });
  $$('.tiles li:not(.enter):not([hidden]), .about-text, blockquote, .specs > div, .skills > div, .prose, .timeline li, footer .mail').forEach((element) => {
    element.classList.add('reveal');
    reveal.observe(element);
  });
}

// YouTube n'est chargé qu'au clic. Sans JavaScript, le lien ouvre YouTube.
$$('.yt').forEach((link) => {
  link.addEventListener('click', (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    const frame = document.createElement('iframe');
    frame.src = `https://www.youtube-nocookie.com/embed/${link.dataset.id}?autoplay=1`;
    frame.title = link.dataset.title;
    frame.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    frame.allowFullscreen = true;
    frame.referrerPolicy = 'strict-origin-when-cross-origin';
    const box = document.createElement('div');
    box.className = link.className;
    box.append(frame);
    link.replaceWith(box);
    frame.focus();
  });
});
