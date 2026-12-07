import base64
import glob
import json
import os
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Corazón 3D Mágico",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    #MainMenu, footer, header {visibility: hidden;}
    .stApp {
        background-color: #030106;
        overflow: hidden;
    }
    .block-container {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
    }
    iframe[title="streamlit_components_v1.html_v1"], iframe {
        position: fixed !important;
        inset: 0 !important;
        width: 100vw !important;
        height: 100vh !important;
        height: 100dvh !important;
        border: none !important;
        z-index: 1 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

IDIOMAS_ESTETICOS = [
    "Te amo", "I love you", "Je t'aime", "Ti amo", "Eu te amo",
    "Ich liebe dich", "愛してる", "사랑해", "我爱你", "Я тебя люблю",
    "أحبك", "Σ' αγαπώ", "Ik hou van jou", "Jag älskar dig", "Kocham cię",
    "Te iubesc", "Volim te", "Të dua", "T'estimo", "Maite zaitut",
    "Inħobbok", "Seni seviyorum", "אני אוהב אותך", "دوستت دارم",
    "ฉันรักคุณ", "Anh yêu em", "Aku cinta kamu", "Mahal kita",
    "Nakupenda", "Aloha wau iā ʻoe", "Mi amas vin", "Amo-te"
]

fotos_base64 = []
if os.path.isdir("fotos"):
    for ext in ("*.png", "*.jpg", "*.jpeg", "*.webp"):
        for filepath in sorted(glob.glob(os.path.join("fotos", ext))):
            with open(filepath, "rb") as img_f:
                b64 = base64.b64encode(img_f.read()).decode("utf-8")
                ext_clean = filepath.split(".")[-1].lower()
                mime = "image/jpeg" if ext_clean in ("jpg", "jpeg") else f"image/{ext_clean}"
                fotos_base64.append(f"data:{mime};base64,{b64}")

idiomas_json = json.dumps(IDIOMAS_ESTETICOS, ensure_ascii=False)
fotos_json = json.dumps(fotos_base64)

html_heart = f"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@700;900&family=Cormorant+Garamond:ital,wght@0,700;1,700&family=Dancing+Script:wght@700&family=Great+Vibes&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 100%;
    height: 100%;
    overflow: hidden;
    background: radial-gradient(circle at center, #18030c 0%, #030106 85%);
    font-family: 'Plus Jakarta Sans', sans-serif;
    user-select: none;
  }}
  .font-preloader {{
    position: absolute;
    opacity: 0;
    pointer-events: none;
    z-index: -1;
  }}
  canvas {{
    position: fixed;
    inset: 0;
    width: 100%;
    height: 100%;
    display: block;
  }}
  .photo-overlay {{
    position: fixed;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -46%);
    z-index: 5;
    pointer-events: none;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: opacity 0.6s ease, transform 0.6s ease;
  }}
  .photo-overlay.dimmed {{
    opacity: 0.12;
    transform: translate(-50%, -46%) scale(0.78);
  }}
  .heart-photo {{
    width: clamp(110px, 18vw, 175px);
    height: clamp(110px, 18vw, 175px);
    border-radius: 50%;
    object-fit: cover;
    border: 2px solid rgba(255, 255, 255, 0.7);
    box-shadow:
      0 0 28px rgba(255, 42, 95, 0.75),
      0 0 60px rgba(255, 117, 143, 0.45);
    opacity: 0;
    transition: opacity 0.9s ease;
    animation: photoBeat 1.4s infinite ease-in-out;
  }}
  .heart-photo.visible {{
    opacity: 0.95;
  }}
  @keyframes photoBeat {{
    0%, 100% {{ transform: scale(0.96); }}
    18% {{ transform: scale(1.06); }}
    32% {{ transform: scale(0.99); }}
    48% {{ transform: scale(1.04); }}
  }}
  .controls-bar {{
    position: fixed;
    bottom: 22px;
    left: 50%;
    transform: translateX(-50%);
    z-index: 999;
    display: flex;
    gap: 7px;
    align-items: center;
    justify-content: center;
    flex-wrap: wrap;
    width: 95vw;
    max-width: 780px;
  }}
  .glass-btn {{
    background: rgba(255, 255, 255, 0.1);
    border: 1px solid rgba(255, 255, 255, 0.28);
    color: #ffffff;
    padding: 8px 14px;
    border-radius: 999px;
    font-size: 0.82rem;
    font-weight: 600;
    cursor: pointer;
    backdrop-filter: blur(10px);
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.45);
    transition: all 0.25s ease;
  }}
  .glass-btn:hover {{
    background: rgba(255, 255, 255, 0.22);
    transform: translateY(-2px);
  }}
  .modal-backdrop {{
    position: fixed;
    inset: 0;
    background: rgba(3, 1, 6, 0.78);
    backdrop-filter: blur(8px);
    z-index: 1000;
    display: none;
    align-items: center;
    justify-content: center;
    padding: 20px;
  }}
  .modal-backdrop.open {{
    display: flex;
  }}
  .modal-card {{
    background: #14050d;
    border: 1px solid rgba(255, 117, 143, 0.45);
    border-radius: 20px;
    padding: 22px;
    width: 100%;
    max-width: 390px;
    text-align: center;
    box-shadow: 0 0 40px rgba(255, 30, 86, 0.35);
  }}
  .modal-card h3 {{
    color: #ffe4ec;
    font-size: 1.05rem;
    margin-bottom: 12px;
  }}
  .modal-input {{
    width: 100%;
    padding: 11px 14px;
    border-radius: 12px;
    border: 1px solid rgba(255, 117, 143, 0.5);
    background: rgba(255, 255, 255, 0.07);
    color: #ffffff;
    font-size: 1.15rem;
    text-align: center;
    outline: none;
    margin-bottom: 12px;
  }}
  .font-selector-row {{
    display: flex;
    gap: 6px;
    justify-content: center;
    flex-wrap: wrap;
    margin-bottom: 16px;
  }}
  .font-pill {{
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.22);
    color: #ffe4ec;
    padding: 5px 11px;
    border-radius: 999px;
    font-size: 0.8rem;
    cursor: pointer;
    transition: all 0.2s ease;
  }}
  .font-pill.active {{
    background: rgba(255, 42, 95, 0.45);
    border-color: #ff758f;
    color: #ffffff;
    font-weight: 700;
  }}
  .modal-actions {{
    display: flex;
    gap: 10px;
    justify-content: center;
  }}
  .btn-primary {{
    background: linear-gradient(135deg, #ff1e56, #ff5c8a);
    border: none;
    color: #fff;
    padding: 9px 18px;
    border-radius: 999px;
    font-weight: 700;
    cursor: pointer;
  }}
  #localFileInput {{
    display: none;
  }}
