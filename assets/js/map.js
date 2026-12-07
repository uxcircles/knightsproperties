/* Night-time map in the site's palette. MapLibre GL JS + OpenFreeMap tiles.
   Loaded only when the map scrolls near the screen; the SVG sketch stays underneath as the fallback. */
(function () {
  "use strict";
  var C = {
    bg: "#1b191c", water: "#16232c", park: "#1c241d", building: "#262228",
    road: "#353037", roadMajor: "#4a4349", rail: "#4a4349", text: "#b9b0b5", halo: "#1b191c",
    route: "#d89329"
  };
  var box = document.querySelector(".map-box");
  var dataEl = document.getElementById("map-data");
  if (!box || !dataEl) return;
  var D = JSON.parse(dataEl.textContent);
  var base = box.getAttribute("data-base") || "";

  function loadCSS(href) {
    var l = document.createElement("link"); l.rel = "stylesheet"; l.href = href; document.head.appendChild(l);
  }
  function loadJS(src, cb) {
    var s = document.createElement("script"); s.src = src; s.onload = cb; s.onerror = function () {}; document.head.appendChild(s);
  }

  function paint(map) {
    map.getStyle().layers.forEach(function (l) {
      var id = l.id;
      try {
        if (l.type === "background") map.setPaintProperty(id, "background-color", C.bg);
        else if (l.type === "fill") {
          var c = /water/.test(id) ? C.water : /park|grass|wood|landcover|landuse/.test(id) ? C.park : /building/.test(id) ? C.building : C.bg;
          map.setPaintProperty(id, "fill-color", c);
          if (/building/.test(id)) map.setPaintProperty(id, "fill-opacity", 1);
        } else if (l.type === "line") {
          var lc = /water|river/.test(id) ? C.water : /rail/.test(id) ? C.rail : /motorway|trunk|primary|secondary/.test(id) ? C.roadMajor : C.road;
          map.setPaintProperty(id, "line-color", lc);
        } else if (l.type === "symbol") {
          if (l.layout && l.layout["text-field"]) {
            map.setPaintProperty(id, "text-color", C.text);
            map.setPaintProperty(id, "text-halo-color", C.halo);
          }
          if (/poi/.test(id)) map.setLayoutProperty(id, "visibility", "none");
        } else if (l.type === "fill-extrusion") {
          map.setLayoutProperty(id, "visibility", "none");
        }
      } catch (e) { /* layer without that property */ }
    });
  }

  function el(cls, html) { var d = document.createElement("div"); d.className = cls; d.innerHTML = html; return d; }

  function init() {
    if (!window.maplibregl) return;
    var holder = document.createElement("div");
    holder.className = "map";
    holder.setAttribute("aria-hidden", "true");
    box.appendChild(holder);
    var narrow = window.matchMedia("(max-width: 860px)").matches;
    var map = new maplibregl.Map({
      container: holder,
      style: "https://tiles.openfreemap.org/styles/positron",
      center: D.office, zoom: 15.4, attributionControl: false,
      cooperativeGestures: narrow, dragRotate: false, pitchWithRotate: false
    });
    map.addControl(new maplibregl.AttributionControl({ compact: true }));
    if (!narrow) map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "top-right");

    var touched = false;
    ["dragstart", "zoomstart"].forEach(function (ev) { map.on(ev, function (e) { if (e.originalEvent) touched = true; }); });

    function fit() {
      var b = new maplibregl.LngLatBounds(D.office, D.office);
      D.stations.forEach(function (s) { s.route.forEach(function (c) { b.extend(c); }); });
      map.fitBounds(b, { padding: narrow ? { top: 50, bottom: 40, left: 40, right: 40 } : 80, duration: 0, maxZoom: 16.5 });
    }

    map.on("load", function () {
      paint(map);
      D.stations.forEach(function (s, i) {
        map.addSource("r" + i, { type: "geojson", data: { type: "Feature", geometry: { type: "LineString", coordinates: s.route } } });
        map.addLayer({ id: "r" + i, type: "line", source: "r" + i,
          layout: { "line-cap": "round", "line-join": "round" },
          paint: { "line-color": C.route, "line-width": 3, "line-dasharray": [1.2, 1.6] } });
        var dot = el("map-lbl stn", s.label);
        new maplibregl.Marker({ element: dot, anchor: s.anchor || "bottom", offset: s.offset || [0, -6] }).setLngLat(s.route[0]).addTo(map);
      });
      var pin = el("map-pin", D.pin);
      new maplibregl.Marker({ element: pin, anchor: "center" }).setLngLat(D.office).addTo(map);
      var lbl = el("map-lbl", D.officeLabel);
      new maplibregl.Marker({ element: lbl, anchor: "left", offset: [26, 0] }).setLngLat(D.office).addTo(map);
      fit();
      box.classList.add("map-ready");
    });
    window.addEventListener("resize", function () { if (!touched) fit(); });
  }

  function start() {
    loadCSS(base + "assets/vendor/maplibre/maplibre-gl.css");
    loadJS(base + "assets/vendor/maplibre/maplibre-gl.js", init);
  }
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      if (es.some(function (e) { return e.isIntersecting; })) { io.disconnect(); start(); }
    }, { rootMargin: "400px" });
    io.observe(box);
  } else start();
})();
