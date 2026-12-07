import base64
import glob
import json
import os
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Corazón Estético de Te Amo",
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
        max-width: 100% !important;
    }
    iframe {
        display: block;
        width: 100vw !important;
        height: 100vh !important;
        border: none !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Selección curada de frases estéticas y equilibradas para que no deformen la silueta
IDIOMAS_ESTETICOS = [
    "Te amo", "I love you", "Je t'aime", "Ti amo", "Eu te amo",
    "Ich liebe dich", "愛してる", "사랑해", "我爱你", "Я тебя люблю",
    "أحبك", "Σ' αγαπώ", "Ik hou van jou", "Jag älskar dig", "Kocham cię",
    "Te iubesc", "Volim te", "Të dua", "T'estimo", "Maite zaitut",
    "Inħobbok", "Seni seviyorum", "אני אוהב אותך", "دوستت دارم",
    "ฉันรักคุณ", "Anh yêu em", "Aku cinta kamu", "Mahal kita",
    "Nakupenda", "Aloha wau iā ʻoe", "Mi amas vin", "Amo-te",
    "Szeretlek", "Miluji tě", "Aš tave myliu", "Es tevi mīlu"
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
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;1,600&family=Plus+Jakarta+Sans:wght@500;700&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 100%;
    height: 100%;
    overflow: hidden;
    background: radial-gradient(circle at center, #14030b 0%, #030106 85%);
    font-family: 'Plus Jakarta Sans', sans-serif;
    user-select: none;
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
    transform: translate(-50%, -44%);
    z-index: 5;
    pointer-events: none;
    display: flex;
    align-items: center;
    justify-content: center;
  }}
  .heart-photo {{
    width: clamp(115px, 18vw, 185px);
    height: clamp(115px, 18vw, 185px);
    border-radius: 50%;
    object-fit: cover;
    border: 2px solid rgba(255, 255, 255, 0.65);
    box-shadow:
      0 0 28px rgba(255, 42, 95, 0.7),
      0 0 60px rgba(255, 117, 143, 0.4);
    opacity: 0;
    transition: opacity 0.9s ease, transform 0.9s ease;
    animation: photoBeat 1.35s infinite ease-in-out;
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
    gap: 10px;
    align-items: center;
    justify-content: center;
    flex-wrap: wrap;
    width: max-content;
    max-width: 94vw;
  }}
  .glass-btn {{
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.25);
    color: #ffffff;
    padding: 9px 18px;
    border-radius: 999px;
    font-size: 0.82rem;
    font-weight: 600;
    cursor: pointer;
    backdrop-filter: blur(10px);
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
    transition: all 0.25s ease;
  }}
  .glass-btn:hover {{
    background: rgba(255, 255, 255, 0.2);
    transform: translateY(-2px);
  }}
  #localFileInput {{
    display: none;
  }}
