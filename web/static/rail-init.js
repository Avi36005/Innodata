/* Runs before first paint: restore a collapsed sidebar without a flash of the full one. */
try { if (localStorage.getItem("of-rail") === "collapsed") document.documentElement.classList.add("rail-collapsed"); } catch (e) { /* storage off */ }
