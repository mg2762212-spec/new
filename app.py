from flask import Flask, render_template_string
import os

app = Flask(__name__)

DETECTOR_URL = "https://amritrajbhagat31-plant-disease-detector.static.hf.space/index.html"

PAGE = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>PlantCare AI | Smart Leaf Health Assistant</title>
<style>
:root{--green:#1f6b45;--deep:#123d2b;--mint:#eaf5ed;--cream:#fbfdf9;--ink:#193126;--muted:#66776d}
*{box-sizing:border-box}body{margin:0;background:var(--cream);color:var(--ink);font-family:Inter,ui-sans-serif,system-ui,-apple-system,Segoe UI,Arial,sans-serif}
header{padding:18px 7%;display:flex;align-items:center;justify-content:space-between;background:#fff;border-bottom:1px solid #e5eee6;position:sticky;top:0;z-index:2}
.brand{font-size:20px;font-weight:800;color:var(--deep);letter-spacing:-.5px}.brand span{color:#5c9b68}.tag{font-size:12px;color:var(--green);background:var(--mint);padding:7px 11px;border-radius:99px;font-weight:700}
main{max-width:1100px;margin:auto;padding:46px 22px 70px}.hero{display:grid;grid-template-columns:1.2fr .8fr;gap:28px;align-items:center;padding:35px 0 45px}.eyebrow{color:var(--green);font-weight:800;text-transform:uppercase;font-size:12px;letter-spacing:1.5px}h1{font-size:clamp(38px,6vw,64px);line-height:1.03;letter-spacing:-2.6px;margin:14px 0 18px;color:var(--deep)}.hero p{font-size:17px;line-height:1.7;color:var(--muted);max-width:590px}.hero-art{background:linear-gradient(145deg,#e3f2e5,#f6f8df);border-radius:28px;min-height:270px;display:grid;place-items:center;font-size:100px;box-shadow:0 18px 45px #174a2512}
.btn{display:inline-block;background:var(--green);color:white;text-decoration:none;padding:13px 19px;border-radius:12px;font-weight:750;margin-top:8px}.btn:hover{background:var(--deep)}
.section-title{font-size:27px;color:var(--deep);margin:0 0 8px;letter-spacing:-.8px}.sub{color:var(--muted);line-height:1.6;margin:0 0 20px}.panel{background:#fff;border:1px solid #e3ece4;border-radius:22px;padding:24px;box-shadow:0 10px 35px #163e2410}.detector{width:100%;height:720px;border:0;border-radius:14px;background:#f6f8f5}.open-link{font-size:14px;color:var(--green);font-weight:700;margin-left:12px}.plants{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:18px}.plant{background:#fff;border:1px solid #e5eee6;padding:16px;border-radius:15px;font-weight:700}.plant small{display:block;color:var(--muted);font-weight:500;margin-top:5px}.tips{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:18px}.tip{background:var(--mint);border-radius:16px;padding:18px}.tip b{display:block;color:var(--deep);margin-bottom:7px}.tip p{margin:0;color:#52685a;font-size:14px;line-height:1.55}.notice{font-size:13px;color:#66776d;line-height:1.6;background:#f4f6f2;padding:14px 16px;border-radius:12px;margin-top:18px}footer{text-align:center;padding:25px;color:#718078;font-size:13px}
@media(max-width:760px){.hero{grid-template-columns:1fr;padding-top:25px}.hero-art{min-height:170px;font-size:76px}.plants{grid-template-columns:repeat(2,1fr)}.tips{grid-template-columns:1fr}.detector{height:780px}header{padding:15px 5%}}
</style>
</head>
<body>
<header><div class="brand">🌿 PlantCare<span> AI</span></div><div class="tag">CLASS 12 AI CAPSTONE</div></header>
<main>
<section class="hero"><div><div class="eyebrow">Smarter plant care starts here</div><h1>Give your plants<br>the care they deserve.</h1><p>Upload a clear photo of a single plant leaf to explore an AI-generated prediction of its possible condition, then learn simple ways to care for your plant.</p><a class="btn" href="#detector">Try leaf detection ↓</a></div><div class="hero-art" aria-label="Plant illustration">🪴</div></section>
<section id="detector" class="panel"><h2 class="section-title">AI Leaf Health Detector</h2><p class="sub">Upload one leaf photo in the detector below. For best results, use a clear, well-lit photo with one leaf visible.</p>
<iframe class="detector" src="https://amritrajbhagat31-plant-disease-detector.static.hf.space/index.html" title="Plant disease image classifier" loading="lazy" allow="camera; clipboard-read; clipboard-write"></iframe>
<p><a class="open-link" href="https://huggingface.co/spaces/amritrajbhagat31/plant-disease-detector" target="_blank" rel="noopener">If the detector does not load, open it in a new tab ↗</a></p>
<div class="notice"><b>Important:</b> This is an educational AI demonstration. Predictions can be wrong, especially for photos taken outdoors or plants outside the model's training categories. Do not use the result alone to decide how to treat a plant.</div></section>
<section style="margin-top:38px"><h2 class="section-title">Plants covered by the project</h2><p class="sub">The model's training categories include these eight plants.</p><div class="plants">
<div class="plant">🍅 Tomato<small>Leaf health categories</small></div><div class="plant">🥔 Potato<small>Leaf health categories</small></div><div class="plant">🫑 Pepper / Capsicum<small>Leaf health categories</small></div><div class="plant">🍇 Grape<small>Leaf health categories</small></div><div class="plant">🌽 Corn<small>Leaf health categories</small></div><div class="plant">🍎 Apple<small>Leaf health categories</small></div><div class="plant">🍓 Strawberry<small>Leaf health categories</small></div><div class="plant">🍒 Cherry<small>Leaf health categories</small></div>
</div></section>
<section style="margin-top:38px"><h2 class="section-title">Basic plant-care reminders</h2><div class="tips"><div class="tip"><b>☀️ Check sunlight</b><p>Learn the light needs of your plant and avoid sudden changes in its location.</p></div><div class="tip"><b>💧 Water thoughtfully</b><p>Check the soil before watering. Different plants need different watering routines.</p></div><div class="tip"><b>🔎 Inspect leaves</b><p>Look at both sides of leaves regularly and seek expert advice if symptoms spread.</p></div></div></section>
</main><footer>PlantCare AI · A student learning project · SDG 15: Life on Land</footer>
</body></html>'''

@app.route('/')
def home():
    return render_template_string(PAGE)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
