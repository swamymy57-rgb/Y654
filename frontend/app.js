var LOGIN_URL = "/api/v1/auth/login";
var pts = 0;
try { pts = parseInt(localStorage.getItem("y654_points") || "0", 10) || 0; } catch (e) { pts = 0; }

function $(id) { return document.getElementById(id); }
function show(id) {
  ["login", "lobby", "tap", "guess"].forEach(function (s) { $(s).classList.add("hidden"); });
  $(id).classList.remove("hidden");
}
function addPoints(n) {
  pts += n;
  $("points").textContent = "పాయింట్లు: " + pts;
  try { localStorage.setItem("y654_points", String(pts)); } catch (e) {}
}
$("points").textContent = "పాయింట్లు: " + pts;

$("btnGuest").onclick = function () { show("lobby"); };
$("btnLogout").onclick = function () { show("login"); };
$("btnLogin").onclick = function () {
  var u = $("username").value.trim();
  var p = $("password").value;
  if (!u || !p) { $("msg").textContent = "యూజర్ పేరు, పాస్‌వర్డ్ రాయండి"; return; }
  $("msg").textContent = "చూస్తున్నాను...";
  fetch(LOGIN_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username: u, password: p })
  }).then(function (r) {
    if (r.ok) { show("lobby"); $("msg").textContent = ""; }
    else { $("msg").textContent = "లాగిన్ కుదరలేదు. గెస్ట్‌గా ఆడండి."; }
  }).catch(function () {
    $("msg").textContent = "సర్వర్ దొరకలేదు. గెస్ట్‌గా ఆడండి.";
  });
};

document.querySelectorAll(".back").forEach(function (b) {
  b.onclick = function () { show("lobby"); };
});
$("goTap").onclick = function () { show("tap"); };
$("goGuess").onclick = function () { show("guess"); startGuess(); };

/* టాప్ ఛాలెంజ్ */
var tapCount = 0, tapTime = 10, tapTimer = null, tapRunning = false;
$("tapBtn").onclick = function () {
  if (!tapRunning) {
    tapRunning = true; tapCount = 0; tapTime = 10;
    $("tapCount").textContent = "0"; $("tapTime").textContent = "10";
    $("tapBtn").textContent = "నొక్కు!";
    tapTimer = setInterval(function () {
      tapTime -= 1;
      $("tapTime").textContent = String(tapTime);
      if (tapTime <= 0) {
        clearInterval(tapTimer);
        tapRunning = false;
        addPoints(tapCount);
        $("tapBtn").textContent = "మళ్ళీ ఆడు (+" + tapCount + " పాయింట్లు)";
      }
    }, 1000);
  } else {
    tapCount += 1;
    $("tapCount").textContent = String(tapCount);
  }
};

/* నంబర్ గెస్ */
var secret = 0, tries = 0, guessOver = false;
function startGuess() {
  secret = Math.floor(Math.random() * 10) + 1;
  tries = 0; guessOver = false;
  $("guessMsg").textContent = "";
  $("guessInput").value = "";
  $("guessBtn").textContent = "ఊహించు";
}
$("guessBtn").onclick = function () {
  if (guessOver) { startGuess(); return; }
  var g = parseInt($("guessInput").value, 10);
  if (isNaN(g) || g < 1 || g > 10) { $("guessMsg").textContent = "1 నుంచి 10 మధ్య రాయండి"; return; }
  tries += 1;
  if (g === secret) {
    var win = (4 - tries) * 20;
    addPoints(win);
    $("guessMsg").textContent = "సరైనది! +" + win + " పాయింట్లు";
    guessOver = true; $("guessBtn").textContent = "మళ్ళీ ఆడు";
  } else if (tries >= 3) {
    $("guessMsg").textContent = "అయిపోయింది. సమాధానం: " + secret;
    guessOver = true; $("guessBtn").textContent = "మళ్ళీ ఆడు";
  } else {
    $("guessMsg").textContent = (g < secret ? "ఇంకా పెద్దది" : "ఇంకా చిన్నది") + " (" + (3 - tries) + " అవకాశాలు మిగిలాయి)";
  }
};
