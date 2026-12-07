/* Knights Properties concept — menu, WeChat copy, fee calculator, forms */
(function () {
  "use strict";
  var T = window.KP_T || {};
  var doc = document.documentElement;

  /* ---------- menu ---------- */
  var btn = document.querySelector(".menu-btn");
  if (btn) {
    btn.addEventListener("click", function () {
      var open = !document.body.classList.contains("menu-open");
      document.body.classList.toggle("menu-open", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.querySelectorAll(".drawer a").forEach(function (a) {
      a.addEventListener("click", function () {
        document.body.classList.remove("menu-open");
        btn.setAttribute("aria-expanded", "false");
      });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && document.body.classList.contains("menu-open")) {
        document.body.classList.remove("menu-open");
        btn.setAttribute("aria-expanded", "false");
        btn.focus();
      }
    });
  }

  /* ---------- toast + WeChat ---------- */
  var toastEl;
  function toast(msg) {
    if (!toastEl) {
      toastEl = document.createElement("div");
      toastEl.className = "toast";
      toastEl.setAttribute("role", "status");
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = msg;
    toastEl.classList.add("show");
    clearTimeout(toastEl._t);
    toastEl._t = setTimeout(function () { toastEl.classList.remove("show"); }, 3600);
  }
  document.querySelectorAll("[data-wechat]").forEach(function (b) {
    b.addEventListener("click", function () {
      var id = b.getAttribute("data-wechat");
      var done = function () { toast(T.wechatCopied || ("WeChat ID copied: " + id)); };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(id).then(done, function () { toast(T.wechatManual || id); });
      } else {
        toast(T.wechatManual || id);
      }
    });
  });

  /* ---------- money helpers ---------- */
  var locale = doc.lang.indexOf("zh") === 0 ? "zh-CN" : "en-GB";
  function gbp(n, dp) {
    return "£" + n.toLocaleString(locale, { minimumFractionDigits: dp || 0, maximumFractionDigits: dp || 0 });
  }
  function readNum(el) {
    var v = parseFloat(String(el.value).replace(/[^0-9.]/g, ""));
    return isFinite(v) ? v : 0;
  }
  function groupInput(el) {
    // keep thousands separators while typing, without moving the caret to the end
    el.addEventListener("blur", function () {
      var v = readNum(el);
      if (v) el.value = v.toLocaleString("en-GB", { maximumFractionDigits: 2 });
    });
    el.addEventListener("focus", function () {
      // select the whole amount so a new figure replaces it
      setTimeout(function () { try { el.select(); } catch (e) {} }, 0);
    });
  }

  /* ---------- fee calculator ---------- */
  var calc = document.querySelector(".calc");
  if (calc) {
    var tabs = calc.querySelectorAll("[role=tab]");
    tabs.forEach(function (t) {
      t.addEventListener("click", function () { select(t); });
      t.addEventListener("keydown", function (e) {
        if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
          var i = Array.prototype.indexOf.call(tabs, t);
          var n = tabs[(i + (e.key === "ArrowRight" ? 1 : tabs.length - 1)) % tabs.length];
          select(n); n.focus();
        }
      });
    });
    function select(t) {
      tabs.forEach(function (x) {
        var on = x === t;
        x.setAttribute("aria-selected", on ? "true" : "false");
        x.tabIndex = on ? 0 : -1;
        document.getElementById(x.getAttribute("aria-controls")).hidden = !on;
      });
    }
    if (location.hash === "#letting-calc") {
      var lt = calc.querySelector("[aria-controls=panel-let]");
      if (lt) select(lt);
    }

    /* selling */
    var price = calc.querySelector("#sale-price");
    var other = calc.querySelector("#other-rate");
    var o1 = calc.querySelector("#o1"), o2 = calc.querySelector("#o2"), o2v = calc.querySelector("#o2v");
    var cmp = calc.querySelector("#cmp-out");
    var r1 = calc.querySelector("#res-o1"), r2 = calc.querySelector("#res-o2");
    function sell() {
      var p = readNum(price);
      var fixedInc = 1100 * 1.2;
      var pct = p * 0.015;
      o1.textContent = gbp(fixedInc);
      o2.textContent = gbp(pct);
      o2v.textContent = gbp(pct * 1.2);
      var oneBetter = fixedInc <= pct;
      r1.classList.toggle("best", oneBetter);
      r2.classList.toggle("best", !oneBetter);
      var x = readNum(other);
      if (p > 0 && x > 0) {
        var theirs = p * x / 100 * 1.2;
        var diff = theirs - fixedInc;
        cmp.textContent = diff > 0
          ? (T.cmpMore || "At {x}% + VAT that agent would charge {t}, which is {d} more than Option 1")
              .replace("{x}", x).replace("{t}", gbp(theirs)).replace("{d}", gbp(diff))
          : (T.cmpLess || "At {x}% + VAT that agent would charge {t}")
              .replace("{x}", x).replace("{t}", gbp(theirs));
      } else {
        cmp.textContent = "";
      }
    }
    [price, other].forEach(function (el) { el.addEventListener("input", sell); groupInput(el); });
    sell();

    /* letting */
    var rent = calc.querySelector("#rent"), months = calc.querySelector("#months");
    var lf = calc.querySelector("#let-fee"), lfx = calc.querySelector("#let-fee-ex"), lmin = calc.querySelector("#let-min");
    var SV = { let: [0.12, 1440], managed: [0.144, 1728], short: [0.24, 1440] };
    function letting() {
      var r = readNum(rent), m = Math.max(0, Math.round(readNum(months)));
      var s = (calc.querySelector("input[name=svc]:checked") || {}).value || "let";
      var rate = SV[s][0], min = SV[s][1];
      var raw = r * m * rate;
      var fee = Math.max(raw, min);
      lf.textContent = gbp(fee, fee % 1 ? 2 : 0);
      lfx.textContent = (T.exVat || "{v} before VAT").replace("{v}", gbp(fee / 1.2, (fee / 1.2) % 1 ? 2 : 0));
      lmin.textContent = r > 0 && raw < min
        ? (T.minApplied || "The minimum commission of {m} applies").replace("{m}", gbp(min))
        : (T.ofRent || "{p}% of {t} total rent, including VAT").replace("{p}", +(rate * 100).toFixed(1)).replace("{t}", gbp(r * m));
    }
    [rent, months].forEach(function (el) { el.addEventListener("input", letting); });
    groupInput(rent);
    calc.querySelectorAll("input[name=svc]").forEach(function (el) { el.addEventListener("change", letting); });
    letting();
  }

  /* ---------- forms: validate, then open a pre-filled email ---------- */
  document.querySelectorAll("form[data-mailto]").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var ok = true, first = null;
      f.querySelectorAll("[required]").forEach(function (el) {
        var bad = !el.value.trim() || (el.type === "email" && !/^\S+@\S+\.\S+$/.test(el.value));
        el.setAttribute("aria-invalid", bad ? "true" : "false");
        var msg = document.getElementById(el.id + "-err");
        if (msg) msg.textContent = bad ? (el.type === "email" && el.value ? T.badEmail : T.required) || "" : "";
        if (bad) { ok = false; first = first || el; }
      });
      var phone = f.querySelector("input[type=tel]"), email = f.querySelector("input[type=email]");
      if (phone && email && !phone.value.trim() && !email.value.trim()) {
        ok = false; first = first || phone;
        var pm = document.getElementById(phone.id + "-err");
        if (pm) pm.textContent = T.oneContact || "";
      }
      if (!ok) { first.focus(); return; }
      var lines = [];
      f.querySelectorAll("[data-q]").forEach(function (el) {
        if ((el.type === "radio" || el.type === "checkbox") && !el.checked) return;
        if (el.value.trim()) lines.push(el.getAttribute("data-q") + ": " + el.value.trim());
      });
      var subject = f.getAttribute("data-subject") || "Enquiry";
      var href = "mailto:" + f.getAttribute("data-mailto") +
        "?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(lines.join("\n") + "\n\n" + (T.sentFrom || ""));
      window.location.href = href;
      toast(T.mailOpened || "Your email app should open with the message ready to send");
    });
  });
})();
