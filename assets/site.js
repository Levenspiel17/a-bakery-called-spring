/* A Bakery Called Spring — site interactions (no dependencies, no network calls) */
(function () {
  "use strict";

  /* ------------------------------------------------------------ snowfall */
  function initSnow() {
    var canvas = document.getElementById("snow");
    if (!canvas) return;
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var ctx = canvas.getContext("2d");
    if (!ctx) return;

    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    var w = 0;
    var h = 0;
    var flakes = [];
    var running = true;
    var raf = 0;

    function size() {
      var rect = canvas.getBoundingClientRect();
      w = Math.max(1, Math.round(rect.width));
      h = Math.max(1, Math.round(rect.height));
      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var count = Math.max(26, Math.min(80, Math.round(w / 15)));
      flakes = [];
      for (var i = 0; i < count; i++) {
        flakes.push({
          x: Math.random() * w,
          y: Math.random() * h,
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
        f.p += f.s;
        f.y += f.vy;
        f.x += f.vx + Math.sin(f.p) * 0.35;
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
        if (visible && !running) {
          running = true;
          tick();
        } else if (!visible && running) {
          running = false;
          window.cancelAnimationFrame(raf);
        }
      }, { threshold: 0 }).observe(canvas);
    }
  }

  /* -------------------------------------------------------- pitch builder */
  var STORAGE_KEY = "hearthline-pitch-v1";

  function el(id) {
    return document.getElementById(id);
  }

  function initPitch() {
    var form = el("pitch-form");
    if (!form) return;

    var cat = el("pitch-category");
    var nameIn = el("pitch-name");
    var textIn = el("pitch-text");
    var creditIn = el("pitch-credit");
    var count = el("pitch-count");
    var status = el("pitch-status");
    var card = el("pitch-card");
    var cardBody = card ? card.querySelector(".pitch-card-body") : null;
    var cardEmpty = card ? card.querySelector(".pitch-card-empty") : null;
    var cardCat = el("card-cat");
    var cardName = el("card-name");
    var cardText = el("card-text");
    var cardCredit = el("card-credit");
    var cardWhen = el("card-when");
    var copyBtn = el("pitch-copy");
    var clearBtn = el("pitch-clear");
    var subjectText = el("subject-text");
    var subjectCopy = el("subject-copy");

    function setStatus(msg, kind) {
      if (!status) return;
      status.textContent = msg || "";
      status.className = "pitch-status" + (kind ? " " + kind : "");
    }

    function updateCount() {
      if (!count || !textIn) return;
      var n = textIn.value.length;
      count.textContent = String(n);
      var box = count.parentElement;
      if (box) box.classList.toggle("over", n >= 280);
    }

    function syncSubject() {
      if (subjectText && cat) {
        subjectText.textContent = "Hearthline #2 pitch — " + cat.value;
      }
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
      } catch (e) {
        return "";
      }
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
      var lines = [
        "HEARTHLINE #2 PITCH — " + d.category,
        "Name: " + d.name,
        "Pitch: " + d.text,
        "Credit: " + (d.credit || "anonymous"),
        "",
        "Subject: Hearthline #2 pitch — " + d.category
      ];
      return lines.join("\n");
    }

    function copyText(text) {
      if (navigator.clipboard && window.isSecureContext) {
        return navigator.clipboard.writeText(text).catch(function () { return legacyCopy(text); });
      }
      return Promise.resolve(legacyCopy(text));
    }

    function legacyCopy(text) {
      try {
        var ta = document.createElement("textarea");
        ta.value = text;
        ta.setAttribute("readonly", "");
        ta.style.position = "fixed";
        ta.style.top = "-1000px";
        ta.style.opacity = "0";
        document.body.appendChild(ta);
        ta.select();
        var ok = document.execCommand("copy");
        document.body.removeChild(ta);
        return ok;
      } catch (e) {
        return false;
      }
    }

    function save(d) {
      d.savedAt = new Date().toISOString();
      try {
        window.localStorage.setItem(STORAGE_KEY, JSON.stringify(d));
      } catch (e) { /* storage may be unavailable */ }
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
      } catch (e) {
        return null;
      }
    }

    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var d = readForm();
      if (!d.name || !d.text) {
        setStatus("Give your idea a name and one or two sentences first, then press Save again.", "warn");
        if (!d.name && nameIn) nameIn.focus();
        else if (textIn) textIn.focus();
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
        var text = pitchToText(d);
        Promise.resolve(copyText(text)).then(function (ok) {
          if (ok === false) {
            setStatus("Your browser blocked the clipboard. Select your draft card text and copy it by hand.", "warn");
          } else {
            setStatus("Pitch copied to your clipboard. Keep it safe until the submission address opens on launch day.", "ok");
          }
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
          if (ok === false) {
            setStatus("Your browser blocked the clipboard — the subject line is shown in the box to copy by hand.", "warn");
          } else {
            setStatus("Subject line copied.", "ok");
          }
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
    initPitch();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
