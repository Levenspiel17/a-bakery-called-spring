/* A Bakery Called Spring — v2 site interactions (no dependencies, no network calls)
   snowfall · sticky nav + scroll progress · prologue toggle · lookbook filter
   · lightbox · pitch-card builder */
(function () {
  "use strict";

  function $(id) { return document.getElementById(id); }

  /* ------------------------------------------------------------ snowfall */
  function initSnow() {
    var canvas = $("snow");
    if (!canvas) return;
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var ctx = canvas.getContext("2d");
    if (!ctx) return;

    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    var w = 0, h = 0, flakes = [], running = true, raf = 0;

    function size() {
      var rect = canvas.getBoundingClientRect();
      w = Math.max(1, Math.round(rect.width));
      h = Math.max(1, Math.round(rect.height));
      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var count = Math.max(24, Math.min(80, Math.round(w / 15)));
      flakes = [];
      for (var i = 0; i < count; i++) {
        flakes.push({
          x: Math.random() * w, y: Math.random() * h,
          r: 0.7 + Math.random() * 1.9,
          vy: 0.25 + Math.random() * 0.75,
          vx: -0.25 + Math.random() * 0.5,
          a: 0.25 + Math.random() * 0.55,
          p: Math.random() * Math.PI * 2,
          s: 0.006 + Math.random() * 0.012
        });
      }
    }

    function tick() {
      if (!running) return;
      ctx.clearRect(0, 0, w, h);
      for (var i = 0; i < flakes.length; i++) {
        var f = flakes[i];
        f.p += f.s; f.y += f.vy; f.x += f.vx + Math.sin(f.p) * 0.35;
        if (f.y > h + 4) { f.y = -4; f.x = Math.random() * w; }
        if (f.x < -4) f.x = w + 4;
        if (f.x > w + 4) f.x = -4;
        ctx.beginPath();
        ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2);
        ctx.fillStyle = "rgba(247, 238, 220, " + f.a.toFixed(3) + ")";
        ctx.fill();
      }
      raf = window.requestAnimationFrame(tick);
    }

    size();
    tick();

    var resizeTimer = 0;
    window.addEventListener("resize", function () {
      window.clearTimeout(resizeTimer);
      resizeTimer = window.setTimeout(size, 150);
    });

    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (entries) {
        var visible = entries[0] && entries[0].isIntersecting;
        if (visible && !running) { running = true; tick(); }
        else if (!visible && running) { running = false; window.cancelAnimationFrame(raf); }
      }, { threshold: 0 }).observe(canvas);
    }
  }

  /* ------------------------------------------- header, progress, active nav */
  function initHeader() {
    var header = $("site-header");
    if (!header) return;
    var bar = $("scroll-bar");
    var toggle = $("nav-toggle");
    var nav = $("site-nav");
    var links = nav ? Array.prototype.slice.call(nav.querySelectorAll('a[href^="#"]')) : [];
    var sections = links.map(function (a) { return document.getElementById(a.getAttribute("href").slice(1)); }).filter(Boolean);

    function closeNav() {
      header.classList.remove("nav-open");
      if (toggle) { toggle.setAttribute("aria-expanded", "false"); toggle.setAttribute("aria-label", "Open menu"); }
    }
    function openNav() {
      header.classList.add("nav-open");
      if (toggle) { toggle.setAttribute("aria-expanded", "true"); toggle.setAttribute("aria-label", "Close menu"); }
    }

    if (toggle) {
      toggle.addEventListener("click", function () {
        if (header.classList.contains("nav-open")) closeNav(); else openNav();
      });
    }
    links.forEach(function (a) { a.addEventListener("click", closeNav); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && header.classList.contains("nav-open")) closeNav(); });
    window.addEventListener("resize", function () { if (window.innerWidth > 960) closeNav(); });

    var ticking = false;
    function update() {
      ticking = false;
      var y = window.scrollY || window.pageYOffset || 0;
      header.classList.toggle("is-scrolled", y > 12);
      if (bar) {
        var max = document.documentElement.scrollHeight - window.innerHeight;
        var pct = max > 0 ? Math.min(100, Math.max(0, (y / max) * 100)) : 0;
        bar.style.width = pct.toFixed(1) + "%";
      }
      var probe = 150;
      var activeId = sections.length ? sections[0].id : "";
      for (var i = 0; i < sections.length; i++) {
        var r = sections[i].getBoundingClientRect();
        if (r.top <= probe) activeId = sections[i].id;
      }
      if (y + window.innerHeight >= document.documentElement.scrollHeight - 4 && sections.length) {
        activeId = sections[sections.length - 1].id;
      }
      links.forEach(function (a) {
        a.classList.toggle("is-active", a.getAttribute("href") === "#" + activeId);
      });
    }
    function onScroll() { if (!ticking) { ticking = true; window.requestAnimationFrame(update); } }
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    update();
  }

  /* ------------------------------------------------------- prologue toggle */
  function initPrologue() {
    var btn = $("prologue-toggle");
    var more = $("prologue-more");
    var note = $("prologue-toggle-note");
    if (!btn || !more) return;
    var collapsedNote = note ? note.textContent : "";
    btn.addEventListener("click", function () {
      var expanded = btn.getAttribute("aria-expanded") === "true";
      if (expanded) {
        more.hidden = true;
        btn.setAttribute("aria-expanded", "false");
        btn.innerHTML = 'Read the full prologue <span class="toggle-arrow" aria-hidden="true">↓</span>';
        if (note) note.textContent = collapsedNote;
      } else {
        more.hidden = false;
        btn.setAttribute("aria-expanded", "true");
        btn.innerHTML = 'Show less <span class="toggle-arrow" aria-hidden="true">↑</span>';
        if (note) note.textContent = "That's the whole prologue — Chapter One begins on launch day.";
      }
    });
  }

  /* ------------------------------------------------------- lookbook filter */
  function initLookbook() {
    var wrap = $("lookbook-filters");
    var grid = $("lookbook-grid");
    if (!wrap || !grid) return;
    var buttons = Array.prototype.slice.call(wrap.querySelectorAll(".filter"));
    var cards = Array.prototype.slice.call(grid.querySelectorAll(".photocard"));
    buttons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var f = btn.getAttribute("data-filter") || "all";
        buttons.forEach(function (b) {
          var active = b === btn;
          b.classList.toggle("is-active", active);
          b.setAttribute("aria-pressed", active ? "true" : "false");
        });
        cards.forEach(function (card) {
          var tags = (card.getAttribute("data-tags") || "").split(/\s+/);
          var show = f === "all" || tags.indexOf(f) !== -1;
          card.classList.toggle("is-hidden", !show);
        });
      });
    });
  }

  /* -------------------------------------------------------------- lightbox */
  function initLightbox() {
    var box = $("lightbox");
    if (!box) return;
    var img = $("lightbox-img");
    var titleEl = $("lightbox-title");
    var subEl = $("lightbox-sub");
    var countEl = $("lightbox-count");
    var closeBtn = $("lightbox-close");
    var prevBtn = $("lightbox-prev");
    var nextBtn = $("lightbox-next");
    var items = [];
    var current = 0;
    var lastFocus = null;

    function visibleFor(group) {
      return Array.prototype.slice.call(document.querySelectorAll('[data-lb-group="' + group + '"]')).filter(function (el) {
        return !el.classList.contains("is-hidden") && el.offsetParent !== null;
      });
    }

    function show(i) {
      if (!items.length) return;
      current = (i + items.length) % items.length;
      var it = items[current];
      img.src = it.src;
      img.alt = it.alt || "";
      if (titleEl) titleEl.textContent = it.title || "";
      if (subEl) subEl.textContent = it.sub || "";
      if (countEl) countEl.textContent = (current + 1) + " / " + items.length;
    }

    function open(trigger) {
      var group = trigger.getAttribute("data-lb-group");
      var list = visibleFor(group);
      items = list.map(function (el) {
        var im = el.querySelector("img");
        return {
          src: im ? im.getAttribute("src") : "",
          alt: im ? im.getAttribute("alt") : "",
          title: el.getAttribute("data-title") || "",
          sub: el.getAttribute("data-sub") || ""
        };
      });
      var idx = list.indexOf(trigger);
      if (idx < 0) idx = parseInt(trigger.getAttribute("data-lb-index"), 10) || 0;
      lastFocus = trigger;
      box.hidden = false;
      document.body.classList.add("lb-open");
      show(idx);
      if (closeBtn) closeBtn.focus();
    }

    function close() {
      box.hidden = true;
      document.body.classList.remove("lb-open");
      if (lastFocus && typeof lastFocus.focus === "function") lastFocus.focus();
      lastFocus = null;
    }

    document.addEventListener("click", function (e) {
      var trigger = e.target.closest ? e.target.closest("[data-lb-group]") : null;
      if (trigger) { e.preventDefault(); open(trigger); return; }
      if (e.target.closest && e.target.closest("[data-lb-close]")) close();
    });
    if (closeBtn) closeBtn.addEventListener("click", close);
    if (prevBtn) prevBtn.addEventListener("click", function () { show(current - 1); });
    if (nextBtn) nextBtn.addEventListener("click", function () { show(current + 1); });
    document.addEventListener("keydown", function (e) {
      if (box.hidden) return;
      if (e.key === "Escape") close();
      else if (e.key === "ArrowLeft") show(current - 1);
      else if (e.key === "ArrowRight") show(current + 1);
    });
  }

  /* --------------------------------------------------------- pitch builder */
  var STORAGE_KEY = "hearthline-pitch-v1";

  function initPitch() {
    var form = $("pitch-form");
    if (!form) return;

    var cat = $("pitch-category");
    var nameIn = $("pitch-name");
    var textIn = $("pitch-text");
    var creditIn = $("pitch-credit");
    var count = $("pitch-count");
    var status = $("pitch-status");
    var card = $("pitch-card");
    var cardBody = card ? card.querySelector(".pitch-card-body") : null;
    var cardEmpty = card ? card.querySelector(".pitch-card-empty") : null;
    var cardCat = $("card-cat");
    var cardName = $("card-name");
    var cardText = $("card-text");
    var cardCredit = $("card-credit");
    var cardWhen = $("card-when");
    var copyBtn = $("pitch-copy");
    var clearBtn = $("pitch-clear");
    var subjectText = $("subject-text");
    var subjectCopy = $("subject-copy");

    function setStatus(msg, kind) {
      if (!status) return;
      status.textContent = msg || "";
      status.className = "pitch-status" + (kind ? " " + kind : "");
    }

    function updateCount() {
      if (!count || !textIn) return;
      var n = textIn.value.length;
      count.textContent = String(n);
      var boxEl = count.parentElement;
      if (boxEl) boxEl.classList.toggle("over", n >= 280);
    }

    function syncSubject() {
      if (subjectText && cat) subjectText.textContent = "Hearthline #2 pitch — " + cat.value;
    }

    function readForm() {
      return {
        category: cat ? cat.value : "Café menu item",
        name: (nameIn ? nameIn.value : "").trim(),
        text: (textIn ? textIn.value : "").trim(),
        credit: (creditIn ? creditIn.value : "").trim()
      };
    }

    function formatWhen(iso) {
      try {
        var d = new Date(iso);
        return d.toLocaleString(undefined, { month: "short", day: "numeric", hour: "2-digit", minute: "2-digit" });
      } catch (e) { return ""; }
    }

    function renderCard(data) {
      if (!card) return;
      if (!data || !data.name || !data.text) {
        card.classList.add("is-empty");
        if (cardBody) cardBody.hidden = true;
        if (cardEmpty) cardEmpty.hidden = false;
        if (clearBtn) clearBtn.hidden = true;
        return;
      }
      card.classList.remove("is-empty");
      if (cardEmpty) cardEmpty.hidden = true;
      if (cardBody) cardBody.hidden = false;
      if (cardCat) cardCat.textContent = data.category;
      if (cardName) cardName.textContent = data.name;
      if (cardText) cardText.textContent = data.text;
      if (cardCredit) cardCredit.textContent = data.credit ? "Pitched by " + data.credit : "Pitched anonymously";
      if (cardWhen) cardWhen.textContent = data.savedAt ? "saved " + formatWhen(data.savedAt) : "";
      if (clearBtn) clearBtn.hidden = false;
    }

    function pitchToText(d) {
      return [
        "HEARTHLINE #2 PITCH — " + d.category,
        "Name: " + d.name,
        "Pitch: " + d.text,
        "Credit: " + (d.credit || "anonymous"),
        "",
        "Subject: Hearthline #2 pitch — " + d.category
      ].join("\n");
    }

    function legacyCopy(text) {
      try {
        var ta = document.createElement("textarea");
        ta.value = text;
        ta.setAttribute("readonly", "");
        ta.style.position = "fixed"; ta.style.top = "-1000px"; ta.style.opacity = "0";
        document.body.appendChild(ta);
        ta.select();
        var ok = document.execCommand("copy");
        document.body.removeChild(ta);
        return ok;
      } catch (e) { return false; }
    }

    function copyText(text) {
      if (navigator.clipboard && window.isSecureContext) {
        return navigator.clipboard.writeText(text).catch(function () { return legacyCopy(text); });
      }
      return Promise.resolve(legacyCopy(text));
    }

    function save(d) {
      d.savedAt = new Date().toISOString();
      try { window.localStorage.setItem(STORAGE_KEY, JSON.stringify(d)); } catch (e) { /* storage may be unavailable */ }
      return d;
    }

    function restore() {
      try {
        var raw = window.localStorage.getItem(STORAGE_KEY);
        if (!raw) return null;
        var data = JSON.parse(raw);
        if (!data || !data.name || !data.text) return null;
        if (cat && data.category) cat.value = data.category;
        if (nameIn) nameIn.value = data.name;
        if (textIn) textIn.value = data.text;
        if (creditIn) creditIn.value = data.credit || "";
        return data;
      } catch (e) { return null; }
    }

    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var d = readForm();
      if (!d.name || !d.text) {
        setStatus("Give your idea a name and one or two sentences first, then press Save again.", "warn");
        if (!d.name && nameIn) nameIn.focus(); else if (textIn) textIn.focus();
        return;
      }
      d = save(d);
      renderCard(d);
      setStatus("Saved in this browser only — nothing has been sent. Submissions open on launch day (see “How to send it” below).", "ok");
    });

    if (copyBtn) {
      copyBtn.addEventListener("click", function () {
        var d = readForm();
        if (!d.name || !d.text) {
          setStatus("There's nothing to copy yet — name your idea and write a sentence or two first.", "warn");
          return;
        }
        Promise.resolve(copyText(pitchToText(d))).then(function (ok) {
          if (ok === false) setStatus("Your browser blocked the clipboard. Select your draft card text and copy it by hand.", "warn");
          else setStatus("Pitch copied to your clipboard. Keep it safe until the submission address opens on launch day.", "ok");
        });
      });
    }

    if (clearBtn) {
      clearBtn.addEventListener("click", function () {
        try { window.localStorage.removeItem(STORAGE_KEY); } catch (e) { /* ignore */ }
        if (nameIn) nameIn.value = "";
        if (textIn) textIn.value = "";
        if (creditIn) creditIn.value = "";
        updateCount();
        renderCard(null);
        setStatus("Saved draft cleared from this browser.", "");
      });
    }

    if (cat) cat.addEventListener("change", syncSubject);

    if (subjectCopy) {
      subjectCopy.addEventListener("click", function () {
        var s = subjectText ? subjectText.textContent : "";
        Promise.resolve(copyText(s)).then(function (ok) {
          if (ok === false) setStatus("Your browser blocked the clipboard — the subject line is shown in the box to copy by hand.", "warn");
          else setStatus("Subject line copied.", "ok");
        });
      });
    }

    if (textIn) textIn.addEventListener("input", updateCount);

    var restored = restore();
    updateCount();
    syncSubject();
    if (restored) {
      renderCard(restored);
      setStatus("Your saved draft was restored from this browser. It has not been submitted.", "");
    } else {
      renderCard(null);
    }
  }

  function boot() {
    initSnow();
    initHeader();
    initPrologue();
    initLookbook();
    initLightbox();
    initPitch();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
