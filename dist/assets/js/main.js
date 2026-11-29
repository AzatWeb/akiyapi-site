/* Akı Yapı — site etkileşimleri. Bağımlılık yok. */
(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const cfg = window.SITE_CFG || {};
  const root = document.documentElement;

  /* ---- 1. Header: kaydırınca arka plan ---- */
  const header = $("#site-header");
  if (header) {
    const onScroll = () => header.classList.toggle("is-scrolled", window.scrollY > 24);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---- 2. Mobil menü: odak tuzağı, kaydırma kilidi, Escape ---- */
  const burger = $("#burger");
  const menu = $("#mobile-menu");
  if (burger && menu) {
    const focusables = () => [burger, ...$$("a, button", menu)];
    const setOpen = (open) => {
      menu.classList.toggle("is-open", open);
      menu.inert = !open;
      root.classList.toggle("menu-open", open);
      burger.setAttribute("aria-expanded", String(open));
      burger.setAttribute("aria-label", open ? "Menüyü kapat" : "Menüyü aç");
      if (open) $("a", menu)?.focus();
    };
    burger.addEventListener("click", () => setOpen(!menu.classList.contains("is-open")));
    $$("a", menu).forEach((a) => a.addEventListener("click", () => setOpen(false)));
    document.addEventListener("keydown", (e) => {
      if (!menu.classList.contains("is-open")) return;
      if (e.key === "Escape") { setOpen(false); burger.focus(); return; }
      if (e.key === "Tab") {
        const f = focusables(), first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
    window.matchMedia("(min-width: 1024px)").addEventListener("change", (m) => { if (m.matches) setOpen(false); });
  }

  /* ---- 3. Hero slayt: duraklat/oynat, noktalar, kaydırma, başlık ---- */
  const hero = $("#hero");
  const slides = $$(".hero__slide");
  if (hero && slides.length > 1) {
    const dots = $$(".hero__dot");
    const toggle = $("#hero-toggle");
    const caption = $("#hero-caption");
    let current = 0, timer = null, userPaused = false, hoverPaused = false;

    const load = (slide) => {
      $$("img[data-src]", slide).forEach((img) => {
        if (img.dataset.srcset) img.srcset = img.dataset.srcset;
        img.src = img.dataset.src;
        img.removeAttribute("data-src"); img.removeAttribute("data-srcset");
      });
    };
    const go = (i) => {
      i = (i + slides.length) % slides.length;
      load(slides[i]);
      load(slides[(i + 1) % slides.length]); // bir sonrakini önceden hazırla
      slides[current].classList.remove("is-active");
      dots[current]?.classList.remove("is-active");
      dots[current]?.setAttribute("aria-current", "false");
      current = i;
      slides[current].classList.add("is-active");
      dots[current]?.classList.add("is-active");
      dots[current]?.setAttribute("aria-current", "true");
      if (caption) {
        caption.href = slides[current].getAttribute("href");
        $(".hero__caption-title", caption).textContent = slides[current].dataset.title;
        $(".hero__caption-sub", caption).textContent = slides[current].dataset.sub;
      }
    };
    const tick = () => { if (!userPaused && !hoverPaused && !document.hidden) go(current + 1); };
    const restart = () => { clearInterval(timer); timer = setInterval(tick, 3500); };
    const renderToggle = () => {
      toggle?.classList.toggle("is-paused", userPaused);
      toggle?.setAttribute("aria-label", userPaused ? "Slaytı oynat" : "Slaytı duraklat");
    };
    toggle?.addEventListener("click", () => { userPaused = !userPaused; renderToggle(); restart(); });
    dots.forEach((d, i) => d.addEventListener("click", () => { go(i); restart(); }));
    // yalnızca fareyle üzerine gelince duraklat (dokunmatikte takılı kalmasın)
    hero.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") hoverPaused = true; });
    hero.addEventListener("pointerleave", (e) => { if (e.pointerType === "mouse") hoverPaused = false; });
    // dokunmatik kaydırma
    let x0 = null, y0 = null;
    hero.addEventListener("touchstart", (e) => { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
    hero.addEventListener("touchend", (e) => {
      if (x0 === null) return;
      const dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
      if (Math.abs(dx) > 48 && Math.abs(dx) > Math.abs(dy) * 1.4) { go(current + (dx < 0 ? 1 : -1)); restart(); }
      x0 = y0 = null;
    }, { passive: true });
    const preload = () => setTimeout(() => slides.forEach(load), 1800);
    document.readyState === "complete" ? preload() : window.addEventListener("load", preload, { once: true });
    renderToggle();
    restart();
  }

  /* ---- 4. WhatsApp butonu: hero görünürken gizli ---- */
  const fab = $(".fab");
  if (fab && hero && "IntersectionObserver" in window) {
    new IntersectionObserver(([en]) => fab.classList.toggle("is-hidden", en.isIntersecting), { threshold: 0.35 }).observe(hero);
  }

  /* ---- 5. Kaydırınca belirme ---- */
  const revealEls = $$(".reveal");
  if ("IntersectionObserver" in window && revealEls.length) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("is-visible"); io.unobserve(en.target); } });
    }, { threshold: 0.1, rootMargin: "0px 0px -32px 0px" });
    revealEls.forEach((el) => io.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add("is-visible"));
  }

  /* ---- 6. Proje filtresi ---- */
  const filters = $$(".filter");
  if (filters.length) {
    const cards = $$("[data-type]");
    filters.forEach((btn) => btn.addEventListener("click", () => {
      const type = btn.dataset.filter;
      filters.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
      cards.forEach((c) => { c.hidden = !(type === "all" || c.dataset.type === type); });
      const status = $("#filter-status");
      if (status) status.textContent = `Gösterilen proje sayısı: ${cards.filter((c) => !c.hidden).length}`;
    }));
  }

  /* ---- 7. Galeri görüntüleyici ---- */
  const lb = $("#lightbox");
  const items = $$("[data-lightbox]");
  if (lb && items.length) {
    const img = $("img", lb), count = $(".lightbox__count", lb);
    let idx = 0, opener = null;
    const show = (i) => {
      idx = (i + items.length) % items.length;
      img.src = items[idx].dataset.lightbox;
      img.alt = $("img", items[idx])?.alt || "";
      count.textContent = `${idx + 1} / ${items.length}`;
    };
    items.forEach((it, i) => it.addEventListener("click", () => { opener = it; show(i); lb.showModal(); }));
    $(".lightbox__close", lb).addEventListener("click", () => lb.close());
    $(".lightbox__prev", lb).addEventListener("click", () => show(idx - 1));
    $(".lightbox__next", lb).addEventListener("click", () => show(idx + 1));
    lb.addEventListener("keydown", (e) => { if (e.key === "ArrowLeft") show(idx - 1); if (e.key === "ArrowRight") show(idx + 1); });
    lb.addEventListener("click", (e) => { if (e.target === lb) lb.close(); });
    lb.addEventListener("close", () => opener?.focus());
    let lx = null;
    lb.addEventListener("touchstart", (e) => (lx = e.touches[0].clientX), { passive: true });
    lb.addEventListener("touchend", (e) => { if (lx === null) return; const dx = e.changedTouches[0].clientX - lx; if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1)); lx = null; });
  }

  /* ---- 8. Keşif formu (yalnızca İletişim sayfası) ---- */
  $$(".lead-form").forEach((form) => {
    const fields = $$("[required]", form);
    const errorOf = (el) => document.getElementById(el.getAttribute("aria-describedby"));
    const valid = (el) => {
      if (el.type === "checkbox") return el.checked;
      if (el.type === "tel") return el.value.replace(/\D/g, "").length >= 10;
      return el.value.trim().length > 0;
    };
    const mark = (el, ok) => {
      el.setAttribute("aria-invalid", String(!ok));
      errorOf(el)?.classList.toggle("is-visible", !ok);
    };
    fields.forEach((el) => el.addEventListener(el.type === "checkbox" || el.tagName === "SELECT" ? "change" : "blur", () => {
      if (el.getAttribute("aria-invalid") === "true" || el.type !== "checkbox") mark(el, valid(el));
    }));
    const message = () => {
      const v = (n) => (form.elements[n]?.value || "").trim();
      const lines = ["Merhaba, keşif talebinde bulunmak istiyorum.", `• Ad soyad: ${v("name")}`, `• Telefon: ${v("phone")}`, `• Hizmet: ${v("type")}`];
      if (v("region")) lines.push(`• Bölge: ${v("region")}`);
      if (v("note")) lines.push(`• Mesaj: ${v("note")}`);
      return lines.join("\n");
    };
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      let firstBad = null;
      fields.forEach((el) => { const ok = valid(el); mark(el, ok); if (!ok && !firstBad) firstBad = el; });
      if (firstBad) { firstBad.focus(); return; }
      const text = encodeURIComponent(message());
      const status = $("#form-status", form);
      const wantsWa = e.submitter?.value === "wa";
      // Tasarım önizlemesi: iletişim bilgisi yoksa hiçbir yere gönderilmez
      if ((wantsWa && !cfg.whatsapp) || (!wantsWa && !cfg.email)) {
        if (status) status.textContent = "Tasarım önizlemesi: form doğrulandı. Gönderim, iletişim bilgileri eklendiğinde etkinleşecek.";
        return;
      }
      if (wantsWa) {
        const url = `https://wa.me/${cfg.whatsapp}?text=${text}`;
        const w = window.open(url, "_blank", "noopener");
        if (!w) window.location.href = url;
      } else {
        window.location.href = `mailto:${cfg.email}?subject=${encodeURIComponent("Keşif talebi")}&body=${text}`;
      }
    });
  });

  /* ---- 9. Harita yalnızca tıklanınca yüklenir ---- */
  $$("[data-map]").forEach((btn) => btn.addEventListener("click", () => {
    const iframe = document.createElement("iframe");
    iframe.title = "Harita: ofis konumu";
    iframe.loading = "lazy";
    iframe.referrerPolicy = "no-referrer-when-downgrade";
    iframe.src = `https://www.google.com/maps?q=${encodeURIComponent(btn.dataset.q)}&output=embed`;
    btn.parentElement.appendChild(iframe);
    btn.remove();
  }));

  /* ---- 10. Footer yılı ---- */
  $$("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));
})();
