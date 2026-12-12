#!/usr/bin/env python3
"""Build module pages: python3 -I build.py  (run from anywhere)."""
import subprocess, pathlib, re, sys
SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
MODS = [
 ("m01", "module-01-python.html", "Module 1 · Python"),
 ("m02", "module-02-numerical-python.html", "Module 2 · NumPy, Pandas & charts"),
 ("m03", "module-03-ai-and-prompting.html", "Module 3 · AI, APIs & prompting"),
 ("m04", "module-04-sql-and-etl.html", "Module 4 · SQL & ETL"),
 ("m05", "module-05-eda.html", "Module 5 · Exploratory data analysis"),
 ("m06", "module-06-statistics.html", "Module 6 · Statistics"),
 ("m07", "module-07-feature-engineering.html", "Module 7 · Feature engineering"),
 ("m08", "module-08-supervised-ml.html", "Module 8 · Supervised ML"),
 ("m09", "module-09-unsupervised-ml.html", "Module 9 · Unsupervised ML"),
 ("m10", "module-10-deep-learning.html", "Module 10 · Deep learning"),
 ("m11", "module-11-deep-learning-for-ai-engineers.html", "Module 11 · Deep learning for AI engineers"),
 ("m12", "module-12-nlp.html", "Module 12 · NLP"),
 ("m13", "module-13-computer-vision.html", "Module 13 · Computer vision"),
 ("m14", "module-14-ai-workflow-automation.html", "Module 14 · AI workflow automation"),
 ("m15", "module-15-multi-agent-systems.html", "Module 15 · Multi-agent systems"),
 ("m16", "module-16-transformers.html", "Module 16 · Transformers"),
 ("m17", "module-17-rnn.html", "Module 17 · RNN"),
 ("m18", "module-18-lstm.html", "Module 18 · LSTM"),
 ("m19", "module-19-forward-and-backprop.html", "Module 19 · Forward & backpropagation"),
 ("m20", "module-20-cnn-tensorflow-pytorch-hf.html", "Module 20 · CNN, TensorFlow, PyTorch, Hugging Face"),
 ("m21", "module-21-agentic-ai.html", "Module 21 · Agentic AI & agent types"),
 ("m22", "module-22-decision-making.html", "Module 22 · Decision making, RL & LLMs"),
 ("m23", "module-23-langchain-langgraph-ollama.html", "Module 23 · LangChain, LangGraph & Ollama"),
 ("m24", "module-24-rag-datastax-langflow.html", "Module 24 · RAG, DataStax & Langflow"),
 ("m25", "module-25-bots-and-agents.html", "Module 25 · Bots & agents"),
 ("m26", "bonus-career-and-ai-tools.html", "Bonus · Career & AI tools"),
]
only = set(sys.argv[1:])
for i, (key, out, label) in enumerate(MODS):
    md = SRC / f"{key}.md"
    if not md.exists() or (only and key not in only):
        continue
    args = ["pandoc", str(md), "-f", "markdown+raw_html", "-t", "html5", "--standalone",
            "--template", str(SRC / "template.html"), "--toc", "--toc-depth=3",
            "-o", str(OUT / out)]
    if i > 0:
        args += ["-V", f"prev={MODS[i-1][2]}", "-V", f"prevfile={MODS[i-1][1]}"]
    if i < len(MODS) - 1:
        args += ["-V", f"next={MODS[i+1][2]}", "-V", f"nextfile={MODS[i+1][1]}"]
    args.insert(-2, "--no-highlight")
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode:
        print(key, r.stderr); continue
    print("built", out, (OUT / out).stat().st_size // 1024, "KB")
