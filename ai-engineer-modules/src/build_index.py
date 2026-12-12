#!/usr/bin/env python3
"""Build index.html for the module pages: python3 -I build_index.py"""
import pathlib, html
SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
M = [
 ("Level 1 · Programming fundamentals", [
  (1, "module-01-python.html", "Python, from basics to advanced", "Variables, loops, functions, strings, lists, dictionaries, OOP, files and exceptions.", "Smart Price Comparison Tool · Image Scraper with Flask", "≈ 3 weeks"),
  (2, "module-02-numerical-python.html", "Numerical programming in Python", "NumPy arrays, Pandas cleaning and grouping, Matplotlib, Seaborn and Plotly charts.", "WhatsApp Chat Analysis · Covid-19 Impacts · Movie Recommender", "≈ 3 weeks"),
  (3, "module-03-ai-and-prompting.html", "AI foundations, APIs and real-world prompting", "How AI and LLMs work, calling an LLM API from Python, prompt techniques, RAG.", "Dynamic Mock Interviewer", "≈ 2 weeks"),
  (4, "module-04-sql-and-etl.html", "Database management and ETL with SQL", "MySQL and PostgreSQL, keys, constraints, queries, joins, subqueries, grouping, ETL.", "IPL Case Study · Smartphone Sorting · Music Store Analysis", "≈ 3 weeks"),
  (5, "module-05-eda.html", "Exploratory data analysis", "A seven-step EDA routine applied to five real datasets.", "Student Performance · Red Wine · Forest Fires · Flight Price · Play Store", "≈ 2 weeks"),
 ]),
 ("Level 2 · Applied ML engineering", [
  (6, "module-06-statistics.html", "Statistics for AI engineers", "Distributions, CLT, hypothesis tests, p-values, t, z, chi-square, F-test and ANOVA.", "A/B Test of a Checkout Page", "≈ 3 weeks"),
  (7, "module-07-feature-engineering.html", "Feature engineering", "Missing values, imbalance and SMOTE, outliers, scaling, PCA, encoding, pipelines.", "Titanic Feature Pipeline", "≈ 2 weeks"),
  (8, "module-08-supervised-ml.html", "Supervised machine learning", "Regression, logistic regression, trees, SVM, Naive Bayes, random forest, XGBoost, KNN.", "Weather · Diabetes · Heart Disease Prediction", "≈ 5 weeks"),
  (9, "module-09-unsupervised-ml.html", "Unsupervised ML and time series", "PCA, K-means, hierarchical, DBSCAN, anomaly detection, ARIMA forecasting.", "Diamond Price Prediction", "≈ 3 weeks"),
  (10, "module-10-deep-learning.html", "Neural networks and deep learning", "Perceptron to ANN, Keras and PyTorch, CNNs, object detection, YOLO, GANs.", "Credit Card Fraud Detection · CNN and GAN labs", "≈ 5 weeks"),
 ]),
 ("Level 3 · Deep learning, NLP, computer vision and automation", [
  (11, "module-11-deep-learning-for-ai-engineers.html", "Deep learning for AI engineers", "How networks learn, training tricks, CNN, RNN and transformer families, saving and serving models.", "Deploy an Image Classifier as an API", "≈ 3 weeks"),
  (12, "module-12-nlp.html", "Natural language processing", "Tokens, cleaning, stemming, regex, bag of words, TF-IDF, embeddings, speech to text.", "Voice-to-Text Converter · Smart Voice Response System", "≈ 3 weeks"),
  (13, "module-13-computer-vision.html", "Computer vision with OpenCV", "Images as arrays, filters, edges, contours, detection with YOLO, tracking, OCR.", "Object Tracking · Image Classification · Image to Text", "≈ 3 weeks"),
  (14, "module-14-ai-workflow-automation.html", "AI workflow automation", "Triggers, actions and AI steps with n8n, Zapier and Python; email, meetings and tasks.", "AI Office Assistant", "≈ 2 weeks"),
  (15, "module-15-multi-agent-systems.html", "Multi-agent systems and conversational bots", "Routers, specialist agents, hand-offs, shared memory, WhatsApp and web chat bots.", "Multi-Agent Customer Support Bot", "≈ 2 weeks"),
 ]),
 ("Level 4 · Advanced Gen AI ecosystem", [
  (16, "module-16-transformers.html", "Transformers", "Attention worked by hand, encoders and decoders, positional encoding, BERT, GPT, T5.", "Summarise and Translate Text", "≈ 2 weeks"),
  (17, "module-17-rnn.html", "Recurrent neural networks", "Hidden state, unrolling, vanishing gradients and why memory fades.", "Character-Level Text Generator", "≈ 1 week"),
  (18, "module-18-lstm.html", "LSTM", "Cell state and the three gates, GRU, sequence windows for forecasting.", "Delhi Temperature Forecast", "≈ 1 week"),
  (19, "module-19-forward-and-backprop.html", "Forward pass and backpropagation", "A tiny network worked step by step, chain rule, gradients, learning rate.", "Tiny Autograd Engine", "≈ 1 week"),
  (20, "module-20-cnn-tensorflow-pytorch-hf.html", "CNNs, TensorFlow, PyTorch and Hugging Face", "Convolutions and pooling, the two big frameworks, pipelines and the HF Hub.", "Telegram LLM Chatbot · Text-to-Speech Converter", "≈ 3 weeks"),
 ]),
 ("Level 5 · Advanced agentic AI", [
  (21, "module-21-agentic-ai.html", "Agentic AI and types of agents", "Reflex, model-based, goal-based, utility and learning agents; single vs multi-agent.", "Agent Types Simulator", "≈ 1 week"),
  (22, "module-22-decision-making.html", "Decision making in agents", "Expected utility, Bayes, bandits, Q-learning and LLMs as decision makers.", "Bandit · Q-Learning · LLM Decision Agent", "≈ 2 weeks"),
  (23, "module-23-langchain-langgraph-ollama.html", "LangChain, LangGraph and Ollama", "Chains, tools, agents, memory, state graphs and local models.", "Local Study Assistant", "≈ 2 weeks"),
  (24, "module-24-rag-datastax-langflow.html", "RAG, DataStax and Langflow", "Chunking, embeddings, retrieval quality, agentic RAG, Astra DB and visual flows.", "Course Q&A Assistant on Astra DB", "≈ 2 weeks"),
  (25, "module-25-bots-and-agents.html", "Bots and AI agents", "Agent design, tools and memory, architectures, testing, speed and deployment.", "RAG Agent · Plant Disease Agent · Personal Assistant", "≈ 3 weeks"),
 ]),
 ("Bonus · Career", [
  ("B", "bonus-career-and-ai-tools.html", "Career preparation and AI tools", "ATS-friendly resume, portfolio, interview rounds and question bank, AI mock interviews, 20+ AI tools.", "Your Job-Ready Portfolio", "≈ 1 week"),
 ]),
]
tpl = (SRC / "template.html").read_text()
head_css = tpl[tpl.index("<script>"):tpl.index("/* extras for module pages */")]
theme_js = tpl[tpl.rindex("<script>"):tpl.rindex("</script>") + 9]
# keep only the theme part of the page script
js = """<script>
{
  const root=document.documentElement;
  const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
  const mq=matchMedia('(prefers-color-scheme: dark)');
  let mode=store.get('aie-theme')||'auto';
  const segBtns=[...document.querySelectorAll('.seg button')];
  const apply=()=>{const viewer=root.getAttribute('data-theme');
    const dark=mode==='dark'||(mode==='auto'&&(viewer?viewer==='dark':mq.matches));
    root.classList.toggle('dark',dark);segBtns.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.mode===mode)));};
  segBtns.forEach(b=>b.addEventListener('click',()=>{mode=b.dataset.mode;store.set('aie-theme',mode);apply()}));
  mq.addEventListener('change',apply);
  new MutationObserver(apply).observe(root,{attributes:true,attributeFilter:['data-theme']});
  apply();
  let done=JSON.parse(store.get('aie-done')||'{}');
  document.querySelectorAll('.card input[type=checkbox]').forEach(cb=>{
    cb.checked=!!done[cb.dataset.m];cb.closest('.card').classList.toggle('done',cb.checked);
    cb.addEventListener('change',()=>{done[cb.dataset.m]=cb.checked;store.set('aie-done',JSON.stringify(done));
      cb.closest('.card').classList.toggle('done',cb.checked);count();});});
  const count=()=>{const n=Object.values(done).filter(Boolean).length;document.getElementById('donecount').textContent=n;
    document.getElementById('donebar').style.width=Math.round(n*100/26)+'%';};
  count();
}
</script>"""
cards = []
for level, mods in M:
    cards.append(f'<h2 class="lvl">{html.escape(level)}</h2>\n<div class="grid">')
    for n, f, t, d, p, w in mods:
        cards.append(f'''<article class="card"><a class="cover" href="{f}"><span class="num">{"Bonus" if n=="B" else f"Module {n}"}</span>
<h3>{html.escape(t)}</h3><p>{html.escape(d)}</p>
<p class="proj"><span>Project</span>{html.escape(p)}</p></a>
<div class="foot"><span>{w}</span><label><input type="checkbox" data-m="{n}"> Done</label></div></article>''')
    cards.append('</div>')
