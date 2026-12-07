import base64
import glob
import json
import os
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Corazón de Te Amo en 156 Idiomas",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    #MainMenu, footer {visibility: hidden;}
    header[data-testid="stHeader"] {
        background: transparent !important;
    }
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
    section[data-testid="stSidebar"] {
        background-color: #0d040a;
        border-right: 1px solid rgba(255, 65, 108, 0.3);
    }
    section[data-testid="stSidebar"] * {
        color: #ffe4ec !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

IDIOMAS = [
    "Te amo", "I love you", "Je t'aime", "Ti amo", "Eu te amo", "Ich liebe dich",
    "愛してる", "사랑해", "我爱你", "我愛你", "Я тебя люблю", "أحبك",
    "मैं तुमसे प्यार करता हूँ", "Σ' αγαπώ", "Ik hou van jou", "Jag älskar dig",
    "Jeg elsker deg", "Jeg elsker dig", "Minä rakastan sinua", "Ég elska þig",
    "Kocham cię", "Miluji tě", "Ľúbim ťa", "Szeretlek", "Te iubesc",
    "Обичам те", "Я тебе кохаю", "Volim te", "Волим те", "Ljubim te",
    "Те сакам", "Të dua", "Aš tave myliu", "Es tevi mīlu", "Ma armastan sind",
    "Tá grá agam duit", "Rwy'n dy garu di", "Tha gaol agam ort", "T'estimo",
    "Quérote", "Maite zaitut", "Inħobbok", "Ech hunn dech gär", "Я цябе кахаю",
    "Eg elski teg", "Ti tengu caru", "T'amo", "Ti vogghiu beni", "Te amo",
    "Nimitztlazohtla", "In yaakumech", "Nadxii lii", "Kú'u ini rí yo'ó",
    "Di mä'ä'i", "Juchari uékani", "K'uxubinot", "Kuyayki", "Munsmawa",
    "Rohayhu", "Piwkeyeyu", "Katwaj", "Yatinwajo'", "Mwen renmen ou",
    "Mi stima bo", "Ayóó'ánííníshní", "ᎬᎨᏳᎢ", "Techíȟila", "ᓇᒡᓕᒋᕙᒋᑦ",
    "Asavakkit", "Seni seviyorum", "אני אוהב אותך", "دوستت دارم",
    "Ez ji te hez dikim", "Ես քեզ սիրում եմ", "მიყვარხარ", "Mən səni sevirəm",
    "Мен сені жақсы көремін", "Men seni sevaman", "Мен сени сүйөм",
    "Ман туро дӯст медорам", "Men seni söýýärin", "Би чамд хайртай",
    "ང་ཁྱེད་རང་ལ་དགའ་པོ་ཡོད", "میں تم سے پیار کرتا ہوں", "আমি তোমায় ভালোবাসি",
    "ਮੈਂ ਤੈਨੂੰ ਪਿਆਰ ਕਰਦਾ ਹਾਂ", "நான் உன்னை காதலிக்கிறேன்", "నేను నిన్ను ప్రేమిస్తున్నాను",
    "मी तुझ्यावर प्रेम करतो", "હું તને પ્રેમ કરું છું", "ನಾನು ನಿನ್ನನ್ನು ಪ್ರೀತಿಸುತ್ತೇನೆ",
    "ഞാൻ നിന്നെ സ്നേഹിക്കുന്നു", "මම ඔයාට ආදරෙයි", "म तिमीलाई माया गर्छु",
    "ང་ཁྱོད་ལུ་དགའ", "زه تا سره مینه لرم", "އަހަރެން ތިބާދެކެ ލޯބިވޭ",
    "ฉันรักคุณ", "Anh yêu em", "Aku cinta kamu", "Saya cinta padamu",
    "Mahal kita", "Gihigugma tika", "Ay-ayaten ka", "Aku tresno sliramu",
    "Abdi bogoh ka anjeun", "မင်းကိုချစ်တယ်", "បងស្រលាញ់អូន", "ຂ້ອຍຮັກເຈົ້າ",
    "Kuv hlub koj", "Ha'u hadomi ó", "Góa ài lí", "Nakupenda",
    "እወድሻለሁ", "Sin jaalladha", "የፍቅረኪ እየ", "Waan ku jeclahay",
    "Ina son ki", "Mo nifẹ rẹ", "A hụrụ m gị n'anya", "Ngiyakuthanda",
    "Ndiyakuthanda", "Ek het jou lief", "Ke a o rata", "Ke a go rata",
    "Ngiyakutsandza", "Ndinokuda", "Ndimakukonda", "Ndagukunda",
    "Nkwagala", "Nalingi yo", "Mono ke zola nge", "Tiako ianao",
    "Dama la nob", "N'bi fe", "Mi yidma", "Me dɔ wo", "Melɔ̃ wò",
    "Ḥemmleɣ-kem", "N' ta amau", "Aloha wau iā ʻoe", "Aroha ahau ki a koe",
    "Ou te alofa ia te oe", "ʻOku ou ʻofa atu", "Au domoni iko",
    "Ua here vau ia oe", "Hu guaiya hao", "Mi laikim yu", "Mi lavem yu",
    "Ij yokwe eok", "Ak betik a renguk er kau", "Aio eko", "I tangiriko",
    "E alofa au ia te koe", "Mi amas vin"
]

with st.sidebar:
    st.markdown("### ❤️ Personalizar Corazón")
    uploaded_files = st.file_uploader(
        "Sube tus fotos para que aparezcan en el corazón",
        type=["png", "jpg", "jpeg", "webp"],
        accept_multiple_files=True,
    )
    color_tema = st.selectbox(
        "Color del corazón",
        ["Rojo / Rosa Neón", "Rosa Brillante (Partículas)", "Dorado y Rubí", "Violeta Cósmico"],
    )

fotos_base64 = []

if os.path.isdir("fotos"):
    for ext in ("*.png", "*.jpg", "*.jpeg", "*.webp"):
        for filepath in sorted(glob.glob(os.path.join("fotos", ext))):
            with open(filepath, "rb") as img_f:
                b64 = base64.b64encode(img_f.read()).decode("utf-8")
                ext_clean = filepath.split(".")[-1].lower()
                mime = "image/jpeg" if ext_clean in ("jpg", "jpeg") else f"image/{ext_clean}"
                fotos_base64.append(f"data:{mime};base64,{b64}")

if uploaded_files:
    for file in uploaded_files:
        b64 = base64.b64encode(file.read()).decode("utf-8")
        mime = file.type or "image/jpeg"
        fotos_base64.append(f"data:{mime};base64,{b64}")

idiomas_json = json.dumps(IDIOMAS, ensure_ascii=False)
fotos_json = json.dumps(fotos_base64)
tema_json = json.dumps(color_tema, ensure_ascii=False)

html_heart = f"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Plus+Jakarta+Sans:wght@500;700&display=swap" rel="stylesheet">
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
    transform: translate(-50%, -46%);
    z-index: 5;
    pointer-events: none;
    display: flex;
    align-items: center;
    justify-content: center;
  }}
  .heart-photo {{
    width: clamp(130px, 20vw, 210px);
    height: clamp(130px, 20vw, 210px);
    border-radius: 50%;
    object-fit: cover;
    border: 2.5px solid rgba(255, 117, 143, 0.85);
    box-shadow:
      0 0 30px rgba(255, 42, 95, 0.75),
      0 0 65px rgba(255, 117, 143, 0.45);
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
  .upload-btn {{
    position: fixed;
    bottom: 22px;
    left: 50%;
    transform: translateX(-50%);
    z-index: 999;
    background: rgba(255, 42, 95, 0.35);
    border: 1.5px solid rgba(255, 117, 143, 0.75);
    color: #ffffff;
    padding: 10px 22px;
    border-radius: 999px;
    font-size: 0.85rem;
    font-weight: 700;
    cursor: pointer;
    backdrop-filter: blur(8px);
    box-shadow: 0 0 20px rgba(255, 42, 95, 0.4);
    transition: all 0.25s ease;
  }}
  .upload-btn:hover {{
    background: rgba(255, 42, 95, 0.7);
    transform: translateX(-50%) scale(1.05);
  }}
  #localFileInput {{
    display: none;
  }}