</style>
</head>
<body>
  <canvas id="scene"></canvas>
  <div class="photo-overlay" id="photoOverlay"></div>

  <div class="controls-bar">
    <button class="glass-btn" onclick="document.getElementById('localFileInput').click()">📸 Subir fotos</button>
    <button class="glass-btn" id="themeBtn" onclick="cycleTheme()">🎨 Color: Rojo Neón</button>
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

  let currentThemeIdx = 0;
  function cycleTheme() {{
    currentThemeIdx = (currentThemeIdx + 1) % themes.length;
    const t = themes[currentThemeIdx];
    document.body.style.background = t.bg;
    document.getElementById("themeBtn").textContent = "🎨 Color: " + t.name;
    textNodes.forEach((n, i) => n.color = t.colors[i % t.colors.length]);
    sparkles.forEach((s, i) => s.color = t.colors[i % t.colors.length]);
  }}

  const canvas = document.getElementById("scene");
  const ctx = canvas.getContext("2d");
  let W, H, cx, cy, heartScale;

  function resize() {{
    W = canvas.width = window.innerWidth;
    H = canvas.height = window.innerHeight;
    cx = W / 2;
    cy = H / 2 - H * 0.04;
    heartScale = Math.min(W, H) / 37;
  }}
  window.addEventListener("resize", resize);
  resize();

  // Ecuación de corazón más estilizada y pronunciada (hendidura profunda y punta definida)
  function heartPoint(t, scaleFactor = 1) {{
    const x = 16 * Math.pow(Math.sin(t), 3);
    const y = -(13.5 * Math.cos(t) - 5.2 * Math.cos(2 * t) - 2.1 * Math.cos(3 * t) - Math.cos(4 * t));
    return {{
      x: x * heartScale * scaleFactor,
      y: y * heartScale * scaleFactor
    }};
  }}

  // 1. Anillo principal bien definido de texto alrededor del corazón (contorno nítido)
  const textNodes = [];
  const outerCount = 68;
  for (let i = 0; i < outerCount; i++) {{
    const t = (i / outerCount) * Math.PI * 2;
    textNodes.push({{
      t: t,
      layer: 1.0,
      phrase: idiomas[i % idiomas.length],
      color: themes[0].colors[i % themes[0].colors.length],
      size: 11.5,
      phase: i * 0.25,
      changeTimer: Math.floor(Math.random() * 180)
    }});
  }}

  // Segundo anillo interior más sutil para dar profundidad sin perder la forma
  const innerCount = 34;
  for (let i = 0; i < innerCount; i++) {{
    const t = (i / innerCount) * Math.PI * 2 + 0.09;
    textNodes.push({{
      t: t,
      layer: 0.74,
      phrase: idiomas[(i + 7) % idiomas.length],
      color: themes[0].colors[(i + 2) % themes[0].colors.length],
      size: 9.5,
      phase: i * 0.4,
      changeTimer: Math.floor(Math.random() * 180)
    }});
  }}

  // 2. Partículas finas que remarcan la silueta exacta del corazón
  const sparkles = Array.from({{ length: 520 }}, (_, i) => {{
    const t = Math.random() * Math.PI * 2;
    // Concentradas muy cerca del borde (0.94 a 1.06) para que el corazón se vea súper marcado
    const spread = 0.94 + (Math.random() - 0.5) * 0.14;
    return {{
      t: t,
      spread: spread,
      ox: (Math.random() - 0.5) * 8,
      oy: (Math.random() - 0.5) * 8,
      r: Math.random() * 1.9 + 0.5,
      color: themes[0].colors[i % themes[0].colors.length],
      alpha: Math.random(),
      speed: 0.015 + Math.random() * 0.025
    }};
  }});

  // 3. Estrellas suaves de fondo
  const bgStars = Array.from({{ length: 110 }}, () => ({{
    x: Math.random() * W,
    y: Math.random() * H,
    r: Math.random() * 1.3 + 0.2,
    alpha: Math.random() * 0.55
  }}));

  let frame = 0;
  function render() {{
    frame++;
    ctx.clearRect(0, 0, W, H);

    // Latido suave y elegante
    const time = frame * 0.042;
    const beat = 1 + 0.065 * Math.pow(Math.sin(time), 4) + 0.025 * Math.pow(Math.sin(time * 2 + 0.4), 6);

    // Estrellas de fondo
    for (const s of bgStars) {{
      ctx.beginPath();
      ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
      ctx.fillStyle = "#ffffff";
      ctx.globalAlpha = s.alpha * (0.6 + 0.4 * Math.sin(frame * 0.02 + s.x));
      ctx.fill();
    }}

    // Partículas del contorno
    for (const sp of sparkles) {{
      sp.alpha += sp.speed;
      if (sp.alpha > 1 || sp.alpha < 0.15) sp.speed *= -1;
      const pt = heartPoint(sp.t, sp.spread * beat);
      const px = cx + pt.x + sp.ox * beat;
      const py = cy + pt.y + sp.oy * beat;

      ctx.beginPath();
      ctx.arc(px, py, sp.r, 0, Math.PI * 2);
      ctx.fillStyle = sp.color;
      ctx.shadowBlur = 8;
      ctx.shadowColor = sp.color;
      ctx.globalAlpha = Math.max(0.15, Math.min(0.95, sp.alpha));
      ctx.fill();
    }}
    ctx.shadowBlur = 0;

    // Palabras formando el contorno estético del corazón
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";

    for (const node of textNodes) {{
      node.changeTimer++;
      if (node.changeTimer > 170) {{
        node.changeTimer = 0;
        node.phrase = idiomas[Math.floor(Math.random() * idiomas.length)];
      }}

      // Movimiento lento y fluido alrededor de la silueta del corazón
      const flowingT = node.t + frame * 0.0025;
      const pt = heartPoint(flowingT, node.layer * beat);
      const x = cx + pt.x;
      const y = cy + pt.y;

      const alphaPulse = (node.layer === 1.0 ? 0.78 : 0.45) + 0.22 * Math.sin(frame * 0.035 + node.phase);
      ctx.globalAlpha = Math.min(1, alphaPulse);
      ctx.font = `600 ${{Math.round(node.size * (0.92 + 0.12 * beat))}}px 'Plus Jakarta Sans', sans-serif`;
      ctx.fillStyle = node.color;
      ctx.shadowBlur = 10;
      ctx.shadowColor = node.color;
      ctx.fillText(node.phrase, x, y);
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

components.html(html_heart, scrolling=False)
