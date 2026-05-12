(function () {
  "use strict";

  var prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  function smoothScrollTo(target) {
    var el = typeof target === "string" ? document.querySelector(target) : target;
    if (!el) return;
    if (prefersReducedMotion.matches) {
      el.scrollIntoView();
      return;
    }
    el.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  document.querySelectorAll("[data-scroll]").forEach(function (link) {
    link.addEventListener("click", function (e) {
      var href = link.getAttribute("href");
      if (href && href.startsWith("#")) {
        e.preventDefault();
        smoothScrollTo(href);
        closeMobileNav();
      }
    });
  });

  document.querySelectorAll('.nav a[href^="#"], .mobile-nav a[href^="#"]').forEach(function (link) {
    link.addEventListener("click", function (e) {
      var href = link.getAttribute("href");
      if (href && href.length > 1) {
        e.preventDefault();
        smoothScrollTo(href);
        closeMobileNav();
      }
    });
  });

  var navToggle = document.querySelector(".nav-toggle");
  var mobileNav = document.getElementById("mobile-nav");

  function closeMobileNav() {
    if (!mobileNav || !navToggle) return;
    mobileNav.hidden = true;
    navToggle.setAttribute("aria-expanded", "false");
  }

  if (navToggle && mobileNav) {
    navToggle.addEventListener("click", function () {
      var open = mobileNav.hidden;
      mobileNav.hidden = !open;
      navToggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  var yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = String(new Date().getFullYear());

  function initReveal() {
    var nodes = document.querySelectorAll(".reveal");
    if (!nodes.length) return;

    if (prefersReducedMotion.matches) {
      nodes.forEach(function (n) {
        n.classList.add("is-visible");
      });
      return;
    }

    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        });
      },
      { root: null, rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
    );

    nodes.forEach(function (node) {
      observer.observe(node);
    });
  }

  function initVortexMotion() {
    var core = document.getElementById("vortexCore");
    if (!core) return;

    if (prefersReducedMotion.matches) return;

    var reduceTimer;
    function boost() {
      core.classList.add("motion-boost");
      clearTimeout(reduceTimer);
      reduceTimer = window.setTimeout(function () {
        core.classList.remove("motion-boost");
      }, 450);
    }

    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) boost();
        });
      },
      { threshold: 0.35 }
    );
    io.observe(core);

    window.setInterval(function () {
      if (!core.getBoundingClientRect) return;
      var r = core.getBoundingClientRect();
      var vh = window.innerHeight || document.documentElement.clientHeight;
      if (r.top < vh && r.bottom > 0) boost();
    }, 5200);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () {
      initReveal();
      initVortexMotion();
    });
  } else {
    initReveal();
    initVortexMotion();
  }
})();