page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Engineer Course · Study material, modules 1 to 25</title>
<meta name="claude:search" content="Index of beginner-friendly study material for all 25 modules of an AI Engineer course, from Python, SQL, statistics and machine learning to deep learning, NLP, computer vision, transformers, RAG and AI agents, plus a career and AI tools page. Each module has a hands-on project. Card grid with progress tracking and light and dark themes.">
{head_css}
.page{{max-width:1150px;margin:0 auto;padding:clamp(16px,3vw,40px) max(16px,3vw) 80px}}
.hero{{padding:clamp(20px,4vw,40px) 0 24px;border-bottom:3px solid var(--accent);margin-bottom:8px}}
.hero h1{{font:800 clamp(30px,1.3rem + 3vw,50px)/1.08 system-ui,-apple-system,"Segoe UI",sans-serif;margin:0 0 12px;color:var(--ink);letter-spacing:-.02em}}
.hero p{{color:var(--mute);font-size:clamp(17px,1rem + .4vw,20px);margin:0 0 10px;max-width:70ch}}
.prog{{display:flex;align-items:center;gap:12px;font:600 14px system-ui,sans-serif;margin-top:16px;color:var(--mute)}}
.prog .track{{flex:0 1 260px;height:10px;background:var(--code);border:1px solid var(--line);border-radius:99px;overflow:hidden}}
.prog .fill{{height:100%;width:0;background:var(--accent);transition:width .3s}}
h2.lvl{{font:700 clamp(19px,1rem + .7vw,24px) system-ui,sans-serif;margin:36px 0 14px;color:var(--ink)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,320px),1fr));gap:16px}}
.card{{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;transition:border-color .15s,transform .15s}}
.card:hover{{border-color:var(--accent);transform:translateY(-2px)}}
.card.done{{border-left:5px solid #16a34a}}
.cover{{display:block;padding:18px 18px 10px;text-decoration:none;color:var(--ink);flex:1}}
.num{{font:700 12px system-ui,sans-serif;text-transform:uppercase;letter-spacing:.08em;color:var(--accent)}}
.card h3{{font-size:19px;line-height:1.3;margin:6px 0 8px}}
.card p{{font-size:15px;line-height:1.55;color:var(--mute);margin:0 0 10px}}
.proj{{background:var(--code);border-radius:10px;padding:8px 10px;color:var(--ink)!important;font-size:14px!important}}
.proj span{{display:block;font:700 11px system-ui,sans-serif;text-transform:uppercase;letter-spacing:.08em;color:var(--mute);margin-bottom:2px}}
.foot{{display:flex;justify-content:space-between;align-items:center;padding:10px 18px 14px;font-size:14px;color:var(--mute);border-top:1px solid var(--line)}}
.foot label{{display:flex;align-items:center;gap:6px;cursor:pointer;min-height:32px}}
.foot input{{width:18px;height:18px;accent-color:var(--accent)}}
.extra{{margin-top:36px;padding:18px;border:1px dashed var(--line);border-radius:16px;font:15px/1.6 system-ui,sans-serif;color:var(--mute)}}
.extra a{{font-weight:600}}
.howto{{font:16px/1.65 system-ui,sans-serif;max-width:75ch}}
.howto li{{margin:4px 0}}
</style>
</head>
<body>
<div class="topbar ui">
  <span class="name">AI Engineer Course · Modules 1–25</span>
  <div class="seg" role="group" aria-label="Theme">
    <button data-mode="light" aria-pressed="false">Light</button>
    <button data-mode="dark" aria-pressed="false">Dark</button>
    <button data-mode="auto" aria-pressed="false">Auto</button>
  </div>
</div>
<div class="page">
<header class="hero">
<h1>AI Engineer study material: all 25 modules</h1>
<p>Twenty-five study guides written in plain English, one for each module of the course syllabus, plus a bonus page on getting hired. Each guide explains every syllabus topic with examples, code and diagrams, then has practice questions, a quiz, a hands-on project and a cheat sheet.</p>
<div class="prog"><div class="track"><div class="fill" id="donebar"></div></div><span><span id="donecount">0</span> of 26 pages done</span></div>
</header>
<section class="howto">
<h2 class="lvl">How to study with these pages</h2>
<ol>
<li>Go in order. Each module uses the skills from the ones before it.</li>
<li>Type every code example yourself in Jupyter or VS Code, then change it and predict what happens.</li>
<li>Try the practice questions before opening the answers.</li>
<li>Finish the module's project and put it on GitHub with a short README. By the end you will have a portfolio of more than 30 projects; the bonus page shows how to pick your best three.</li>
<li>Tick "Done" on a card when you finish a module. Your progress is saved in this browser.</li>
</ol>
</section>
{chr(10).join(cards)}
<p class="extra">Companion book for Module 3: <a href="https://claude.ai/artifact/Hhk2vkqko5nQtQ1yTcnWEX">Prompt Engineering in One Hour</a>. Levels 3 to 5 lean on diagrams to explain how things work; if a figure is unclear, read the text next to it and come back to it.</p>
</div>
{js}
</body>
</html>'''
(OUT / "index.html").write_text(page)
print("built index.html", len(page) // 1024, "KB")