</style>
</head>
<body>
  <div class="font-preloader">
    <span style="font-family: 'Great Vibes', cursive;">Te amo</span>
    <span style="font-family: 'Cormorant Garamond', serif; font-weight: 700;">Te amo</span>
    <span style="font-family: 'Dancing Script', cursive; font-weight: 700;">Te amo</span>
    <span style="font-family: 'Cinzel', serif; font-weight: 900;">Te amo</span>
    <span style="font-family: 'Plus Jakarta Sans', sans-serif; font-weight: 800;">Te amo</span>
  </div>

  <canvas id="scene"></canvas>
  <div class="photo-overlay" id="photoOverlay"></div>

  <div class="controls-bar">
    <button class="glass-btn" onclick="openTextModal()">✨ Nombre / Frase</button>
    <button class="glass-btn" id="morphBtn" onclick="toggleMorphManual()" style="display:none;">💫 Transformar</button>
    <button class="glass-btn" id="fontBtn" onclick="cycleFont()">✍️ Romántica</button>
    <button class="glass-btn" onclick="document.getElementById('localFileInput').click()">📸 Fotos</button>
    <button class="glass-btn" id="themeBtn" onclick="cycleTheme()">🎨 Rojo Neón</button>
  </div>

  <div class="modal-backdrop" id="textModal">
    <div class="modal-card">
      <h3>Escribe un nombre o frase</h3>
      <input type="text" id="customPhraseInput" class="modal-input" maxlength="28" placeholder="Ej. Te amo Sofía">
      <div class="font-selector-row" id="modalFontPills"></div>
      <div class="modal-actions">
        <button class="glass-btn" onclick="closeTextModal()">Cancelar</button>
        <button class="btn-primary" onclick="applyCustomPhrase()">Formar con partículas</button>
      </div>
    </div>
  </div>

  <input type="file" id="localFileInput" accept="image/*" multiple>

