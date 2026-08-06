/* ============================================================
   行旅志 · 交互脚本
   1) 滚动渐现  2) 图集灯箱（放大 / 关闭 / 左右切换）
   ============================================================ */
(function () {
  "use strict";

  /* ---------- 1. 滚动渐现 ---------- */
  function initReveal() {
    var els = document.querySelectorAll(".reveal");
    if (!("IntersectionObserver" in window) || !els.length) {
      els.forEach(function (e) { e.classList.add("in"); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add("in");
          io.unobserve(en.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -8% 0px" });
    els.forEach(function (e) { io.observe(e); });
  }

  /* ---------- 2. 灯箱 ---------- */
  function initLightbox() {
    var figs = Array.prototype.slice.call(document.querySelectorAll(".gallery figure"));
    if (!figs.length) return;

    var items = figs.map(function (f) {
      var img = f.querySelector("img");
      var cap = f.querySelector("figcaption");
      return { src: img ? img.getAttribute("src") : "", cap: cap ? cap.textContent.trim() : "" };
    });

    // 动态创建灯箱容器
    var lb = document.createElement("div");
    lb.className = "lightbox";
    lb.innerHTML =
      '<button class="close" aria-label="关闭">&times;</button>' +
      '<button class="nav prev" aria-label="上一张">&#8249;</button>' +
      '<img alt="" />' +
      '<div class="cap"></div>' +
      '<button class="nav next" aria-label="下一张">&#8250;</button>';
    document.body.appendChild(lb);

    var lbImg = lb.querySelector("img");
    var lbCap = lb.querySelector(".cap");
    var idx = 0;

    function show(i) {
      idx = (i + items.length) % items.length;
      lbImg.src = items[idx].src;
      lbCap.textContent = items[idx].cap + (items.length > 1 ? "  ·  " + (idx + 1) + " / " + items.length : "");
    }
    function open(i) { show(i); lb.classList.add("open"); document.body.style.overflow = "hidden"; }
    function close() { lb.classList.remove("open"); document.body.style.overflow = ""; }

    figs.forEach(function (f, i) {
      f.addEventListener("click", function () { open(i); });
    });
    lb.querySelector(".close").addEventListener("click", close);
    lb.querySelector(".prev").addEventListener("click", function (e) { e.stopPropagation(); show(idx - 1); });
    lb.querySelector(".next").addEventListener("click", function (e) { e.stopPropagation(); show(idx + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
    document.addEventListener("keydown", function (e) {
      if (!lb.classList.contains("open")) return;
      if (e.key === "Escape") close();
      else if (e.key === "ArrowLeft") show(idx - 1);
      else if (e.key === "ArrowRight") show(idx + 1);
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initReveal();
    initLightbox();
  });
})();
