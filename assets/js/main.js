/* ============================================================
   TRL — The Right Lifestyle
   Progressive enhancement only. Every page works without this file.
   ============================================================ */
(function () {
  "use strict";

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  /* ---------- header state ---------- */
  var header = document.querySelector("[data-header]");
  if (header) {
    var setStuck = function () {
      header.classList.toggle("is-stuck", window.scrollY > 8);
    };
    setStuck();
    window.addEventListener("scroll", setStuck, { passive: true });
  }

  /* ---------- mobile menu ---------- */
  var menu = document.querySelector("[data-menu]");
  var openBtn = document.querySelector("[data-menu-open]");
  var closeBtn = document.querySelector("[data-menu-close]");

  if (menu && openBtn && closeBtn) {
    var lastFocus = null;

    var openMenu = function () {
      lastFocus = document.activeElement;
      menu.hidden = false;
      openBtn.setAttribute("aria-expanded", "true");
      document.body.classList.add("is-locked");
      var first = menu.querySelector("a, button");
      if (first) first.focus();
      document.addEventListener("keydown", onKeydown);
    };

    var closeMenu = function (restore) {
      menu.hidden = true;
      openBtn.setAttribute("aria-expanded", "false");
      document.body.classList.remove("is-locked");
      document.removeEventListener("keydown", onKeydown);
      if (restore !== false && lastFocus) lastFocus.focus();
    };

    function onKeydown(e) {
      if (e.key === "Escape") {
        e.preventDefault();
        closeMenu();
        return;
      }
      if (e.key !== "Tab") return;

      var focusables = menu.querySelectorAll(
        'a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])'
      );
      if (!focusables.length) return;
      var first = focusables[0];
      var last = focusables[focusables.length - 1];

      if (e.shiftKey && document.activeElement === first) {
        e.preventDefault();
        last.focus();
      } else if (!e.shiftKey && document.activeElement === last) {
        e.preventDefault();
        first.focus();
      }
    }

    openBtn.addEventListener("click", openMenu);
    closeBtn.addEventListener("click", closeMenu);

    // Close when a menu link is used, so the page underneath is visible.
    menu.addEventListener("click", function (e) {
      if (e.target.closest("a")) closeMenu(false);
    });

    // If the viewport grows past the mobile breakpoint, reset the menu.
    var wide = window.matchMedia("(min-width: 940px)");
    var onWide = function (ev) {
      if (ev.matches && !menu.hidden) closeMenu(false);
    };
    if (wide.addEventListener) wide.addEventListener("change", onWide);
    else if (wide.addListener) wide.addListener(onWide);
  }

  /* ---------- reveal on scroll ---------- */
  var revealables = document.querySelectorAll(".reveal");

  // Stagger siblings that share a parent so groups cascade instead of popping.
  if (revealables.length) {
    var byParent = new Map();
    Array.prototype.forEach.call(revealables, function (el) {
      var key = el.parentNode;
      if (!byParent.has(key)) byParent.set(key, 0);
      var i = byParent.get(key);
      byParent.set(key, i + 1);
      if (i > 0) el.style.setProperty("--d", Math.min(i * 70, 280) + "ms");
    });
  }

  if (revealables.length) {
    if ("IntersectionObserver" in window && !reduceMotion.matches) {
      var io = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (entry) {
            if (entry.isIntersecting) {
              entry.target.classList.add("is-in");
              io.unobserve(entry.target);
            }
          });
        },
        { rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
      );
      revealables.forEach(function (el) { io.observe(el); });
    } else {
      revealables.forEach(function (el) { el.classList.add("is-in"); });
    }
  }

  /* ---------- footer year ---------- */
  var year = document.getElementById("yr");
  if (year) year.textContent = new Date().getFullYear();

  /* ---------- enquiry form ---------- */
  var form = document.querySelector("[data-enquiry]");
  if (form) {
    var status = form.querySelector("[data-form-status]");
    var WA = "https://wa.me/923190091457";
    var EMAIL = "officialtrlservice@gmail.com";

    var announce = function (msg) {
      if (!status) return;
      status.textContent = msg;
      status.hidden = false;
    };

    var collect = function () {
      var name = form.querySelector("#name");
      var business = form.querySelector("#business");
      var interest = form.querySelector("#interest");
      var message = form.querySelector("#message");
      var fields = [name, interest, message];

      for (var i = 0; i < fields.length; i++) {
        if (!fields[i].value.trim()) {
          fields[i].focus();
          announce("Please fill in your name, the area this is about, and a short description.");
          return null;
        }
      }

      var lines = [
        "Hi Rashid, I would like to start with a free initial conversation about my project.",
        "I understand any paid work will be described in a written proposal with scope, deliverables, timeline, fixed price, payment schedule and exclusions, and will only begin after I approve it.",
        "",
        "Name: " + name.value.trim(),
      ];
      if (business && business.value.trim()) {
        lines.push("Business: " + business.value.trim());
      }
      lines.push("About: " + interest.value);
      lines.push("");
      lines.push(message.value.trim());

      return {
        text: lines.join("\n"),
        email: {
          subject: "Free project conversation — " + interest.value.replace(/\s+/g, " ").trim(),
          body: lines.join("\r\n"),
        },
      };
    };

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var data = collect();
      if (!data) return;

      var via = (e.submitter && e.submitter.getAttribute("data-send")) || "wa";

      if (via === "mail") {
        announce("Opening your email app with the message ready to send.");
        window.location.href =
          "mailto:" + EMAIL +
          "?subject=" + encodeURIComponent(data.email.subject) +
          "&body=" + encodeURIComponent(data.email.body);
      } else {
        announce("Opening WhatsApp with the message ready to send.");
        window.open(WA + "?text=" + encodeURIComponent(data.text), "_blank", "noopener");
      }
    });
  }
})();