<script>
  const idiomas = {idiomas_json};
  let fotos = {fotos_json};

  const themes = [
    {{
      name: "Rojo Neón",
      bg: "radial-gradient(circle at center, #18030c 0%, #030106 85%)",
      colors: ["#ff1e56", "#ff4d6d", "#ff758f", "#ffb3c1", "#ff0a54"]
    }},
    {{
      name: "Rosa Pastel",
      bg: "radial-gradient(circle at center, #1a0614 0%, #040107 85%)",
      colors: ["#ff69b4", "#ff85c1", "#ffb6c1", "#f472b6", "#fbcfe8"]
    }},
    {{
      name: "Dorado & Rubí",
      bg: "radial-gradient(circle at center, #1a0c03 0%, #040201 85%)",
      colors: ["#ffd166", "#ff9f1c", "#ff4d6d", "#ffe5ec", "#f77f00"]
    }},
    {{
      name: "Violeta Cósmico",
      bg: "radial-gradient(circle at center, #11041c 0%, #030107 85%)",
      colors: ["#e879f9", "#c084fc", "#f472b6", "#818cf8", "#f5d0fe"]
    }},
    {{
      name: "Azul Hielo",
      bg: "radial-gradient(circle at center, #03121c 0%, #010408 85%)",
      colors: ["#38bdf8", "#7dd3fc", "#bae6fd", "#818cf8", "#e0f2fe"]
    }}
  ];

  const fonts = [
    {{
      name: "Romántica",
      family: "'Great Vibes', cursive",
      weight: "400",
      ringScale: 1.48
    }},
    {{
      name: "Elegante",
      family: "'Cormorant Garamond', serif",
      weight: "700",
      ringScale: 1.2
    }},
    {{
      name: "Manuscrita",
      family: "'Dancing Script', cursive",
      weight: "700",
      ringScale: 1.28
    }},
    {{
      name: "Cinematográfica",
      family: "'Cinzel', serif",
      weight: "900",
      ringScale: 0.96
    }},
    {{
      name: "Moderna",
      family: "'Plus Jakarta Sans', sans-serif",
      weight: "800",
      ringScale: 1.0
    }}
  ];

  let currentThemeIdx = 0;
  let currentFontIdx = 0;

  function renderModalFontPills() {{
    const container = document.getElementById("modalFontPills");
    container.innerHTML = "";
    fonts.forEach((f, idx) => {{
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "font-pill" + (idx === currentFontIdx ? " active" : "");
      btn.style.fontFamily = f.family;
      btn.textContent = f.name;
      btn.onclick = () => {{
        setFontByIndex(idx);
        renderModalFontPills();
        document.getElementById("customPhraseInput").style.fontFamily = f.family;
      }};
      container.appendChild(btn);
    }});
  }}

  function setFontByIndex(idx) {{
    currentFontIdx = idx;
    const f = fonts[currentFontIdx];
    document.getElementById("fontBtn").textContent = "✍️ " + f.name;

    if (customPhrase) {{
      textTargets = sampleTextPoints(customPhrase);
      if (mode === "TEXT") {{
        particles.forEach((p) => {{
          p.x += (Math.random() - 0.5) * 35;
          p.y += (Math.random() - 0.5) * 35;
        }});
        modeTimer = 0;
      }}
    }}
  }}

  function cycleTheme() {{
    currentThemeIdx = (currentThemeIdx + 1) % themes.length;
    const t = themes[currentThemeIdx];
    document.body.style.background = t.bg;
    document.getElementById("themeBtn").textContent = "🎨 " + t.name;
    particles.forEach((p, i) => p.color = t.colors[i % t.colors.length]);
    textNodes.forEach((n, i) => n.color = t.colors[i % t.colors.length]);
  }}

  function cycleFont() {{
    setFontByIndex((currentFontIdx + 1) % fonts.length);
  }}

  const canvas = document.getElementById("scene");
  const ctx = canvas.getContext("2d");
  let W = 0, H = 0, cx = 0, cy = 0, heartScale = 10;

  let customPhrase = "";
  let textTargets = [];

  const bgStars = Array.from({{ length: 110 }}, () => ({{
    rx: Math.random(),
    ry: Math.random(),
    r: Math.random() * 1.4 + 0.3,
    alpha: Math.random() * 0.65
  }}));

  function updateDimensions() {{
    const newW = Math.max(window.innerWidth || document.documentElement.clientWidth || canvas.clientWidth, 300);
    const newH = Math.max(window.innerHeight || document.documentElement.clientHeight || canvas.clientHeight, 400);
    if (newW !== W || newH !== H) {{
      W = canvas.width = newW;
      H = canvas.height = newH;
      cx = W / 2;
      cy = H / 2 - H * 0.04;
      heartScale = Math.min(W, H) / 36;
      if (customPhrase) {{
        textTargets = sampleTextPoints(customPhrase);
      }}
    }}
  }}

  updateDimensions();
  window.addEventListener("resize", updateDimensions);
  if (typeof ResizeObserver !== "undefined") {{
    new ResizeObserver(updateDimensions).observe(document.body);
  }}

  function heartPoint3D(t, zLayer, scaleFactor = 1) {{
    const x = 16 * Math.pow(Math.sin(t), 3);
    const y = -(13.5 * Math.cos(t) - 5.2 * Math.cos(2 * t) - 2.1 * Math.cos(3 * t) - Math.cos(4 * t));
    const z = zLayer * 6.5 * Math.sin(t * 2);
    return {{
      x: x * heartScale * scaleFactor,
      y: y * heartScale * scaleFactor,
      z: z * heartScale * scaleFactor
    }};
  }}

  // Muestreo de texto con autoajuste inteligente para computadora y móvil
  function sampleTextPoints(phrase) {{
    const cw = Math.max(W, window.innerWidth || 800);
    const ch = Math.max(H, window.innerHeight || 600);
    const off = document.createElement("canvas");
    const octx = off.getContext("2d");
    off.width = cw;
    off.height = ch;

    const activeFont = fonts[currentFontIdx];
    // Calcular el tamaño ideal midiendo el ancho real del texto en pantalla
    let testSize = 100;
    octx.font = `${{activeFont.weight}} ${{testSize}}px ${{activeFont.family}}`;
    const measuredWidth = Math.max(octx.measureText(phrase).width, 40);
    const targetWidth = Math.min(cw * 0.72, 760);
    const maxHeight = ch * 0.26;
    const fontSize = Math.max(36, Math.min(Math.round(testSize * (targetWidth / measuredWidth)), Math.round(maxHeight)));

    octx.clearRect(0, 0, cw, ch);
    octx.fillStyle = "#ffffff";
    octx.font = `${{activeFont.weight}} ${{fontSize}}px ${{activeFont.family}}`;
    octx.textAlign = "center";
    octx.textBaseline = "middle";
    octx.fillText(phrase, cw / 2, ch / 2 - ch * 0.04);

    const imgData = octx.getImageData(0, 0, cw, ch).data;
    const pts = [];
    // Paso adaptativo según resolución para garantizar densidad óptima en PC y móvil
    const step = cw > 900 ? 4 : 3;
    for (let y = 0; y < ch; y += step) {{
      for (let x = 0; x < cw; x += step) {{
        const alpha = imgData[(y * cw + x) * 4 + 3];
        if (alpha > 100) {{
          pts.push({{ x, y }});
        }}
      }}
    }}

    for (let i = pts.length - 1; i > 0; i--) {{
      const j = Math.floor(Math.random() * (i + 1));
      [pts[i], pts[j]] = [pts[j], pts[i]];
    }}
    return pts;
  }}

  const PARTICLE_COUNT = 1600;
  const particles = Array.from({{ length: PARTICLE_COUNT }}, (_, i) => {{
    const t = (i / PARTICLE_COUNT) * Math.PI * 2 + (Math.random() - 0.5) * 0.15;
    const spread = 0.94 + (Math.random() - 0.5) * 0.14;
    const zLayer = (Math.random() - 0.5) * 1.4;
    return {{
      t,
      spread,
      zLayer,
      x: cx + (Math.random() - 0.5) * 200,
      y: cy + (Math.random() - 0.5) * 200,
      vx: 0,
      vy: 0,
      r: Math.random() * 1.9 + 0.9,
      color: themes[0].colors[i % themes[0].colors.length],
      alpha: 0.65 + Math.random() * 0.35,
      twinkleSpeed: 0.02 + Math.random() * 0.03,
      phase: Math.random() * Math.PI * 2
    }};
  }});

  const textNodes = [];
  const outerCount = 44;
  for (let i = 0; i < outerCount; i++) {{
    const t = (i / outerCount) * Math.PI * 2;
    textNodes.push({{
      t,
      layer: 1.03,
      phrase: idiomas[i % idiomas.length],
      color: themes[0].colors[i % themes[0].colors.length],
      size: 11.5,
      phase: i * 0.3,
      changeTimer: Math.floor(Math.random() * 180)
    }});
  }}

  let mode = "HEART";
  let modeTimer = 0;
  let rotY = 0;

  function openTextModal() {{
    const input = document.getElementById("customPhraseInput");
    input.style.fontFamily = fonts[currentFontIdx].family;
    renderModalFontPills();
    document.getElementById("textModal").classList.add("open");
    setTimeout(() => input.focus(), 100);
  }}
  function closeTextModal() {{
    document.getElementById("textModal").classList.remove("open");
  }}
  function triggerDisintegration(nextMode) {{
    particles.forEach((p) => {{
      const angle = Math.atan2(p.y - cy, p.x - cx) + (Math.random() - 0.5) * 1.2;
      const force = 4 + Math.random() * 9;
      p.vx = Math.cos(angle) * force;
      p.vy = Math.sin(angle) * force;
    }});
    mode = "DISINTEGRATE";
    setTimeout(() => {{
      if (nextMode === "TEXT" && customPhrase) {{
        updateDimensions();
        textTargets = sampleTextPoints(customPhrase);
      }}
      mode = nextMode;
      modeTimer = 0;
      const photoEl = document.getElementById("photoOverlay");
      if (nextMode === "TEXT") {{
        photoEl.classList.add("dimmed");
      }} else {{
        photoEl.classList.remove("dimmed");
      }}
    }}, 500);
  }}

  function applyCustomPhrase() {{
    const val = document.getElementById("customPhraseInput").value.trim();
    closeTextModal();
    if (!val) return;
    updateDimensions();
    customPhrase = val;
    textTargets = sampleTextPoints(customPhrase);
    document.getElementById("morphBtn").style.display = "inline-block";
    triggerDisintegration("TEXT");
  }}

  function toggleMorphManual() {{
    if (!customPhrase) return;
    triggerDisintegration(mode === "TEXT" ? "HEART" : "TEXT");
  }}

  document.getElementById("customPhraseInput").addEventListener("keydown", (e) => {{
    if (e.key === "Enter") applyCustomPhrase();
  }});

  if (document.fonts && document.fonts.ready) {{
    document.fonts.ready.then(() => {{
      if (customPhrase) textTargets = sampleTextPoints(customPhrase);
    }});
  }}

  let frame = 0;
  function render() {{
    frame++;
    if (frame % 30 === 0) updateDimensions();

    ctx.clearRect(0, 0, W, H);

    rotY += 0.018;
    const cosY = Math.cos(rotY);
    const sinY = Math.sin(rotY);
    const fov = 650;

    if (customPhrase && mode !== "DISINTEGRATE") {{
      modeTimer++;
      if (mode === "HEART" && modeTimer > 340) {{
        triggerDisintegration("TEXT");
      }} else if (mode === "TEXT" && modeTimer > 360) {{
        triggerDisintegration("HEART");
      }}
    }}

    const time = frame * 0.042;
    const beat = 1 + 0.06 * Math.pow(Math.sin(time), 4) + 0.025 * Math.pow(Math.sin(time * 2 + 0.4), 6);

    for (const s of bgStars) {{
      const sx = s.rx * W;
      const sy = s.ry * H;
      ctx.beginPath();
      ctx.arc(sx, sy, s.r, 0, Math.PI * 2);
      ctx.fillStyle = "#ffffff";
      ctx.globalAlpha = s.alpha * (0.6 + 0.4 * Math.sin(frame * 0.02 + sx));
      ctx.fill();
    }}

    for (let i = 0; i < particles.length; i++) {{
      const p = particles[i];
      p.phase += p.twinkleSpeed;

      let targetX, targetY, depthScale = 1;

      if (mode === "DISINTEGRATE") {{
        p.x += p.vx;
        p.y += p.vy;
        p.vx *= 0.94;
        p.vy *= 0.94;
      }} else if (mode === "TEXT" && textTargets.length > 0) {{
        const tgt = textTargets[i % textTargets.length];
        targetX = tgt.x + Math.sin(frame * 0.05 + i) * 0.85;
        targetY = tgt.y + Math.cos(frame * 0.05 + i) * 0.85;
        p.x += (targetX - p.x) * 0.12;
        p.y += (targetY - p.y) * 0.12;
      }} else {{
        const pt3 = heartPoint3D(p.t, p.zLayer, p.spread * beat);
        const rx = pt3.x * cosY - pt3.z * sinY;
        const rz = pt3.x * sinY + pt3.z * cosY;
        depthScale = Math.max(0.4, fov / (fov + rz));
        targetX = cx + rx * depthScale;
        targetY = cy + pt3.y * depthScale;

        p.x += (targetX - p.x) * 0.14;
        p.y += (targetY - p.y) * 0.14;
      }}

      const alpha = Math.max(0.28, Math.min(1, p.alpha * (0.78 + 0.22 * Math.sin(p.phase)) * depthScale));
      ctx.beginPath();
      ctx.arc(p.x, p.y, Math.max(0.85, p.r * depthScale), 0, Math.PI * 2);
      ctx.fillStyle = p.color;
      ctx.shadowBlur = mode === "TEXT" ? 10 : 8;
      ctx.shadowColor = p.color;
      ctx.globalAlpha = alpha;
      ctx.fill();
    }}
    ctx.shadowBlur = 0;

    const textRingAlphaFactor = mode === "HEART" ? 1 : 0.06;
    const activeFont = fonts[currentFontIdx];
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";

    for (const node of textNodes) {{
      node.changeTimer++;
      if (node.changeTimer > 170) {{
        node.changeTimer = 0;
        node.phrase = idiomas[Math.floor(Math.random() * idiomas.length)];
      }}

      const pt3 = heartPoint3D(node.t, 0, node.layer * beat);
      const rx = pt3.x * cosY - pt3.z * sinY;
      const rz = pt3.x * sinY + pt3.z * cosY;
      const depthScale = Math.max(0.4, fov / (fov + rz));

      const x = cx + rx * depthScale;
      const y = cy + pt3.y * depthScale;

      const frontVisibility = rz > 0 ? 0.35 : 0.95;
      const alphaPulse = frontVisibility * textRingAlphaFactor * (0.75 + 0.25 * Math.sin(frame * 0.035 + node.phase));

      if (alphaPulse > 0.04) {{
        ctx.globalAlpha = Math.min(1, alphaPulse);
        const fontSize = Math.round(node.size * activeFont.ringScale * depthScale);
        ctx.font = `${{activeFont.weight}} ${{fontSize}}px ${{activeFont.family}}`;
        ctx.fillStyle = node.color;
        ctx.shadowBlur = 10;
        ctx.shadowColor = node.color;
        ctx.fillText(node.phrase, x, y);
      }}
    }}

    ctx.globalAlpha = 1;
    ctx.shadowBlur = 0;
    requestAnimationFrame(render);
  }}
  render();

  const overlay = document.getElementById("photoOverlay");
  let photoTimer = null;

  function startPhotoCarousel() {{
    if (photoTimer) clearInterval(photoTimer);
    overlay.innerHTML = "";
    if (!fotos || fotos.length === 0) return;

    let pIdx = 0;
    const imgEl = document.createElement("img");
    imgEl.className = "heart-photo";
    imgEl.src = fotos[0];
    overlay.appendChild(imgEl);
    setTimeout(() => imgEl.classList.add("visible"), 80);

    if (fotos.length > 1) {{
      photoTimer = setInterval(() => {{
        imgEl.classList.remove("visible");
        setTimeout(() => {{
          pIdx = (pIdx + 1) % fotos.length;
          imgEl.src = fotos[pIdx];
          imgEl.classList.add("visible");
        }}, 850);
      }}, 3600);
    }}
  }}

  startPhotoCarousel();

  document.getElementById("localFileInput").addEventListener("change", (e) => {{
    const files = Array.from(e.target.files);
    if (!files.length) return;
    fotos = [];
    let loaded = 0;
    files.forEach((file) => {{
      const reader = new FileReader();
      reader.onload = (ev) => {{
        fotos.push(ev.target.result);
        loaded++;
        if (loaded === files.length) {{
          startPhotoCarousel();
        }}
      }};
      reader.readAsDataURL(file);
    }});
  }});
</script>
</body>
</html>
"""

components.html(html_heart, height=900, scrolling=False)
