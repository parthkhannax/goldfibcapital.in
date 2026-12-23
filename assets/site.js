/* ==========================================================================
   Goldfib Capital · Interaction & Micro-Interaction Engine
   - Easing: Decisive spring curves
   - Live High-Speed Search with live result counts
   - Grid vs Institutional Ledger View Switcher
   - Dynamic Scroll-Spy Table of Contents
   - Accessible keyboard focus and mobile navigation
   ========================================================================== */

(function () {
  'use strict';

  var $$ = function (sel, ctx) {
    return Array.prototype.slice.call((ctx || document).querySelectorAll(sel));
  };

  // 1. Reading Progress Bar & Scroll Spy for Table of Contents
  var progressBar = document.getElementById('progress');
  var tocLinks = $$('.toc a[href^="#"]');
  var headings = tocLinks.map(function (a) {
    var id = a.getAttribute('href').slice(1);
    return document.getElementById(id);
  }).filter(Boolean);

  function handleScroll() {
    var docEl = document.documentElement;
    var totalHeight = docEl.scrollHeight - docEl.clientHeight;
    if (progressBar && totalHeight > 0) {
      progressBar.style.width = ((docEl.scrollTop / totalHeight) * 100) + '%';
    }

    if (!tocLinks.length || !headings.length) return;

    var scrollY = window.pageYOffset || docEl.scrollTop;
    var currentActive = null;

    for (var i = 0; i < headings.length; i++) {
      var top = headings[i].getBoundingClientRect().top;
      if (top <= 160) {
        currentActive = tocLinks[i];
      }
    }

    tocLinks.forEach(function (link) {
      link.classList.toggle('on', link === currentActive);
    });
  }

  window.addEventListener('scroll', handleScroll, { passive: true });
  handleScroll();

  // 2. Library Instant Search, Topic & Level Filtering + Sorting
  var searchInput = document.getElementById('lib-q');
  var sortSelect = document.getElementById('lib-sort');
  var pillButtons = $$('.pill[data-filter]');
  var levelButtons = $$('.lv[data-level]');
  var clusters = $$('.cluster');
  var allCards = $$('.card');
  var noResults = document.querySelector('.no-results');
  var resultsCounter = document.getElementById('results-count');

  var currentTopic = 'all';
  var currentLevel = 'all';

  function sortClusterCards(mode) {
    clusters.forEach(function (cluster) {
      var grid = cluster.querySelector('.card-grid');
      if (!grid) return;
      var cards = $$('.card', grid);
      cards.sort(function (a, b) {
        if (mode === 'newest') {
          var da = a.getAttribute('data-date') || '';
          var db = b.getAttribute('data-date') || '';
          if (db !== da) return db.localeCompare(da);
        } else if (mode === 'words') {
          var wa = parseInt(a.getAttribute('data-words') || '0', 10);
          var wb = parseInt(b.getAttribute('data-words') || '0', 10);
          if (wb !== wa) return wb - wa;
        } else if (mode === 'alpha') {
          return (a.getAttribute('data-title') || '').localeCompare(b.getAttribute('data-title') || '');
        } else {
          var pa = parseInt(a.getAttribute('data-pillar') || '0', 10);
          var pb = parseInt(b.getAttribute('data-pillar') || '0', 10);
          if (pb !== pa) return pb - pa;
          var la = parseInt(a.getAttribute('data-lv-rank') || '1', 10);
          var lb = parseInt(b.getAttribute('data-lv-rank') || '1', 10);
          if (la !== lb) return la - lb;
        }
        return (a.getAttribute('data-title') || '').localeCompare(b.getAttribute('data-title') || '');
      });
      cards.forEach(function (c) { grid.appendChild(c); });
    });
  }

  function syncUrlState() {
    if (!window.history || !window.history.replaceState || !clusters.length) return;
    var params = new URLSearchParams(window.location.search);
    if (currentTopic !== 'all') params.set('topic', currentTopic); else params.delete('topic');
    if (currentLevel !== 'all') params.set('level', currentLevel); else params.delete('level');
    var q = searchInput ? searchInput.value.trim() : '';
    if (q) params.set('q', q); else params.delete('q');
    var qs = params.toString();
    var next = window.location.pathname + (qs ? '?' + qs : '') + window.location.hash;
    try { window.history.replaceState(null, '', next); } catch (e) {}
  }

  function filterLibrary() {
    var query = searchInput ? searchInput.value.trim().toLowerCase() : '';
    var tokens = query ? query.split(/\s+/) : [];
    var visibleTotal = 0;

    clusters.forEach(function (cluster) {
      var clusterCards = $$('.card', cluster);
      var clusterVisible = 0;

      clusterCards.forEach(function (card) {
        var cardTopic = card.getAttribute('data-cluster') || '';
        var cardLevel = card.getAttribute('data-level') || '';
        var searchIndex = (card.getAttribute('data-search') || '').toLowerCase();

        var matchesTopic = (currentTopic === 'all' || cardTopic === currentTopic);
        var matchesLevel = (currentLevel === 'all' || cardLevel === currentLevel);
        var matchesQuery = !tokens.length || tokens.every(function (token) {
          return searchIndex.indexOf(token) !== -1;
        });

        var isVisible = matchesTopic && matchesLevel && matchesQuery;
        card.style.display = isVisible ? '' : 'none';

        if (isVisible) {
          clusterVisible++;
          visibleTotal++;
        }
      });

      cluster.style.display = clusterVisible > 0 ? '' : 'none';
    });

    if (noResults) {
      noResults.hidden = visibleTotal > 0;
    }

    if (resultsCounter) {
      resultsCounter.textContent = visibleTotal;
    }
    syncUrlState();
  }

  pillButtons.forEach(function (pill) {
    pill.addEventListener('click', function () {
      currentTopic = pill.getAttribute('data-filter') || 'all';
      pillButtons.forEach(function (btn) {
        var isTarget = btn === pill;
        btn.classList.toggle('on', isTarget);
        btn.setAttribute('aria-pressed', isTarget ? 'true' : 'false');
      });
      filterLibrary();
    });
  });

  levelButtons.forEach(function (btn) {
    btn.addEventListener('click', function () {
      currentLevel = btn.getAttribute('data-level') || 'all';
      levelButtons.forEach(function (b) {
        b.classList.toggle('on', b === btn);
      });
      filterLibrary();
    });
  });

  if (sortSelect) {
    sortSelect.addEventListener('change', function () {
      sortClusterCards(sortSelect.value);
    });
  }

  if (searchInput) {
    searchInput.addEventListener('input', filterLibrary);
    window.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && document.activeElement === searchInput) {
        searchInput.value = '';
        filterLibrary();
        searchInput.blur();
      }
    });
  }

  // Hydrate initial filter state from URL query params
  if (clusters.length && window.location.search) {
    var initParams = new URLSearchParams(window.location.search);
    var t = initParams.get('topic');
    var lv = initParams.get('level');
    var q = initParams.get('q');
    var dirty = false;
    if (t) {
      var targetPill = pillButtons.find(function (b) { return b.getAttribute('data-filter') === t; });
      if (targetPill) {
        currentTopic = t;
        pillButtons.forEach(function (b) {
          var on = b === targetPill;
          b.classList.toggle('on', on);
          b.setAttribute('aria-pressed', on ? 'true' : 'false');
        });
        dirty = true;
      }
    }
    if (lv) {
      var targetLv = levelButtons.find(function (b) { return b.getAttribute('data-level') === lv; });
      if (targetLv) {
        currentLevel = lv;
        levelButtons.forEach(function (b) { b.classList.toggle('on', b === targetLv); });
        dirty = true;
      }
    }
    if (q && searchInput) {
      searchInput.value = q;
      dirty = true;
    }
    if (dirty) filterLibrary();
  }

  // 3. View Switcher (Grid vs Institutional Ledger View)
  var viewGridBtn = document.getElementById('view-grid');
  var viewLedgerBtn = document.getElementById('view-ledger');
  var libraryContainer = document.querySelector('.library-container');

  function setView(mode) {
    if (!libraryContainer) return;
    if (mode === 'ledger') {
      libraryContainer.classList.add('mode-ledger');
      if (viewLedgerBtn) viewLedgerBtn.classList.add('on');
      if (viewGridBtn) viewGridBtn.classList.remove('on');
      try { localStorage.setItem('goldfib_lib_view', 'ledger'); } catch (e) {}
    } else {
      libraryContainer.classList.remove('mode-ledger');
      if (viewGridBtn) viewGridBtn.classList.add('on');
      if (viewLedgerBtn) viewLedgerBtn.classList.remove('on');
      try { localStorage.setItem('goldfib_lib_view', 'grid'); } catch (e) {}
    }
  }

  if (viewGridBtn && viewLedgerBtn) {
    viewGridBtn.addEventListener('click', function () { setView('grid'); });
    viewLedgerBtn.addEventListener('click', function () { setView('ledger'); });
    try {
      var savedView = localStorage.getItem('goldfib_lib_view');
      if (savedView === 'ledger') setView('ledger');
    } catch (e) {}
  }

  // 4. Mobile Navigation Toggle
  var nav = document.querySelector('.nav');
  var navToggle = document.querySelector('.nav-toggle');
  if (nav && navToggle) {
    navToggle.addEventListener('click', function () {
      var isOpen = nav.classList.toggle('open');
      navToggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
    });
  }
})();