</style>
</head>
<body>
  <canvas id="scene"></canvas>
  <div class="photo-overlay" id="photoOverlay"></div>
  <button class="upload-btn" onclick="document.getElementById('localFileInput').click()">📸 Subir / Cambiar fotos</button>
  <input type="file" id="localFileInput" accept="image/*" multiple>

<script>
  const idiomas = {idiomas_json};
  let fotos = {fotos_json};
  const tema = {tema_json};

  const palettes = {{
    "Rojo / Rosa Neón": ["#ff2a5f", "#ff5c8a", "#ff8fa3", "#ffb3c1", "#ff0a54"],
    "Rosa Brillante (Partículas)": ["#ff69b4", "#ff85c1", "#ffb6c1", "#f472b6", "#fbcfe8"],
    "Dorado y Rubí": ["#ff2a5f", "#ffd166", "#ff758f", "#f77f00", "#ffe5ec"],
    "Violeta Cósmico": ["#e879f9", "#c084fc", "#f472b6", "#818cf8", "#fbcfe8"]
  }};
  const colors = palettes[tema] || palettes["Rojo / Rosa Neón"];

  const canvas = document.getElementById("scene");
  const ctx = canvas.getContext("2d");
  let W, H, cx, cy, heartScale;

  function resize() {{
    W = canvas.width = window.innerWidth;
    H = canvas.height = window.innerHeight;
    cx = W / 2;
    cy = H / 2 - H * 0.03;
    heartScale = Math.min(W, H) / 36;
  }}
  window.addEventListener("resize", resize);
  resize();

  function heartPoint(t, scaleFactor = 1) {{
    const x = 16 * Math.pow(Math.sin(t), 3);
    const y = -(13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t));
    return {{
      x: x * heartScale * scaleFactor,
      y: y * heartScale * scaleFactor
    }};
  }}

  const textNodes = [];
  const totalTextNodes = 175;
  for (let i = 0; i < totalTextNodes; i++) {{
    const t = (i / totalTextNodes) * Math.PI * 2 + (Math.random() - 0.5) * 0.12;
    const layer = i % 3 === 0 ? (0.35 + Math.random() * 0.5) : (0.82 + Math.random() * 0.22);
    textNodes.push({{
      t: t,
      layer: layer,
      phrase: idiomas[i % idiomas.length],
      color: colors[i % colors.length],
      size: Math.round(10 + Math.random() * 5),
      phase: Math.random() * Math.PI * 2,
      changeTimer: Math.floor(Math.random() * 160)
    }});
  }}

  const sparkles = Array.from({{ length: 420 }}, () => {{
    const t = Math.random() * Math.PI * 2;
    const spread = 0.92 + (Math.random() - 0.5) * 0.28;
    return {{
      t: t,
      spread: spread,
      ox: (Math.random() - 0.5) * 18,
      oy: (Math.random() - 0.5) * 18,
      r: Math.random() * 2.1 + 0.5,
      color: colors[Math.floor(Math.random() * colors.length)],
      alpha: Math.random(),
      speed: 0.015 + Math.random() * 0.025
    }};
  }});

  const bgStars = Array.from({{ length: 130 }}, () => ({{
    x: Math.random() * W,
    y: Math.random() * H,
    r: Math.random() * 1.4 + 0.3,
    alpha: Math.random() * 0.7
  }}));

  let frame = 0;
  function render() {{
    frame++;
    ctx.clearRect(0, 0, W, H);

    const time = frame * 0.045;
    const beat = 1 + 0.075 * Math.pow(Math.sin(time), 4) + 0.03 * Math.pow(Math.sin(time * 2 + 0.4), 6);

    for (const s of bgStars) {{
      ctx.beginPath();
      ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
      ctx.fillStyle = "#ffffff";
      ctx.globalAlpha = s.alpha * (0.6 + 0.4 * Math.sin(frame * 0.02 + s.x));
      ctx.fill();
    }}

    for (const sp of sparkles) {{
      sp.alpha += sp.speed;
      if (sp.alpha > 1 || sp.alpha < 0.1) sp.speed *= -1;
      const pt = heartPoint(sp.t, sp.spread * beat);
      const px = cx + pt.x + sp.ox * beat;
      const py = cy + pt.y + sp.oy * beat;

      ctx.beginPath();
      ctx.arc(px, py, sp.r, 0, Math.PI * 2);
      ctx.fillStyle = sp.color;
      ctx.shadowBlur = 10;
      ctx.shadowColor = sp.color;
      ctx.globalAlpha = Math.max(0.1, Math.min(0.95, sp.alpha));
      ctx.fill();
    }}
    ctx.shadowBlur = 0;

    ctx.textAlign = "center";
    ctx.textBaseline = "middle";

    for (const node of textNodes) {{
      node.changeTimer++;
      if (node.changeTimer > 150) {{
        node.changeTimer = 0;
        node.phrase = idiomas[Math.floor(Math.random() * idiomas.length)];
      }}

      const wobbleT = node.t + Math.sin(frame * 0.012 + node.phase) * 0.03;
      const pt = heartPoint(wobbleT, node.layer * beat);
      const x = cx + pt.x;
      const y = cy + pt.y;

      const alphaPulse = 0.68 + 0.32 * Math.sin(frame * 0.035 + node.phase);
      ctx.globalAlpha = alphaPulse;
      ctx.font = `700 ${{Math.round(node.size * (0.9 + 0.15 * beat))}}px 'Plus Jakarta Sans', sans-serif`;
      ctx.fillStyle = node.color;
      ctx.shadowBlur = 12;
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
