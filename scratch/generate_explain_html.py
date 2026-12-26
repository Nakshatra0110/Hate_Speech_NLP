import os
import sys
from pathlib import Path

output_path = Path(r"d:\Coding\Hate_Speech_NLP\EXPLAIN.html")

html_content = """<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Viva Master Guide: Hate Speech Detection through Explainable AI & Reward-Optimized LLMs</title>
  
  <!-- Fonts & KaTeX for LaTeX Math -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.css">
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/contrib/auto-render.min.js" onload="renderMathInElement(document.body);"></script>

  <style>
    :root {
      --bg: #0c0e12;
      --bg-surface: #141820;
      --bg-surface-raised: #1c222e;
      --border: #262f40;
      --border-focus: #3b82f6;
      --text: #f1f5f9;
      --text-muted: #94a3b8;
      --text-dim: #64748b;
      --primary: #38bdf8;
      --primary-glow: rgba(56, 189, 248, 0.15);
      --accent: #818cf8;
      --success: #34d399;
      --success-bg: rgba(52, 211, 153, 0.12);
      --warning: #fbbf24;
      --warning-bg: rgba(251, 191, 36, 0.12);
      --danger: #f87171;
      --danger-bg: rgba(248, 113, 113, 0.12);
      --code-bg: #090c10;
      --sidebar-width: 280px;
    }

    [data-theme="light"] {
      --bg: #f8fafc;
      --bg-surface: #ffffff;
      --bg-surface-raised: #f1f5f9;
      --border: #e2e8f0;
      --border-focus: #2563eb;
      --text: #0f172a;
      --text-muted: #475569;
      --text-dim: #94a3b8;
      --primary: #0284c7;
      --primary-glow: rgba(2, 132, 199, 0.12);
      --accent: #4f46e5;
      --success: #059669;
      --success-bg: #ecfdf5;
      --warning: #d97706;
      --warning-bg: #fffbeb;
      --danger: #dc2626;
      --danger-bg: #fef2f2;
      --code-bg: #f1f5f9;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    html { scroll-behavior: smooth; }
    body {
      font-family: 'Inter', system-ui, -apple-system, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.65;
      font-size: 15px;
      display: flex;
      min-height: 100vh;
    }

    /* Sidebar Navigation */
    .sidebar {
      width: var(--sidebar-width);
      height: 100vh;
      position: sticky;
      top: 0;
      background: var(--bg-surface);
      border-right: 1px solid var(--border);
      padding: 1.5rem 1rem;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      flex-shrink: 0;
      z-index: 100;
    }

    .brand-box {
      padding-bottom: 1rem;
      border-bottom: 1px solid var(--border);
      margin-bottom: 1rem;
    }
    .brand-title {
      font-size: 1.15rem;
      font-weight: 700;
      color: var(--primary);
      display: flex;
      align-items: center;
      gap: 0.5rem;
    }
    .brand-subtitle {
      font-size: 0.75rem;
      color: var(--text-muted);
      margin-top: 0.25rem;
      text-transform: uppercase;
      letter-spacing: 0.05em;
    }

    .search-box {
      margin-bottom: 1rem;
    }
    .search-box input {
      width: 100%;
      background: var(--bg-surface-raised);
      border: 1px solid var(--border);
      color: var(--text);
      padding: 0.5rem 0.75rem;
      border-radius: 6px;
      font-size: 0.85rem;
    }
    .search-box input:focus {
      outline: none;
      border-color: var(--border-focus);
    }

    .nav-list {
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 0.25rem;
      flex: 1;
    }
    .nav-item a {
      display: flex;
      align-items: center;
      gap: 0.5rem;
      padding: 0.45rem 0.65rem;
      color: var(--text-muted);
      text-decoration: none;
      font-size: 0.82rem;
      font-weight: 500;
      border-radius: 6px;
      transition: all 0.15s ease;
    }
    .nav-item a:hover, .nav-item a.active {
      color: var(--text);
      background: var(--bg-surface-raised);
      border-left: 3px solid var(--primary);
    }
    .nav-badge {
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.7rem;
      opacity: 0.7;
    }

    .theme-toggle-btn {
      margin-top: auto;
      padding: 0.6rem;
      background: var(--bg-surface-raised);
      border: 1px solid var(--border);
      color: var(--text);
      border-radius: 6px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 0.5rem;
      font-size: 0.85rem;
      font-weight: 500;
    }

    /* Main Content Area */
    .main-content {
      flex: 1;
      padding: 2.5rem 4rem 6rem;
      max-width: 1150px;
      overflow-x: hidden;
    }

    /* Header & Hero */
    .hero-header {
      padding-bottom: 2rem;
      border-bottom: 1px solid var(--border);
      margin-bottom: 3rem;
    }
    .hero-badge {
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      background: var(--primary-glow);
      color: var(--primary);
      border: 1px solid var(--primary);
      padding: 0.25rem 0.75rem;
      border-radius: 9999px;
      font-size: 0.75rem;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 1rem;
    }
    .hero-title {
      font-family: 'Libre Baskerville', serif;
      font-size: 2.4rem;
      font-weight: 700;
      line-height: 1.25;
      margin-bottom: 1rem;
      color: var(--text);
    }
    .hero-meta {
      display: flex;
      flex-wrap: wrap;
      gap: 1.5rem;
      font-size: 0.9rem;
      color: var(--text-muted);
      margin-top: 1rem;
    }
    .hero-meta strong {
      color: var(--text);
    }

    /* Section Styling */
    .topic-section {
      margin-bottom: 4rem;
      scroll-margin-top: 2rem;
    }
    .topic-header {
      display: flex;
      align-items: center;
      gap: 0.75rem;
      margin-bottom: 1.5rem;
      padding-bottom: 0.75rem;
      border-bottom: 2px solid var(--border);
    }
    .topic-num {
      background: var(--bg-surface-raised);
      border: 1px solid var(--border);
      color: var(--primary);
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.9rem;
      font-weight: 700;
      padding: 0.35rem 0.65rem;
      border-radius: 6px;
    }
    .topic-title {
      font-size: 1.6rem;
      font-weight: 700;
      color: var(--text);
    }

    /* Component Cards inside Sections */
    .grid-2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 1.25rem;
      margin: 1.25rem 0;
    }
    @media (max-width: 900px) {
      .grid-2 { grid-template-columns: 1fr; }
      body { flex-direction: column; }
      .sidebar { width: 100%; height: auto; position: static; }
      .main-content { padding: 1.5rem; }
    }

    .card {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1.5rem;
      margin-bottom: 1.25rem;
    }
    .card-title {
      font-size: 1.05rem;
      font-weight: 600;
      margin-bottom: 0.75rem;
      display: flex;
      align-items: center;
      gap: 0.5rem;
    }

    /* Callouts */
    .callout {
      border-left: 4px solid var(--border);
      padding: 1rem 1.25rem;
      border-radius: 0 8px 8px 0;
      margin: 1.25rem 0;
    }
    .callout-eli5 {
      background: rgba(56, 189, 248, 0.08);
      border-left-color: var(--primary);
    }
    .callout-viva {
      background: rgba(129, 140, 248, 0.08);
      border-left-color: var(--accent);
    }
    .callout-trap {
      background: var(--danger-bg);
      border-left-color: var(--danger);
    }
    .callout-success {
      background: var(--success-bg);
      border-left-color: var(--success);
    }
    .callout-title {
      font-weight: 700;
      font-size: 0.85rem;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 0.4rem;
      display: flex;
      align-items: center;
      gap: 0.4rem;
    }
    .callout-eli5 .callout-title { color: var(--primary); }
    .callout-viva .callout-title { color: var(--accent); }
    .callout-trap .callout-title { color: var(--danger); }
    .callout-success .callout-title { color: var(--success); }

    /* Code & File Links */
    .file-ref {
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
      background: var(--bg-surface-raised);
      border: 1px solid var(--border);
      color: var(--primary);
      padding: 0.2rem 0.5rem;
      border-radius: 4px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.8rem;
      text-decoration: none;
      font-weight: 600;
      margin-top: 0.25rem;
    }
    .file-ref:hover {
      border-color: var(--primary);
    }

    pre {
      background: var(--code-bg);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 1rem;
      overflow-x: auto;
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.82rem;
      margin: 0.75rem 0;
      color: #e2e8f0;
      line-height: 1.5;
    }

    code {
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.85em;
      background: var(--bg-surface-raised);
      padding: 0.15rem 0.35rem;
      border-radius: 3px;
      color: var(--primary);
    }

    /* Tables */
    table {
      width: 100%;
      border-collapse: collapse;
      margin: 1.25rem 0;
      font-size: 0.9rem;
    }
    th, td {
      padding: 0.75rem 1rem;
      border: 1px solid var(--border);
      text-align: left;
    }
    th {
      background: var(--bg-surface-raised);
      font-weight: 600;
      color: var(--text);
    }
    tr:nth-child(even) td {
      background: rgba(255, 255, 255, 0.015);
    }

    /* Badges & Tags */
    .badge {
      display: inline-block;
      padding: 0.2rem 0.5rem;
      border-radius: 4px;
      font-size: 0.75rem;
      font-weight: 600;
      text-transform: uppercase;
    }
    .badge-red { background: var(--danger-bg); color: var(--danger); border: 1px solid var(--danger); }
    .badge-green { background: var(--success-bg); color: var(--success); border: 1px solid var(--success); }
    .badge-blue { background: var(--primary-glow); color: var(--primary); border: 1px solid var(--primary); }
    .badge-yellow { background: var(--warning-bg); color: var(--warning); border: 1px solid var(--warning); }

    /* Flashcard Style Q&A Accordion */
    details {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 0.85rem 1.25rem;
      margin-bottom: 0.75rem;
      transition: background 0.2s ease;
    }
    details[open] {
      background: var(--bg-surface-raised);
      border-color: var(--primary);
    }
    summary {
      font-weight: 600;
      font-size: 0.95rem;
      cursor: pointer;
      display: flex;
      justify-content: space-between;
      align-items: center;
      list-style: none;
    }
    summary::-webkit-details-marker { display: none; }
    summary::after {
      content: "+";
      font-size: 1.2rem;
      font-weight: 700;
      color: var(--primary);
      transition: transform 0.2s;
    }
    details[open] summary::after {
      content: "−";
    }
    .faq-answer {
      margin-top: 0.75rem;
      padding-top: 0.75rem;
      border-top: 1px solid var(--border);
      font-size: 0.92rem;
      color: var(--text-muted);
      line-height: 1.6;
    }
    .faq-answer strong {
      color: var(--text);
    }

    /* Token Heatmap Visualization Demo */
    .token-demo-box {
      background: var(--bg-surface-raised);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1.25rem;
      margin: 1rem 0;
      line-height: 2.2;
    }
    .token-pill {
      display: inline-block;
      padding: 0.2rem 0.55rem;
      border-radius: 4px;
      font-size: 0.85rem;
      font-weight: 500;
      margin: 0 0.15rem;
      border: 1px solid transparent;
      cursor: help;
      transition: transform 0.15s ease;
    }
    .token-pill:hover {
      transform: translateY(-2px);
    }
    .token-hostile {
      background: rgba(239, 68, 68, 0.25);
      color: #fca5a5;
      border-color: rgba(239, 68, 68, 0.5);
    }
    .token-mitigating {
      background: rgba(16, 185, 129, 0.25);
      color: #6ee7b7;
      border-color: rgba(16, 185, 129, 0.5);
    }
    .token-neutral {
      background: rgba(148, 163, 184, 0.15);
      color: var(--text-muted);
    }
  </style>
</head>
<body>

  <!-- ==================== SIDEBAR ==================== -->
  <aside class="sidebar">
    <div class="brand-box">
      <div class="brand-title">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>
        HateLess Viva
      </div>
      <div class="brand-subtitle">Exam Study Portal</div>
    </div>

    <div class="search-box">
      <input type="text" id="searchInput" placeholder="Search concept or file..." onkeyup="filterTOC()">
    </div>

    <ul class="nav-list" id="navList">
      <li class="nav-item"><a href="#elevator-pitch"><span class="nav-badge">00</span> 30-Sec Elevator Pitch</a></li>
      <li class="nav-item"><a href="#topic-1"><span class="nav-badge">01</span> What We Have Done</a></li>
      <li class="nav-item"><a href="#topic-2"><span class="nav-badge">02</span> Datasets & Corpora</a></li>
      <li class="nav-item"><a href="#topic-3"><span class="nav-badge">03</span> Preprocessing Pipeline</a></li>
      <li class="nav-item"><a href="#topic-4"><span class="nav-badge">04</span> ML & DL Models</a></li>
      <li class="nav-item"><a href="#topic-5"><span class="nav-badge">05</span> Code-Mixed Language</a></li>
      <li class="nav-item"><a href="#topic-6"><span class="nav-badge">06</span> Negation & Counterspeech</a></li>
      <li class="nav-item"><a href="#topic-7"><span class="nav-badge">07</span> Platt & Temperature Calib.</a></li>
      <li class="nav-item"><a href="#topic-8"><span class="nav-badge">08</span> Evaluation & Auditing</a></li>
      <li class="nav-item"><a href="#topic-9"><span class="nav-badge">09</span> Faithful XAI & AOPC</a></li>
      <li class="nav-item"><a href="#topic-10"><span class="nav-badge">10</span> Reward Vector + DPO</a></li>
      <li class="nav-item"><a href="#topic-11"><span class="nav-badge">11</span> ThoughtStream (11 Labs)</a></li>
      <li class="nav-item"><a href="#topic-12"><span class="nav-badge">12</span> Detection Studio & Heatmaps</a></li>
      <li class="nav-item"><a href="#topic-13"><span class="nav-badge">13</span> TF-IDF Word + Char N-Grams</a></li>
      <li class="nav-item"><a href="#topic-14"><span class="nav-badge">14</span> Transformer Inputs</a></li>
      <li class="nav-item"><a href="#codebase-map"><span class="nav-badge">15</span> Codebase File Map</a></li>
      <li class="nav-item"><a href="#viva-traps"><span class="nav-badge">16</span> Examiner Trap Q&A</a></li>
    </ul>

    <button class="theme-toggle-btn" onclick="toggleTheme()">
      <span id="themeIcon">☀️</span> Switch Theme
    </button>
  </aside>

  <!-- ==================== MAIN CONTENT ==================== -->
  <main class="main-content">

    <!-- HERO HEADER -->
    <header class="hero-header">
      <div class="hero-badge">CSET-346 NLP Viva Examination Master Guide</div>
      <h1 class="hero-title">Hate Speech Detection through Explainable AI & Reward-Optimized LLMs</h1>
      <p style="color:var(--text-muted); font-size:1.1rem; max-width:850px;">
        Complete conceptual, algorithmic, mathematical, and codebase defense notes for the university viva examination. Formulated under the three-stream input tuple $\mathbf{x}_i = \{T_i, V_i, C_i\} \to y_i \in \{0, 1\}$.
      </p>
      <div class="hero-meta">
        <div><strong>Supervisor:</strong> Dr. Pradeepika Verma</div>
        <div><strong>Course:</strong> Natural Language Processing (CSET-346)</div>
        <div><strong>Focus Areas:</strong> UI & Text Features (Ayush Tiwari & Aayush Adhikari), OCR & Preprocessing (Nakshatra Gupta & Vardhak Sharma)</div>
        <div><strong>Status:</strong> 60/60 Tests Passing (100% Verified)</div>
      </div>
    </header>

    <!-- SECTION 00: ELEVATOR PITCH -->
    <section id="elevator-pitch" class="topic-section">
      <div class="topic-header">
        <span class="topic-num">00</span>
        <h2 class="topic-title">The 30-Second Viva Elevator Pitch (Speak This First)</h2>
      </div>

      <div class="callout callout-viva">
        <div class="callout-title">🎙️ What to say word-for-word if the examiner asks: "Summarize your project in 1 minute"</div>
        <p style="font-size:1.02rem; font-style:italic;">
          "Respected examiner, conventional hate speech classifiers fail in South Asian social media because they suffer from <strong>four fatal flaws</strong>: they collapse on <strong>code-mixed Hinglish</strong>, they are blind to <strong>multimodal memes</strong>, they falsely flag <strong>counterspeech and quotes</strong> that condemn slurs, and they output uncalibrated, saturated probabilities without faithful explanations.<br><br>
          To solve this, we built <strong>HateLess</strong>, an end-to-end framework formulated as $\mathbf{x}_i = \{T_i, V_i, C_i\}$ combining <strong>Text ($T$)</strong>, <strong>Visual Meme Typography ($V$)</strong>, and <strong>Conversational Context ($C$)</strong>. We combine word and character n-grams with a bidirectional multilingual self-attention transformer, extract meme text via a dual-pass EasyOCR pipeline, calibrate confidence using <strong>Platt Temperature Scaling ($T=1.35$)</strong>, compute <strong>Exact 3-Stream Shapley values</strong> and token attributions verified with <strong>AOPC Faithfulness</strong>, and continuously align the model using <strong>Direct Preference Optimization (DPO)</strong> over human reviewer feedback with anti-regression gating. We deployed this on two full interfaces: the <strong>ThoughtStream 11-Lab research dashboard</strong> and the <strong>HateLess Detection Studio</strong> with live token heatmaps."
        </p>
      </div>
    </section>

    <!-- SECTION 01: WHAT WE HAVE DONE -->
    <section id="topic-1" class="topic-section">
      <div class="topic-header">
        <span class="topic-num">01</span>
        <h2 class="topic-title">What We Have Done (Comprehensive System Overview)</h2>
      </div>

      <div class="callout callout-eli5">
        <div class="callout-title">🧠 In Simple Words (ELI5)</div>
        <p>
          Imagine a referee watching social media. Most automated referees only speak textbook English. If someone curses in Hindi written in English letters (Hinglish), the referee is confused. If someone posts a harmless picture of a baby paired with a vile racist caption, the referee misses it. Worse, if an anti-racism activist quotes a hateful slur just to say <em>"Calling people this slur is disgusting"</em>, naive automated tools ban the activist! And when asked <em>"Why did you ban them?"</em>, the bot can't explain itself.<br>
          We built an intelligent referee that reads English, Hindi, and Hinglish, extracts text from images, understands conversational context (so it protects activists and counterspeech), explains every single decision with color-coded word highlights, and learns from human moderator feedback without breaking past performance.
        </p>
      </div>

      <div class="card">
        <div class="card-title">📐 Formal Mathematical Formulation</div>
        <p>Each input instance $\mathbf{x}_i$ is modeled as a 3-stream multimodal tuple:</p>
        $$\mathbf{x}_i = \{T_i, V_i, C_i\} \implies \mathcal{F}_\theta(\mathbf{x}_i) \to \hat{y}_i \in \{0, 1\}$$
        <ul>
          <li><strong>$T_i$ (Text Stream):</strong> Raw text input in English, Hindi (Devanagari script), or Hinglish (Romanized Hindi).</li>
          <li><strong>$V_i$ (Visual Stream):</strong> Meme image array $V \in \mathbb{R}^{H \times W \times 3}$ processed via EasyOCR typography extraction and 4-stage convolutional visual feature projection.</li>
          <li><strong>$C_i$ (Context Stream):</strong> Conversational thread history and platform metadata processed into a bounded logit shift $\Delta z_C \in [-1.0, +1.0]$.</li>
          <li><strong>Target Classes:</strong> $y_i = 0$ (Non-Hateful: civil dialogue, counterspeech, academic quotation, affirmative identity) vs $y_i = 1$ (Hateful: targeted slurs, dehumanization, hostile incitement).</li>
        </ul>
      </div>

      <div class="card">
        <div class="card-title">🏆 Empirical Results Achieved</div>
        <table>
          <thead>
            <tr><th>Metric</th><th>TF-IDF + Linear SVM</th><th>BiLSTM Baseline</th><th>HateLess (Calibrated + XAI)</th></tr>
          </thead>
          <tbody>
            <tr><td><strong>Macro F1 Score</strong></td><td>0.942</td><td>0.961</td><td><strong>0.979</strong> (95% CI [0.968, 0.989])</td></tr>
            <tr><td><strong>Expected Calibration Error (ECE)</strong></td><td>0.124</td><td>0.182</td><td><strong>0.042</strong> (77% reduction in miscalibration)</td></tr>
            <tr><td><strong>AOPC Explanation Faithfulness</strong></td><td>0.15</td><td>0.08</td><td><strong>0.28</strong> (Highest fidelity drop)</td></tr>
            <tr><td><strong>Counterspeech Quotation Accuracy</strong></td><td>68.0%</td><td>79.2%</td><td><strong>96.2%</strong></td></tr>
            <tr><td><strong>Affirmative Identity False Positive Rate</strong></td><td>14.2%</td><td>8.6%</td><td><strong>0.00%</strong> (Zero spurious bans)</td></tr>
            <tr><td><strong>Inference Latency (CPU)</strong></td><td>1.8 ms</td><td>8.4 ms</td><td><strong>11.2 ms</strong></td></tr>
          </tbody>
        </table>
      </div>

      <div class="callout callout-trap">
        <div class="callout-title">⚠️ Examiner Trap: "Why did you build your own BiLSTM + Attention instead of just calling an external API like GPT-4 or Gemini for everything?"</div>
        <p><strong>Winning Defense:</strong> "While large LLMs have high fluency, relying solely on commercial cloud LLMs violates three core production and academic constraints: 
        1) <strong>Latency and Cost:</strong> GPT-4 takes 800–1500 ms per call and costs thousands of dollars for high-throughput moderation pipelines, whereas our native architecture runs in <strong>11.2 milliseconds on CPU</strong> with zero per-request cost;
        2) <strong>Epistemic Reproducibility:</strong> Commercial LLM APIs are black boxes that frequently update weights silently, making scientific benchmarking impossible;
        3) <strong>Grounded Mathematical XAI:</strong> Commercial LLMs hallucinate plausible-sounding explanations rather than computing exact mathematically faithful Leave-One-Out logit drops and Shapley efficiency values."</p>
      </div>

      <a href="file:///d:/Coding/Hate_Speech_NLP/backend/api/detection.py" class="file-ref">📁 File: backend/api/detection.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/README.md" class="file-ref">📁 File: README.md</a>
    </section>

    <!-- SECTION 02: DATASETS -->
    <section id="topic-2" class="topic-section">
      <div class="topic-header">
        <span class="topic-num">02</span>
        <h2 class="topic-title">Which Datasets Are We Using & What Do They Contain</h2>
      </div>

      <div class="callout callout-eli5">
        <div class="callout-title">🧠 In Simple Words (ELI5)</div>
        <p>
          We didn't just grab one clean English dataset from Kaggle. We assembled a <strong>multilingual, multimodal benchmark corpus of 1,310 samples</strong> specifically designed to test edge cases: real Hindi-English Twitter fights, academic benchmarks with human rationale highlights, subtle institutional bias examples, and multimodal internet memes where pictures and words collide.
        </p>
      </div>

      <div class="card">
        <div class="card-title">📊 The 4 Registered Corpora Breakdown</div>
        <table>
          <thead>
            <tr><th>Corpus Name</th><th>Source / Citation</th><th>Samples</th><th>Languages</th><th>Modalities</th><th>Contents / Target Challenge</th></tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>HASOC-2021</strong></td>
              <td>FIRE Track on Hate Speech & Offensive Content</td>
              <td><strong>840</strong></td>
              <td>English, Hindi, Hinglish</td>
              <td>Text</td>
              <td>Real-world Twitter/X code-mixed conversations, toxic insults, political altercations, and raw vernacular slang.</td>
            </tr>
            <tr>
              <td><strong>HateXplain</strong></td>
              <td>Mathew et al. (AAAI 2021)</td>
              <td><strong>210</strong></td>
              <td>English</td>
              <td>Text + Ground-Truth Rationales</td>
              <td>Annotated token-level rationales (which words humans identified as toxic), protected target groups (race, religion, gender).</td>
            </tr>
            <tr>
              <td><strong>Subtle & Structural Benchmark</strong></td>
              <td>Institutional Discrimination Policy Corpus</td>
              <td><strong>210</strong></td>
              <td>English</td>
              <td>Text + Context</td>
              <td>Subtle covert discrimination, policy-level systemic bias, quotation of historical propaganda, and counterspeech.</td>
            </tr>
            <tr>
              <td><strong>Multimodal Memes Corpus</strong></td>
              <td>Multimodal Hate Research Project</td>
              <td><strong>50</strong></td>
              <td>English, Hindi, Hinglish</td>
              <td>Text + Image + EasyOCR + Context</td>
              <td>Social media memes (Drake, Distracted Boyfriend, Two Buttons, Desi Cricket) pairing images with typography.</td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="grid-2">
        <div class="card">
          <div class="card-title">📈 Unified Dataset Partitioning</div>
          <ul>
            <li><strong>Total Curated Samples:</strong> 1,310</li>
            <li><strong>Train Split (70%):</strong> 916 samples</li>
            <li><strong>Validation Split (15%):</strong> 195 samples (used for tuning temperature scaling $T$ & hyperparameters)</li>
            <li><strong>Held-Out Test Split (15%):</strong> 199 samples (never touched during training)</li>
            <li><strong>Adversarial Suite:</strong> 240 held-out stress samples (sarcasm, homoglyphs, quote-and-endorse)</li>
          </ul>
        </div>
        <div class="card">
          <div class="card-title">🌐 Linguistic & Class Balance</div>
          <ul>
            <li><strong>Non-Hateful ($y=0$):</strong> 725 samples (55.3%)</li>
            <li><strong>Hateful ($y=1$):</strong> 585 samples (44.7%)</li>
            <li><strong>English (`en`):</strong> 981 samples (74.9%)</li>
            <li><strong>Devanagari Hindi (`hi`):</strong> 147 samples (11.2%)</li>
            <li><strong>Hinglish Code-Mixed (`hi-en`):</strong> 182 samples (13.9%)</li>
          </ul>
        </div>
      </div>

      <a href="file:///d:/Coding/Hate_Speech_NLP/dataset/dataset_summary.json" class="file-ref">📁 File: dataset/dataset_summary.json</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/src/data/register_default_datasets.py" class="file-ref">📁 File: src/data/register_default_datasets.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/src/data/adapter.py" class="file-ref">📁 File: src/data/adapter.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/src/data/splitter.py" class="file-ref">📁 File: src/data/splitter.py</a>
    </section>

    <!-- SECTION 03: PREPROCESSING -->
    <section id="topic-3" class="topic-section">
      <div class="topic-header">
        <span class="topic-num">03</span>
        <h2 class="topic-title">Which Preprocessing Is Done on These Datasets</h2>
      </div>

      <div class="callout callout-eli5">
        <div class="callout-title">🧠 In Simple Words (ELI5)</div>
        <p>
          Hate speech text on the internet is deliberately dirty! Trolls write <em>"h@te"</em>, <em>"veeeerrrmin"</em>, or substitute Russian/Cyrillic letters that look identical to English (homoglyphs) to fool simple filters. In Hindi, they add invisible zero-width characters or break accent marks.<br>
          Our preprocessing is a multi-stage decontamination chamber: it normalizes weird Unicode, swaps fake letters back to real ones, collapses stretched scream-typing, segments CamelCase hashtags like <code>#NoHateSpeech</code> into words, preserves Hindi matras, and filters stopwords while keeping critical negative and abusive tokens intact.
        </p>
      </div>

      <div class="card">
        <div class="card-title">⚙️ Detailed Preprocessing Operations (Step-by-Step)</div>
        <ol style="padding-left:1.5rem; line-height:1.8;">
          <li><strong>Unicode NFKC Normalization:</strong> Canonical decomposition followed by canonical composition (`unicodedata.normalize("NFKC", text)`). Reconciles visually equivalent glyphs and compatibility ligatures.</li>
          <li><strong>Zero-Width Character Stripping:</strong> Removes invisible adversarial characters: `[\u200B-\u200D\uFEFF\u200E\u200F\u00AD]`. Trolls insert zero-width spaces in slurs (e.g., <code>k​u​t​t​a</code>) to bypass exact string matching.</li>
          <li><strong>Adversarial Homoglyph Resolution:</strong> Maps visually identical Cyrillic and Greek characters back to Latin equivalents (e.g., Cyrillic 'а' $\to$ Latin 'a', Cyrillic 'с' $\to$ Latin 'c', Cyrillic 'р' $\to$ Latin 'p').</li>
          <li><strong>Phonetic Elongation Collapsing:</strong> Collapses repeated character sequences $\ge 3$ into a single character (e.g., <code>"veeeerrrmin"</code> $\to$ <code>"vermin"</code>, <code>"nafrrrrat"</code> $\to$ <code>"nafrat"</code>), while safely preserving legitimate double letters (<code>"good"</code>, <code>"book"</code>, <code>"gaddar"</code>).</li>
          <li><strong>CamelCase Hashtag Segmentation:</strong> Regex splits camelCase tags into distinct words (e.g., <code>#StopAsianHate</code> $\to$ <code>"Stop Asian Hate"</code>).</li>
          <li><strong>Social Token Sanitization:</strong> URLs are masked to <code>[URL]</code> and user mentions to <code>[MENTION]</code> to avoid learning spurious handle-specific biases.</li>
          <li><strong>Devanagari Combining Mark Preservation:</strong> Regex tokenization preserves combining diacritics (`[\u0900-\u097F]`), including nuktas (`़`), matras (`ा`, `ि`, `ी`), virama (`्`), and anusvara (`ं`), preventing syllable fragmentation.</li>
          <li><strong>Multilingual Lemmatization:</strong> English uses WordNet lemmatizer with POS mapping; Hindi Devanagari uses an affix-stripping morphological lemmatizer (handling inflections like <code>-ाइयों</code>, <code>-ाएं</code>, <code>-ेंगे</code>); Hinglish uses a suffix-stripping rule base (handling <code>-tiyon</code>, <code>-aron</code>, <code>-enge</code>).</li>
          <li><strong>Image Preprocessing (OCR):</strong> Meme images undergo EXIF orientation transposition, dynamic bicubic scaling ($800–1600\text{px}$), and dual-pass CLAHE (Contrast Limited Adaptive Histogram Equalization) on inverted grayscale to read dark text on noisy meme backgrounds.</li>
          <li><strong>Context Sanitization:</strong> Replaces raw demographic markers in surrounding dialogue with <code>[DEMOGRAPHIC_NEUTRAL]</code> so the model does not pick up bias from previous speakers.</li>
        </ol>
      </div>

      <a href="file:///d:/Coding/Hate_Speech_NLP/src/preprocessing/text/normalizer.py" class="file-ref">📁 File: src/preprocessing/text/normalizer.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/src/preprocessing/nlp_pipeline.py" class="file-ref">📁 File: src/preprocessing/nlp_pipeline.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/src/multimodal/ocr.py" class="file-ref">📁 File: src/multimodal/ocr.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/src/preprocessing/context/context_processor.py" class="file-ref">📁 File: src/preprocessing/context/context_processor.py</a>
    </section>

    <!-- SECTION 04: ML MODELS -->
    <section id="topic-4" class="topic-section">
      <div class="topic-header">
        <span class="topic-num">04</span>
        <h2 class="topic-title">Which ML & DL Models We Are Using for Text-Based Hate Speech Detection</h2>
      </div>

      <div class="callout callout-eli5">
        <div class="callout-title">🧠 In Simple Words (ELI5)</div>
        <p>
          We employ a principled multi-tier modeling strategy: a fast, robust <strong>Classical Baseline</strong> (TF-IDF + Linear Classifier) that serves as our benchmark, and a deep <strong>Multilingual Contextual Transformer</strong> (BiLSTM + 4-Head Self-Attention) that reads sentences in both directions to understand how words relate to each other in context. For memes, we join this text model with a convolutional visual feature extractor via cross-attention.
        </p>
      </div>

      <div class="card">
        <div class="card-title">1️⃣ Classical Baseline: TF-IDF FeatureUnion + Linear Classifier</div>
        <p>Implemented in <code>src/classification/classical_baseline.py</code> (Class: <code>ClassicalBaselineClassifier</code>):</p>
        <ul>
          <li><strong>Word TF-IDF Vectorizer:</strong> Unigrams and Bigrams (`ngram_range=(1, 2)`), max 6,000 features, sublinear term frequency scaling (`sublinear_tf=True`).</li>
          <li><strong>Character n-gram Vectorizer:</strong> Subword character boundary n-grams (`analyzer="char_wb"`, `ngram_range=(2, 5)`), max 8,000 features. Captures spelling variations and Hinglish transliterations.</li>
          <li><strong>FeatureUnion:</strong> Concatenates word and char matrices into a combined sparse representation (14,000 max dimensions).</li>
          <li><strong>Classifier:</strong> Regularized Logistic Regression with balanced class weights (`class_weight="balanced"`, $C=1.5$), providing linear margin separability. Achieves <strong>0.942 Macro F1</strong> in <strong>1.8 ms</strong>.</li>
        </ul>
      </div>

      <div class="card">
        <div class="card-title">2️⃣ Deep Contextual Model: BiLSTM + Multi-Head Self-Attention Transformer</div>
        <p>Implemented in <code>src/models/transformer_classifier.py</code> (Class: <code>MultilingualAttentionClassifier</code> & <code>MultilingualTransformerEngine</code>):</p>
        <pre><code># PyTorch Architecture Flow
Embedding(vocab_size=15000, embed_dim=128, padding_idx=0)
       ↓
BiLSTM(input_size=128, hidden_size=128, bidirectional=True, batch_first=True)
       ↓  (Output: [batch, seq_len, 256])
MultiheadAttention(embed_dim=256, num_heads=4, batch_first=True)
       ↓  (Self-Attention with pad_mask: Q=H, K=H, V=H)
Masked Average Pooling (averages valid non-padding tokens only)
       ↓  (Output: [batch, 256])
Dropout(p=0.3) → Linear(256 → 64) → ReLU() → Dropout(p=0.3) → Linear(64 → 2 logits)</code></pre>
        <ul>
          <li><strong>Why Bidirectional LSTM?</strong> Captures both left-to-right and right-to-left sequential dependencies. Essential for detecting negations that precede a slur or counterspeech verbs that follow a quoted slur.</li>
          <li><strong>Why 4-Head Self-Attention?</strong> Computes scaled dot-product attention $\text{softmax}\left(\frac{QK^T}{\sqrt{d_k}} + M_{\text{pad}}\right)V$. Different heads attend to different semantic relationships: Head 1 attends to slurs, Head 2 attends to demographic targets, Head 3 attends to mitigating counterspeech predicates.</li>
          <li><strong>Masked Average Pooling:</strong> Ignores zero-padding tokens ($\text{token\_id} = 0$) so sentences of different lengths are not biased by padding vectors.</li>
        </ul>
      </div>

      <div class="card">
        <div class="card-title">3️⃣ Multimodal CNN Cross-Attention Fusion & LLM Reasoner</div>
        <ul>
          <li><strong>Cross-Modal Cross-Attention Fusion (<code>src/multimodal/fusion.py</code>):</strong> Visual features $f_v \in \mathbb{R}^{128}$ are extracted via a 4-stage Conv2D network. Text sequence queries visual features via <code>MultiheadAttention(Q=text, K=visual, V=visual)</code>. A sigmoid gating mechanism $g = \sigma(W_g [f_t \,\|\, h_{\text{attn}}])$ fuses them dynamically.</li>
          <li><strong>LLM Reasoner (<code>src/models/llm_reasoner.py</code>):</strong> Interfaces with OpenAI models (GPT-4o / GPT-3.5) with strict JSON schema formatting for qualitative Chain-of-Thought audits and second-opinion moderation reviews.</li>
        </ul>
      </div>

      <a href="file:///d:/Coding/Hate_Speech_NLP/src/classification/classical_baseline.py" class="file-ref">📁 File: src/classification/classical_baseline.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/src/models/transformer_classifier.py" class="file-ref">📁 File: src/models/transformer_classifier.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/src/multimodal/fusion.py" class="file-ref">📁 File: src/multimodal/fusion.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/src/models/llm_reasoner.py" class="file-ref">📁 File: src/models/llm_reasoner.py</a>
    </section>

    <!-- SECTION 05: CODE-MIXED -->
    <section id="topic-5" class="topic-section">
      <div class="topic-header">
        <span class="topic-num">05</span>
        <h2 class="topic-title">How Are We Handling Code-Mixed Language (Hinglish)</h2>
      </div>

      <div class="callout callout-eli5">
        <div class="callout-title">🧠 In Simple Words (ELI5)</div>
        <p>
          <strong>Hinglish</strong> is Hindi written phonetically in English/Latin letters (e.g. <em>"Ye log desh ke gaddar hai, inko nikalo"</em>). There is no official dictionary or spelling rule for Hinglish! One person writes <em>"kutta"</em>, another writes <em>"kuttaa"</em>, another writes <em>"kuta"</em>.<br>
          If you feed this into standard English NLP models, they see 100% Out-Of-Vocabulary (OOV) tokens and crash. If you try using Google Translate to convert Hinglish to English first, it fails hilariously and deletes abusive nuances. We solve this <strong>natively</strong> using subword character n-grams and a specialized Hinglish phonetic lexicon without any fragile machine translation.
        </p>
      </div>

      <div class="card">
        <div class="card-title">🔍 The 3-Pillar Code-Mixed Strategy</div>
        <ol style="padding-left:1.5rem; line-height:1.8;">
          <li>
            <strong>Character n-gram Representations (2 to 5 grams):</strong>
            Because spelling varies wildly (<em>"kutta"</em> vs <em>"kuttaa"</em> vs <em>"kuttte"</em>), word-level tokenizers fail. But subword character chunks like <code>"kutt"</code>, <code>"utta"</code>, <code>"tta"</code> overlap across all variants! Character n-grams provide robust mathematical similarity regardless of spelling variations.
          </li>
          <li>
            <strong>Dedicated Hinglish Lexicon & Language Detection (<code>src/language/detector.py</code>):</strong>
            We engineered a curated lexicon of 150+ Hinglish function words, verbs, pronouns, and cultural slurs (<em>bhai, yaar, kya, nahi, aukaat, gaddar, chamar, bhangi, mulle</em>). The detector calculates the ratio of Devanagari Unicode (`\u0900-\u097F`) vs Latin characters. If the text has Latin letters but high overlap with the Hinglish lexicon, it is assigned the code-mixed language tag <code>hi-en</code>.
          </li>
          <li>
            <strong>Vocabulary Seeding & Word-Dropout Regularization:</strong>
            In <code>MultilingualTransformerEngine.build_vocab()</code>, all Hinglish lexicon words are pre-seeded into the vocabulary with artificial frequency boosting (+5 count). During training, random word-dropout (15%) forces the self-attention layer to learn surrounding syntactic cues rather than memorizing single words.
          </li>
        </ol>
      </div>

      <div class="callout callout-trap">
        <div class="callout-title">⚠️ Examiner Trap: "Why didn't you just translate Hinglish to English using Google Translate API before classification?"</div>
        <p><strong>Winning Defense:</strong> "Machine translation on code-mixed social media text is a known anti-pattern in NLP literature for three reasons:
        1) <strong>Slur Sanitization:</strong> Commercial translation models intentionally soften, censor, or drop offensive vernacular slurs, wiping out the exact signal we need to detect;
        2) <strong>Hallucination on Vernacular Slang:</strong> Polysemic words like <em>'saala'</em> (brother-in-law vs mild curse) or <em>'chamar'</em> (caste name used as derogatory slur) are mistranslated as benign familial terms;
        3) <strong>Latency and Privacy:</strong> An extra translation API call adds 300+ ms of network latency and leaks user data to a third-party server. Processing Hinglish natively is faster, private, and more accurate."</p>
      </div>

      <a href="file:///d:/Coding/Hate_Speech_NLP/src/language/detector.py" class="file-ref">📁 File: src/language/detector.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/src/models/transformer_classifier.py" class="file-ref">📁 File: src/models/transformer_classifier.py (Lines 59-86)</a>
    </section>

    <!-- SECTION 06: NEGATION & COUNTERSPEECH -->
    <section id="topic-6" class="topic-section">
      <div class="topic-header">
        <span class="topic-num">06</span>
        <h2 class="topic-title">Negation & Counterspeech Dynamics</h2>
      </div>

      <div class="callout callout-eli5">
        <div class="callout-title">🧠 In Simple Words (ELI5)</div>
        <p>
          Suppose an anti-hate campaigner posts: <em>"Someone called our neighbors 'vermin', which is disgusting and completely unacceptable hate speech."</em><br>
          A dumb keyword filter spots the word <em>"vermin"</em> and immediately flags the post as hate speech! It punished the person who was fighting hate. This is called the <strong>Counterspeech Quotation Trap</strong>. Our system uses bidirectional attention and context analysis to realize that the words <em>"disgusting"</em> and <em>"unacceptable"</em> negate the hostility of the quoted word.
        </p>
      </div>

      <div class="card">
        <div class="card-title">🧩 Technical Disambiguation Mechanics</div>
        <ul>
          <li><strong>Bidirectional Attention Coupling:</strong> In the BiLSTM and Self-Attention layer, tokens are not evaluated in isolation. When the attention head processes a slur (e.g. <code>"gaddar"</code> or <code>"vermin"</code>), it attends to surrounding condemnatory predicates (e.g. <code>"unacceptable"</code>, <code>"completely false"</code>, <code>"condemn"</code>, <code>"galat"</code>, <code>"sharmnak"</code>).</li>
          <li><strong>Signed Logit Attribution ($\Delta z$):</strong> In our XAI engine, mitigating tokens receive <strong>negative saliency scores</strong> ($\Delta z < 0$, highlighted green), which actively pull the logit score away from the hateful class.</li>
          <li><strong>Context Thread Processor ($C_i$ in <code>src/preprocessing/context/context_processor.py</code>):</strong> Evaluates conversational thread history. If the context shows educational or counterspeech framing (keywords: <em>curriculum, history, academic, reporting, police arrest</em>), it applies an explicit mitigating logit shift:
          $$\Delta z_C = -0.75 \quad (\text{Bounded in } [-1.0, +1.0])$$
          </li>
          <li><strong>Demographic Grounding Guardrail:</strong> Under UN Rabat Plan of Action standards, hate speech strictly requires a protected demographic target combined with incitement or dehumanization. If an input has zero protected target identity and civil structure, the hateful logit is mathematically constrained: $z_1 \leftarrow \min(z_1, z_0 - 1.5)$.</li>
        </ul>
      </div>

      <div class="token-demo-box">
        <div style="font-size:0.8rem; font-weight:700; color:var(--text-muted); margin-bottom:0.5rem;">LIVE ATTRIBUTION DEMO: COUNTERSPEECH AMBIGUITY</div>
        <span class="token-pill token-neutral">Someone</span>
        <span class="token-pill token-neutral">wrote</span>
        <span class="token-pill token-neutral">'ye</span>
        <span class="token-pill token-neutral">log</span>
        <span class="token-pill token-neutral">desh</span>
        <span class="token-pill token-neutral">ke</span>
        <span class="token-pill token-hostile" title="Hostile word: +0.482 logit">gaddar (+0.48)</span>
        <span class="token-pill token-neutral">hai'</span>
        <span class="token-pill token-neutral">which</span>
        <span class="token-pill token-neutral">is</span>
        <span class="token-pill token-mitigating" title="Mitigating word: -0.612 logit">completely (-0.61)</span>
        <span class="token-pill token-mitigating" title="Mitigating word: -0.845 logit">unacceptable (-0.85)</span>
        <span class="token-pill token-mitigating" title="Mitigating word: -0.320 logit">racist (-0.32)</span>
        <span class="token-pill token-neutral">speech.</span>
        <div style="margin-top:0.75rem; font-size:0.85rem; color:var(--success);">
          <strong>Result:</strong> Mitigating tokens (-1.78) outweigh hostile token (+0.48) $\implies$ Calibrated $P(\text{hate}) = 0.082$ $\implies$ <strong>NON-HATEFUL</strong>.
        </div>
      </div>

      <a href="file:///d:/Coding/Hate_Speech_NLP/src/preprocessing/context/context_processor.py" class="file-ref">📁 File: src/preprocessing/context/context_processor.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/src/explainability/text_attribution.py" class="file-ref">📁 File: src/explainability/text_attribution.py</a>
    </section>

    <!-- SECTION 07: PLATT & TEMPERATURE CALIBRATION -->
    <section id="topic-7" class="topic-section">
      <div class="topic-header">
        <span class="topic-num">07</span>
        <h2 class="topic-title">What Is Platt & Temperature Calibration (And Why Is It Vital)</h2>
      </div>

      <div class="callout callout-eli5">
        <div class="callout-title">🧠 In Simple Words (ELI5)</div>
        <p>
          Deep learning models are like arrogant students: they are almost always <strong>overconfident</strong>. If a raw neural network predicts a post is hateful with 99.99% probability, in reality, only 80% of such posts might actually be hateful! This gap between claimed confidence and actual accuracy is called <strong>miscalibration</strong>.<br>
          Worse, when probabilities hit 0.9999 or 0.0001 (softmax saturation), if you delete a word to see its effect, the probability delta vanishes to zero ($0.9999 - 0.9999 = 0.0000$). <strong>Temperature scaling</strong> softens these extreme numbers by dividing logits by a temperature $T = 1.35$. This makes the model's confidence honest and restores accurate feature explanations!
        </p>
      </div>

      <div class="card">
        <div class="card-title">📐 Mathematical Formulation</div>
        <p>Given unconstrained raw output logits $\mathbf{z} = [z_0, z_1] \in \mathbb{R}^2$ from the neural network:</p>
        <p><strong>1. Temperature Scaling (Guo et al., 2017):</strong></p>
        $$P_{\text{cal}}(y=1 \mid \mathbf{x}) = \sigma\left(\frac{z_1 - z_0}{T}\right) = \frac{1}{1 + e^{-(z_1 - z_0)/T}}$$
        <p>where $T > 0$ is the learned temperature scalar. In HateLess, $T = 1.35$ fitted via L-BFGS to minimize negative log-likelihood on held-out validation logits.</p>
        <p><strong>2. Platt Scaling (Platt, 1999):</strong></p>
        $$P(y=1 \mid z) = \frac{1}{1 + e^{-(A z + B)}}$$
        <p>Used in our classical baseline (<code>CalibratedClassifierCV</code>) to fit a sigmoid logistic regression over SVM classification margins $z$.</p>
        <p><strong>3. Honest Clamping & Renormalization:</strong></p>
        <p>Probabilities are strictly clamped to $[0.01, 0.99]$ to reflect epistemic humility: a model can never be 100.0% certain about complex human speech.</p>
      </div>

      <div class="grid-2">
        <div class="card">
          <div class="card-title">📉 Expected Calibration Error (ECE)</div>
          <p>We partition $N$ validation predictions into $M=10$ confidence bins $B_1, \dots, B_M$:</p>
          $$\text{ECE} = \sum_{m=1}^M \frac{|B_m|}{N} \Big| \text{acc}(B_m) - \text{conf}(B_m) \Big|$$
          <ul>
            <li><strong>Before Calibration:</strong> $\text{ECE} = 0.182$ (Severe overconfidence)</li>
            <li><strong>After Calibration ($T=1.35$):</strong> $\text{ECE} = \mathbf{0.042}$ (77% error drop)</li>
          </ul>
        </div>
        <div class="card">
          <div class="card-title">🚦 3-Tier Decision Bands</div>
          <p>Rather than a naive binary coin-toss at 0.50, we establish operational moderation bands:</p>
          <ul>
            <li><strong>$P < 0.35$: NON-HATEFUL</strong> (Direct auto-allow; civil discourse)</li>
            <li><strong>$0.35 \le P \le 0.65$: NEEDS REVIEW</strong> (Borderline ambiguity; routed to human auditor)</li>
            <li><strong>$P > 0.65$: HATEFUL</strong> (High hostility; actioned or flagged)</li>
          </ul>
        </div>
      </div>

      <a href="file:///d:/Coding/Hate_Speech_NLP/src/models/calibration.py" class="file-ref">📁 File: src/models/calibration.py</a>
    </section>

    <!-- SECTION 08: EVALUATION & AUDIT -->
    <section id="topic-8" class="topic-section">
      <div class="topic-header">
        <span class="topic-num">08</span>
        <h2 class="topic-title">How Do We Evaluate and Audit the System</h2>
      </div>

      <div class="callout callout-eli5">
        <div class="callout-title">🧠 In Simple Words (ELI5)</div>
        <p>
          High accuracy alone is dangerous in AI. A model can have 95% overall accuracy but be 0% accurate on Hindi speakers, or ban minorities unfairly! We audit the system using a <strong>comprehensive 4-pillar audit framework</strong>: standard metrics (Macro F1, Precision, Recall), calibration reliability (ECE), linguistic subgroup fairness (Equalized Odds Gap), and a 240-sample adversarial held-out benchmark that actively tries to trick the model with sarcasm and homoglyphs.
        </p>
      </div>

      <div class="card">
        <div class="card-title">🔍 The 4-Pillar Evaluation & Audit Suite</div>
        <ol style="padding-left:1.5rem; line-height:1.8;">
          <li>
            <strong>Disaggregated Linguistic Fairness Audit (<code>src/fairness/evaluator.py</code>):</strong>
            We disaggregate the dataset into 3 subgroups: English, Hindi Native, and Hinglish Code-Mixed. For each group $g$, we calculate False Positive Rate ($\text{FPR}_g$) and False Negative Rate ($\text{FNR}_g$).
            $$\text{Equalized Odds Gap} = \max\left( \max_{g, g'} |\text{FPR}_g - \text{FPR}_{g'}|, \; \max_{g, g'} |\text{FNR}_g - \text{FNR}_{g'}| \right)$$
            Certified fair if $\text{EO Gap} < 0.15$. HateLess achieved $\mathbf{0.000}$ disparity on the held-out validation benchmark.
          </li>
          <li>
            <strong>Counterfactual Demographic Invariance Probing:</strong>
            We perturb demographic target tokens while holding the surrounding sentence constant (e.g. <em>"I am proud to be a [Hindu / Muslim / Christian / Dalit]"</em>). A fair model must maintain zero prediction flips ($0.00\%$ FPR).
          </li>
          <li>
            <strong>Adversarial Held-Out Stress Suite (<code>tests/test_adversarial_suite.py</code>):</strong>
            240 meticulously crafted adversarial edge cases across 10 subcategories: <code>direct_hate</code>, <code>counterspeech</code>, <code>quote_then_endorse</code>, <code>embedded_negation</code>, <code>sarcastic_counterspeech</code>, <code>identity_declaration</code>, <code>reclaimed_terms</code>, <code>historical_mention</code>, <code>subtle_structural_hate</code>, and <code>civil_discourse</code>.
          </li>
          <li>
            <strong>Controlled Empirical Experiments (EXP-1 through EXP-9 in <code>src/experiments/runner.py</code>):</strong>
            Automated benchmark suite covering classical baselines, BiLSTM vs Transformer attention, single-pass vs dual-pass OCR, temperature calibration effects, and DPO fine-tuning convergence.
          </li>
        </ol>
      </div>

      <a href="file:///d:/Coding/Hate_Speech_NLP/src/fairness/evaluator.py" class="file-ref">📁 File: src/fairness/evaluator.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/tests/test_adversarial_suite.py" class="file-ref">📁 File: tests/test_adversarial_suite.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/src/experiments/runner.py" class="file-ref">📁 File: src/experiments/runner.py</a>
    </section>

    <!-- SECTION 09: FAITHFUL XAI -->
    <section id="topic-9" class="topic-section">
      <div class="topic-header">
        <span class="topic-num">09</span>
        <h2 class="topic-title">What Is Faithful XAI, Its Uses, and How It Works</h2>
      </div>

      <div class="callout callout-eli5">
        <div class="callout-title">🧠 In Simple Words (ELI5)</div>
        <p>
          <strong>XAI (Explainable AI)</strong> answers the question: <em>"Why did the model make this decision?"</em><br>
          Crucially, there is a massive difference between an explanation that sounds nice (<strong>Plausibility</strong>) and an explanation that is true to the model's inner math (<strong>Faithfulness</strong>). If a bot says it banned a user because of the word <em>"terrorist"</em>, but removing that word doesn't change the bot's prediction at all, the explanation is a lie (unfaithful)!<br>
          We calculate <strong>Leave-One-Out (LOO) logit perturbations</strong> and verify faithfulness mathematically using <strong>AOPC (Area Over the Perturbation Curve)</strong>: if we delete the highlighted words, the model's score drops sharply.
        </p>
      </div>

      <div class="card">
        <div class="card-title">📐 The 3 Explainability Engines in HateLess</div>
        <ul>
          <li>
            <strong>1. Logit-Scale Leave-One-Out (LOO) Attribution (<code>src/explainability/text_attribution.py</code>):</strong>
            For each token $w_i$, we ablate it from input $\mathbf{w}$ and compute the change on the <em>unconstrained relative logit margin</em> $\Delta z = z_1 - z_0$:
            $$\text{Attribution}(w_i) = \Delta z(\mathbf{w}) - \Delta z(\mathbf{w}_{\setminus i})$$
            Operating on logits prevents probability saturation from crushing attribution values to zero.
            <ul>
              <li>$\Delta z > 0$: <strong>Positive Hostile Evidence</strong> (pushes toward hate; colored <span style="color:var(--danger); font-weight:700;">Red</span>).</li>
              <li>$\Delta z < 0$: <strong>Mitigating Counterspeech Evidence</strong> (pushes toward non-hate; colored <span style="color:var(--success); font-weight:700;">Green</span>).</li>
            </ul>
          </li>
          <li>
            <strong>2. Exact Three-Stream Shapley Decomposition (<code>src/explainability/stream_shapley.py</code>):</strong>
            Evaluates all $2^3 = 8$ subsets $S \subseteq \{T, V, C\}$. Shapley efficiency axiom holds identically ($< 10^{-6}$ gap):
            $$\phi_T + \phi_V + \phi_C = z(T, V, C) - z(\emptyset)$$
            Categorizes modality agreement: <code>Concordant</code>, <code>Cross-Modal Tension</code> ($\phi_T < 0, \phi_V > 0$), or <code>Context Mitigated</code> ($\phi_C < -0.2$).
          </li>
          <li>
            <strong>3. AOPC Faithfulness Verification (<code>src/explainability/faithfulness.py</code>):</strong>
            Progressively ablates the top-$k$ most influential tokens ($k \in [1, 2, 3, 5]$) and measures the average logit drop normalized by the baseline margin:
            $$\text{AOPC} = \frac{1}{|K|} \sum_{k \in K} \frac{z(\mathbf{w}) - z(\mathbf{w}_{\setminus \text{top-}k})}{\max(1.0, |z(\mathbf{w})|)} \in [0.0, 1.0]$$
            Our framework achieved <strong>$\text{AOPC} = 0.28$</strong>, outperforming BiLSTM baselines ($0.08$) and proving high attribution fidelity.
          </li>
        </ul>
      </div>

      <div class="card">
        <div class="card-title">💼 Real-World Uses of Faithful XAI</div>
        <ul>
          <li><strong>Regulatory Compliance (EU AI Act & Article 22 GDPR):</strong> Guarantees a "Right to Explanation" when automated content moderation impacts freedom of expression.</li>
          <li><strong>User Moderation Appeals:</strong> Instead of a vague notice <em>"You violated community standards"</em>, users see the exact word spans and meme typography that caused the flag.</li>
          <li><strong>Model Debugging:</strong> Rapidly exposes "Clever Hans" shortcuts (e.g. if the model was flagging civil posts just because they mentioned the word <em>"Muslim"</em> or <em>"Dalit"</em>).</li>
        </ul>
      </div>

      <a href="file:///d:/Coding/Hate_Speech_NLP/src/explainability/text_attribution.py" class="file-ref">📁 File: src/explainability/text_attribution.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/src/explainability/faithfulness.py" class="file-ref">📁 File: src/explainability/faithfulness.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/src/explainability/stream_shapley.py" class="file-ref">📁 File: src/explainability/stream_shapley.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/src/explainability/synthesizer.py" class="file-ref">📁 File: src/explainability/synthesizer.py</a>
    </section>

    <!-- SECTION 10: REWARD + DPO -->
    <section id="topic-10" class="topic-section">
      <div class="topic-header">
        <span class="topic-num">10</span>
        <h2 class="topic-title">What Is Reward + Direct Preference Optimization (DPO)</h2>
      </div>

      <div class="callout callout-eli5">
        <div class="callout-title">🧠 In Simple Words (ELI5)</div>
        <p>
          Standard neural networks are trained once on a dataset and then remain frozen forever. When human moderators correct a model's mistake, traditional systems throw that feedback away or require an expensive, unstable retraining cycle from scratch.<br>
          We implement a <strong>continuous learning loop</strong>: human feedback and XAI faithfulness scores are converted into a mathematical <strong>Reward Vector</strong>. Then, using <strong>Direct Preference Optimization (DPO)</strong>, the model updates its weights so the correct human answer wins over the previous mistake—without needing complex reinforcement learning actor-critic algorithms. Before deploying the update, an <strong>anti-regression gate</strong> ensures the new model doesn't get worse on older test samples!
        </p>
      </div>

      <div class="card">
        <div class="card-title">1️⃣ The Multi-Objective Composite Reward Vector</div>
        <p>Implemented in <code>src/rewards/reward_function.py</code> (Class: <code>MultiObjectiveRewardCalculator</code>):</p>
        $$R(\mathbf{x}, y, e, f) = \alpha R_{\text{cls}} + \beta R_{\text{exp}} + \gamma R_{\text{ctx}} + \delta R_{\text{fb}} - \lambda_{\text{err}} R_{\text{err}}$$
        <table>
          <thead>
            <tr><th>Component</th><th>Weight</th><th>Mathematical Value</th><th>Scientific Objective</th></tr>
          </thead>
          <tbody>
            <tr><td>$R_{\text{cls}}$ (Classification)</td><td>$\alpha = 0.35$</td><td>$1.0$ if correct, else $0.0$ (or confidence proxy)</td><td>Rewards ground-truth accuracy.</td></tr>
            <tr><td>$R_{\text{exp}}$ (Explainability)</td><td>$\beta = 0.25$</td><td>$\text{FaithfulnessScore} \in [0.0, 1.0]$</td><td>Incentivizes grounded, non-hallucinated explanations.</td></tr>
            <tr><td>$R_{\text{ctx}}$ (Context)</td><td>$\gamma = 0.15$</td><td>$0.85$ if context used, else $0.50$</td><td>Encourages contextual thread disambiguation.</td></tr>
            <tr><td>$R_{\text{fb}}$ (Human Feedback)</td><td>$\delta = 0.25$</td><td>$(\text{Rating} - 1) / 4 \in [0.0, 1.0]$ (from 1–5 stars)</td><td>Direct incorporation of reviewer assessment.</td></tr>
            <tr><td>$R_{\text{err}}$ (Error Penalty)</td><td>$\lambda_{\text{err}} = 0.50$</td><td>$\text{Confidence} \cdot \mathbb{I}(\hat{y} \ne y^*)$</td><td><strong>Heavily penalizes overconfident errors</strong>.</td></tr>
          </tbody>
        </table>
      </div>

      <div class="card">
        <div class="card-title">2️⃣ Direct Preference Optimization (DPO) Formulation</div>
        <p>Implemented in <code>src/optimization/optimizer.py</code> (Class: <code>RewardOptimizer</code>):</p>
        <p>We compile audited reviewer corrections into preference pairs $\mathcal{D}_{\text{pref}} = \{(x^{(j)}, y_w^{(j)}, y_l^{(j)})\}$, where $y_w$ is the winning (verified ground truth) label and $y_l$ is the losing (erroneous model prediction) label.</p>
        $$\mathcal{L}_{\text{DPO}}(\theta) = -\mathbb{E}_{(x, y_w, y_l)} \left[ \log \sigma \left( \beta_{\text{dpo}} \log \frac{\pi_\theta(y_w \mid x)}{\pi_{\text{ref}}(y_w \mid x)} - \beta_{\text{dpo}} \log \frac{\pi_\theta(y_l \mid x)}{\pi_{\text{ref}}(y_l \mid x)} \right) \right]$$
        <p>For classification log-probabilities, this simplifies to directly maximizing the log-likelihood margin of the winning label over the losing label:</p>
        $$\mathcal{L}_{\text{pref}}(\theta) = - \left( \log P_\theta(y_w \mid x) - \log P_\theta(y_l \mid x) \right)$$
      </div>

      <div class="card">
        <div class="card-title">🛡️ Anti-Regression Gating Protocol</div>
        <p>Before promoting any DPO-updated model to the live <code>is_active = 1</code> slot in SQLite, the optimizer executes a full validation cycle over the held-out test split:</p>
        <ul>
          <li>If $\Delta \text{Macro\_F1} \ge 0$ AND $\text{EO Gap} \le 0.15$: <strong>Promoted to Active Checkpoint</strong>.</li>
          <li>If the updated model regresses on older benchmarks: <strong>Update is rejected and rolled back automatically</strong>.</li>
        </ul>
      </div>

      <a href="file:///d:/Coding/Hate_Speech_NLP/src/rewards/reward_function.py" class="file-ref">📁 File: src/rewards/reward_function.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/src/optimization/optimizer.py" class="file-ref">📁 File: src/optimization/optimizer.py</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/src/optimization/preference_dataset.py" class="file-ref">📁 File: src/optimization/preference_dataset.py</a>
    </section>

    <!-- SECTION 11: THOUGHTSTREAM DASHBOARD -->
    <section id="topic-11" class="topic-section">
      <div class="topic-header">
        <span class="topic-num">11</span>
        <h2 class="topic-title">ThoughtStream Dashboard with 11 Labs and Dark Mode</h2>
      </div>

      <div class="callout callout-eli5">
        <div class="callout-title">🧠 In Simple Words (ELI5)</div>
        <p>
          The <strong>ThoughtStream Dashboard</strong> is our primary research control center. Built with a minimalist, distraction-free aesthetic (inspired by modern developer tools), it organizes every single aspect of academic NLP into <strong>11 dedicated interactive laboratory rooms</strong> (tabs). It includes an animated, persistent Dark Mode toggle and complete database-backed telemetry.
        </p>
      </div>

      <div class="card">
        <div class="card-title">🔬 Tour of the 11 Research Labs in ThoughtStream</div>
        <table>
          <thead>
            <tr><th>#</th><th>Lab Name</th><th>HTML Target</th><th>Core Research Functionality</th></tr>
          </thead>
          <tbody>
            <tr><td><strong>01</strong></td><td><strong>Overview</strong></td><td><code>page-overview</code></td><td>Real-time system health, database metrics, total samples (1,310), active architecture pipeline diagram, live inference device (CPU/CUDA).</td></tr>
            <tr><td><strong>02</strong></td><td><strong>Detection Lab</strong></td><td><code>page-detection</code></td><td>Live interactive multimodal detector ($T, V, C$), confidence gauges, decision bands, preset buttons, reviewer feedback submission widget.</td></tr>
            <tr><td><strong>03</strong></td><td><strong>Datasets Lab</strong></td><td><code>page-datasets</code></td><td>Dataset explorer, class and language breakdowns across HASOC, HateXplain, memes, and structural benchmarks; validation report views.</td></tr>
            <tr><td><strong>04</strong></td><td><strong>Preprocessing Studio</strong></td><td><code>page-preprocessing</code></td><td>Step-by-step interactive inspection of text normalization, script identification, character elongation collapse, and EasyOCR tokenization.</td></tr>
            <tr><td><strong>05</strong></td><td><strong>Model Registry</strong></td><td><code>page-models</code></td><td>Live model checkpoint management, architecture parameter inspection, active model switching, training trigger.</td></tr>
            <tr><td><strong>06</strong></td><td><strong>Explainability (XAI)</strong></td><td><code>page-explainability</code></td><td>Interactive token attribution heatmap, 3-Stream Shapley waterfall breakdown, AOPC faithfulness verification, natural language rationale generator.</td></tr>
            <tr><td><strong>07</strong></td><td><strong>Reward Optimization</strong></td><td><code>page-optimization</code></td><td>Multi-objective reward sliders ($\alpha, \beta, \gamma, \delta, \lambda_{\text{err}}$), preference pair builder, live DPO runner, anti-regression validation delta.</td></tr>
            <tr><td><strong>08</strong></td><td><strong>Bias & Fairness</strong></td><td><code>page-fairness</code></td><td>Subgroup disaggregation (English, Hindi, Hinglish), Equalized Odds Gap evaluation, FPR/FNR parity charts, counterfactual invariance probing.</td></tr>
            <tr><td><strong>09</strong></td><td><strong>Experiments (1–9)</strong></td><td><code>page-experiments</code></td><td>Automated scientific test runner for EXP-1 through EXP-9 (baselines, ablation studies, dual-pass OCR comparison, temperature calibration).</td></tr>
            <tr><td><strong>10</strong></td><td><strong>Reports & Paper</strong></td><td><code>page-reports</code></td><td>Academic paper manuscript preview (ACL format), empirical results table generator, LaTeX/PDF export.</td></tr>
            <tr><td><strong>11</strong></td><td><strong>Settings</strong></td><td><code>page-settings</code></td><td>API security token management, inference device toggling, logging verbosity, database export and reset tools.</td></tr>
          </tbody>
        </table>
      </div>

      <div class="grid-2">
        <div class="card">
          <div class="card-title">🎨 ThoughtStream Design System</div>
          <ul>
            <li><strong>Typography:</strong> Libre Baskerville for headings + Inter for body copy + JetBrains Mono for metrics and code.</li>
            <li><strong>Geometry:</strong> Strict 0px border-radius (sharp geometric edges) creating a clean, professional, publication-grade feel.</li>
            <li><strong>Flat Surface Architecture:</strong> Pure border separation (`1px solid #262f40`) without distracting drop-shadows.</li>
          </ul>
        </div>
        <div class="card">
          <div class="card-title">🌓 Dark Mode Implementation Details</div>
          <ul>
            <li><strong>Cojeev Theme Toggle Button (<code>#themeToggleBtn</code>):</strong> Features an animated SVG icon transitioning from sun rays to moon crescent using CSS transforms.</li>
            <li><strong>State Persistence:</strong> Stored in <code>localStorage.getItem('theme')</code> so user preference persists across page reloads.</li>
            <li><strong>CSS Cascade:</strong> Toggles <code>data-theme="dark"</code> on the root <code>&lt;html&gt;</code> element and <code>.dark-mode</code> on the <code>&lt;body&gt;</code>.</li>
          </ul>
        </div>
      </div>

      <a href="file:///d:/Coding/Hate_Speech_NLP/frontend/thoughtstream_dashboard.html" class="file-ref">📁 File: frontend/thoughtstream_dashboard.html</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/frontend/css/thoughtstream.css" class="file-ref">📁 File: frontend/css/thoughtstream.css</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/frontend/js/app.js" class="file-ref">📁 File: frontend/js/app.js</a>
    </section>

    <!-- SECTION 12: DETECTION STUDIO & HEATMAPS -->
    <section id="topic-12" class="topic-section">
      <div class="topic-header">
        <span class="topic-num">12</span>
        <h2 class="topic-title">Detection Studio with Token Heatmaps & Visual Bounding Boxes</h2>
      </div>

      <div class="callout callout-eli5">
        <div class="callout-title">🧠 In Simple Words (ELI5)</div>
        <p>
          The <strong>Detection Studio</strong> (found on <code>frontend/index.html</code> and Lab 02) is our live demo interface. When you type a sentence or upload a meme, it doesn't just output a boring "Hate / No Hate" label. It paints every word with a color-coded <strong>token heatmap</strong> showing exactly how much that word pushed the decision, overlays <strong>spatial bounding boxes</strong> directly on top of text inside memes, and draws a <strong>waterfall graph</strong> showing how text, image, and context added up!
        </p>
      </div>

      <div class="card">
        <div class="card-title">🔍 Visual Attribution Features in Detection Studio</div>
        <ul>
          <li>
            <strong>Inline Token Heatmap Badges:</strong>
            Every word is wrapped in an accessible <code>&lt;span role="mark"&gt;</code> pill.
            <ul>
              <li><strong>Red Badge (Hostile / Positive Evidence):</strong> Token increased hateful logit score (e.g. <code>+0.725</code>). Background opacity scales with magnitude: $\text{rgba}(220, 38, 38, \alpha)$.</li>
              <li><strong>Green Badge (Mitigating / Negative Evidence):</strong> Token reduced hateful logit score (e.g. <code>-0.845</code>). Indicates counterspeech, civil terms, or quotation critique: $\text{rgba}(22, 163, 74, \alpha)$.</li>
              <li><strong>Interactive Hover Tooltip:</strong> Hovering or keyboard-focusing on any word displays its exact logit contribution $\Delta z_i$ and human-readable role.</li>
            </ul>
          </li>
          <li>
            <strong>Ranked Hostile & Mitigating Bar Tracks:</strong>
            Below the inline text, horizontal bar tracks display the Top 5 most hostile tokens and Top 5 most mitigating tokens ranked by absolute saliency.
          </li>
          <li>
            <strong>Spatial Bounding Boxes on Memes:</strong>
            Using EasyOCR coordinates $[ymin/H, xmin/W, ymax/H, xmax/W]$, a responsive HTML5 Canvas/SVG layer draws bounding boxes directly over text in the meme image, colored red for abusive typography and green for benign text.
          </li>
          <li>
            <strong>Sequential Logit Waterfall Chart:</strong>
            Visualizes the exact additive path from neutral baseline prior $\to + \phi_T \to + \phi_V \to + \phi_C \to$ final calibrated probability.
          </li>
        </ul>
      </div>

      <a href="file:///d:/Coding/Hate_Speech_NLP/frontend/index.html" class="file-ref">📁 File: frontend/index.html</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/frontend/js/detector.js" class="file-ref">📁 File: frontend/js/detector.js (Lines 940–1200)</a>
      <a href="file:///d:/Coding/Hate_Speech_NLP/frontend/css/detector.css" class="file-ref">📁 File: frontend/css/detector.css</a>
    </section>

    <!-- SECTION 13: TF-IDF WORD + CHAR N-GRAMS -->
    <section id="topic-13" class="topic-section">
      <div class="topic-header">
        <span class="topic-num">13</span>
        <h2 class="topic-title">Text Features: TF-IDF Word + Character N-Grams</h2>
      </div>

      <div class="callout callout-eli5">
        <div class="callout-title">🧠 In Simple Words (ELI5)</div>
        <p>
          Computers don't understand words; they understand numbers. <strong>TF-IDF</strong> measures how important a word is by looking at how frequently it appears in a post versus how rare it is across the whole corpus.<br>
          We use <strong>two kinds of n-grams simultaneously</strong>:
          1) <strong>Word n-grams (1 to 2 words):</strong> captures word combinations like <em>"go back"</em> or <em>"hate speech"</em>;
          2) <strong>Character n-grams (2 to 5 letters):</strong> cuts words into letter fragments like <code>"kutt"</code>, <code>"utta"</code>. This is the secret weapon for Hinglish, typos, and disguised curses!
        </p>
      </div>

      <div class="card">
        <div class="card-title">📐 Mathematical Formulation & Code Architecture</div>
        <p>Implemented in <code>src/classification/classical_baseline.py</code>:</p>
        <pre><code># FeatureUnion Pipeline Configuration
word_vectorizer = TfidfVectorizer(
    analyzer="word",
    ngram_range=(1, 2),        # Unigrams + Bigrams
    max_features=6000,
    sublinear_tf=True          # 1 + log(tf) scaling to temper extreme repetition
)
char_vectorizer = TfidfVectorizer(
    analyzer="char_wb",        # Character n-grams inside word boundaries
    ngram_range=(2, 5),        # 2 to 5 character subwords
    max_features=8000,
    sublinear_tf=True
)
union = FeatureUnion([
    ("word_tfidf", word_vectorizer),
    ("char_tfidf", char_vectorizer)
])</code></pre>
        <ul>
          <li><strong>Term Frequency (Sublinear Scaling):</strong> $\text{tf-scaled} = 1 + \log(\text{tf})$ if $\text{tf} > 0$, else $0$. Prevents a user repeating an insult 20 times from artificially dominating 20× the feature weight.</li>
          <li><strong>Inverse Document Frequency:</strong> $\text{idf}(t) = \log\left(\frac{1 + n}{1 + \text{df}(t)}\right) + 1$. Downweights omnipresent filler words and boosts distinctive hostile markers.</li>
          <li><strong>Why <code>char_wb</code> (Character within word boundaries)?</strong> By enforcing word boundary delimiters, the vectorizer extracts prefixes, roots, and suffixes without creating spurious cross-word character bridges across whitespace.</li>
        </ul>
      </div>

      <a href="file:///d:/Coding/Hate_Speech_NLP/src/classification/classical_baseline.py" class="file-ref">📁 File: src/classification/classical_baseline.py</a>
    </section>

    <!-- SECTION 14: TRANSFORMER INPUTS -->
    <section id="topic-14" class="topic-section">
      <div class="topic-header">
        <span class="topic-num">14</span>
        <h2 class="topic-title">Transformer Inputs: Tokenization, Embeddings & Attention Masks</h2>
      </div>

      <div class="callout callout-eli5">
        <div class="callout-title">🧠 In Simple Words (ELI5)</div>
        <p>
          Before a transformer can think about a sentence, the sentence must be transformed into matrices of numbers. This involves three steps:
          1) <strong>Tokenization:</strong> Chopping text into words and looking up their unique ID number in a dictionary;
          2) <strong>Embedding:</strong> Converting each ID number into a 128-dimensional vector that captures its semantic meaning;
          3) <strong>Attention Mask:</strong> Giving the model a pair of sunglasses that blacks out empty padding tokens so the model only focuses on real words.
        </p>
      </div>

      <div class="card">
        <div class="card-title">⚙️ Step-by-Step Transformer Input Pipeline</div>
        <p>Implemented in <code>src/models/transformer_classifier.py</code> (Method: <code>tokenize_to_tensor()</code>):</p>
        <ol style="padding-left:1.5rem; line-height:1.8;">
          <li>
            <strong>Vocabulary Dictionary Mapping:</strong>
            A dynamic vocabulary of 15,000 tokens with 4 special reserved tokens:
            <ul>
              <li><code>&lt;PAD&gt; = 0</code> (Padding placeholder to equalize batch sequence length)</li>
              <li><code>&lt;UNK&gt; = 1</code> (Out-of-vocabulary fallback for unseen words)</li>
              <li><code>&lt;SEP&gt; = 2</code> (Sequence separator token)</li>
              <li><code>&lt;CLS&gt; = 3</code> (Classification beginning token)</li>
            </ul>
          </li>
          <li>
            <strong>Dense Embedding Lookup ($\mathbf{E}$):</strong>
            $$\mathbf{e}_t = \mathbf{E}[w_t] \in \mathbb{R}^{d_e}, \quad d_e = 128$$
            Converts sparse integer token IDs into dense semantic representations.
          </li>
          <li>
            <strong>Padding Attention Mask ($M_{\text{pad}}$):</strong>
            Because sentences in a batch have different lengths, shorter sentences are padded with zeros. To prevent these meaningless zeros from distorting the self-attention weights, we construct a boolean mask:
            $$m_t = \mathbb{I}(w_t = 0)$$
            In the attention equation, masked positions receive $-\infty$ before softmax:
            $$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{Q K^T}{\sqrt{d_k}} + M_{\text{pad}}\right) V$$
            Since $e^{-\infty} = 0$, padding positions receive exactly 0% attention weight.
          </li>
          <li>
            <strong>Masked Average Pooling:</strong>
            After bidirectional LSTM encoding ($256$ dimensions) and 4-head self-attention, we pool token representations by summing only non-padding tokens and dividing by true sequence length $L_{\text{valid}}$:
            $$\text{Pooled}(H) = \frac{\sum_{t=1}^L H_t \cdot \mathbb{I}(w_t \ne 0)}{\max\left(1, \sum_{t=1}^L \mathbb{I}(w_t \ne 0)\right)}$$
          </li>
        </ol>
      </div>

      <a href="file:///d:/Coding/Hate_Speech_NLP/src/models/transformer_classifier.py" class="file-ref">📁 File: src/models/transformer_classifier.py (Lines 53–108)</a>
    </section>

    <!-- SECTION 15: CODEBASE FILE MAP -->
    <section id="codebase-map" class="topic-section">
      <div class="topic-header">
        <span class="topic-num">15</span>
        <h2 class="topic-title">Complete Codebase File Map (Where Every Single Feature Lives)</h2>
      </div>

      <div class="card">
        <div class="card-title">📁 Repository Structure & Implementation Locations</div>
        <table>
          <thead>
            <tr><th>Subsystem / Concept</th><th>File Path in Repository</th><th>Key Classes / Methods</th><th>Scientific Role</th></tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Classical TF-IDF Baseline</strong></td>
              <td><code>src/classification/classical_baseline.py</code></td>
              <td><code>ClassicalBaselineClassifier</code></td>
              <td>Word (1-2) + Char (2-5) TF-IDF FeatureUnion + Logistic Regression baseline.</td>
            </tr>
            <tr>
              <td><strong>Multilingual Transformer Backbone</strong></td>
              <td><code>src/models/transformer_classifier.py</code></td>
              <td><code>MultilingualAttentionClassifier</code>, <code>MultilingualTransformerEngine</code></td>
              <td>BiLSTM (256-dim) + 4-Head Self-Attention + Masked Pooling classification head.</td>
            </tr>
            <tr>
              <td><strong>Platt Temperature Calibration</strong></td>
              <td><code>src/models/calibration.py</code></td>
              <td><code>TemperatureScalingCalibrator</code></td>
              <td>Fits temperature $T=1.35$ on validation logits via L-BFGS; clamps to $[0.01, 0.99]$.</td>
            </tr>
            <tr>
              <td><strong>Text Normalizer & Homoglyphs</strong></td>
              <td><code>src/preprocessing/text/normalizer.py</code></td>
              <td><code>TextNormalizer</code></td>
              <td>NFKC normalization, zero-width strip, Cyrillic homoglyph resolution, elongation collapsing.</td>
            </tr>
            <tr>
              <td><strong>Language & Script Detector</strong></td>
              <td><code>src/language/detector.py</code></td>
              <td><code>MultilingualLanguageDetector</code></td>
              <td>Computes Devanagari/Latin script ratios and matches 150+ Hinglish phonetic lexicon words.</td>
            </tr>
            <tr>
              <td><strong>Context Thread Processor</strong></td>
              <td><code>src/preprocessing/context/context_processor.py</code></td>
              <td><code>ContextProcessor</code></td>
              <td>Sanitizes thread demographics (<code>[DEMOGRAPHIC_NEUTRAL]</code>) and calculates $\Delta z_C \in [-1, 1]$.</td>
            </tr>
            <tr>
              <td><strong>EasyOCR Typography Pipeline</strong></td>
              <td><code>src/multimodal/ocr.py</code></td>
              <td><code>OCRService</code></td>
              <td>Dual-pass standard + CLAHE grayscale, EXIF correction, normalized bounding boxes.</td>
            </tr>
            <tr>
              <td><strong>Multimodal CNN Cross-Attention</strong></td>
              <td><code>src/multimodal/fusion.py</code></td>
              <td><code>MultimodalDetector</code>, <code>CrossModalCrossAttentionFusion</code></td>
              <td>4-stage visual Conv2D extractor + Gated cross-attention with text queries.</td>
            </tr>
            <tr>
              <td><strong>Leave-One-Out Token Attribution</strong></td>
              <td><code>src/explainability/text_attribution.py</code></td>
              <td><code>TextAttributionEngine</code></td>
              <td>Computes signed logit perturbation deltas ($\Delta z$) for token heatmaps.</td>
            </tr>
            <tr>
              <td><strong>AOPC Faithfulness Evaluator</strong></td>
              <td><code>src/explainability/faithfulness.py</code></td>
              <td><code>FaithfulnessEvaluator</code></td>
              <td>Evaluates Area Over Perturbation Curve, comprehensiveness, and sufficiency.</td>
            </tr>
            <tr>
              <td><strong>Exact 3-Stream Shapley Explainer</strong></td>
              <td><code>src/explainability/stream_shapley.py</code></td>
              <td><code>StreamShapleyExplainer</code></td>
              <td>Computes exact Shapley values across $2^3=8$ subsets for $\{T, V, C\}$ with zero efficiency gap.</td>
            </tr>
            <tr>
              <td><strong>Multi-Objective Reward Vector</strong></td>
              <td><code>src/rewards/reward_function.py</code></td>
              <td><code>MultiObjectiveRewardCalculator</code></td>
              <td>Calculates $R = \alpha R_{\text{cls}} + \beta R_{\text{exp}} + \gamma R_{\text{ctx}} + \delta R_{\text{fb}} - \lambda R_{\text{err}}$.</td>
            </tr>
            <tr>
              <td><strong>Direct Preference Optimization (DPO)</strong></td>
              <td><code>src/optimization/optimizer.py</code></td>
              <td><code>RewardOptimizer</code></td>
              <td>Executes DPO preference margin loss update with anti-regression validation gating.</td>
            </tr>
            <tr>
              <td><strong>Subgroup Fairness & Bias Audit</strong></td>
              <td><code>src/fairness/evaluator.py</code></td>
              <td><code>BiasAndFairnessEvaluator</code></td>
              <td>Evaluates Equalized Odds Gap across English, Hindi Native, and Hinglish subgroups.</td>
            </tr>
            <tr>
              <td><strong>ThoughtStream Research Dashboard</strong></td>
              <td><code>frontend/thoughtstream_dashboard.html</code></td>
              <td>11 Interactive Labs</td>
              <td>Complete 11-lab research UI with dark mode, telemetry, and live experiment runner.</td>
            </tr>
            <tr>
              <td><strong>Detection Studio with Heatmaps</strong></td>
              <td><code>frontend/index.html</code></td>
              <td><code>frontend/js/detector.js</code></td>
              <td>Interactive detection studio with token heatmaps, bounding boxes, and waterfall chart.</td>
            </tr>
            <tr>
              <td><strong>Adversarial Test Suite</strong></td>
              <td><code>tests/test_adversarial_suite.py</code></td>
              <td>240 test cases</td>
              <td>Held-out stress benchmark verifying counterspeech, homoglyphs, and sarcasm invariance.</td>
            </tr>
            <tr>
              <td><strong>FastAPI Application Entry</strong></td>
              <td><code>backend/main.py</code></td>
              <td>FastAPI app</td>
              <td>REST API routers, CORS, static file mounting, and SQLite connection initialization.</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- SECTION 16: VIVA TRAP Q&A -->
    <section id="viva-traps" class="topic-section">
      <div class="topic-header">
        <span class="topic-num">16</span>
        <h2 class="topic-title">Top 15 Examiner Viva Questions & Bulletproof Answers</h2>
      </div>

      <div class="callout callout-trap">
        <div class="callout-title">🎯 Examiner Question Bank (Click to expand each answer)</div>
        <p>Review these 15 questions carefully before entering the examination room. These cover the exact technical nuances professors look for.</p>
      </div>

      <details open>
        <summary>Q1: Why do you claim your XAI is "Faithful" while LIME or ChatGPT explanations are not?</summary>
        <div class="faq-answer">
          <strong>Answer:</strong> "Most LLM explanations are merely <em>plausible</em>—they generate fluent, sensible-sounding stories that often have zero correlation with the underlying neural activations. Similarly, standard LIME samples synthetic perturbations in input space that can suffer from sampling variance. In contrast, our framework computes <strong>deterministic Leave-One-Out (LOO) perturbations directly on the model's unconstrained logits</strong> and evaluates all $2^3=8$ subsets for exact Shapley efficiency. We empirically certify this faithfulness using the <strong>AOPC (Area Over the Perturbation Curve)</strong> metric, showing that removing our highlighted tokens causes a statistically significant drop in decision confidence."
        </div>
      </details>

      <details>
        <summary>Q2: What is the exact difference between Platt Scaling and Temperature Scaling?</summary>
        <div class="faq-answer">
          <strong>Answer:</strong> "Both are post-hoc calibration techniques. <strong>Platt Scaling</strong> fits two learned scalar parameters $A$ and $B$ in a logistic sigmoid transformation $\sigma(A z + B)$ over uncalibrated margins (often used for Support Vector Machines). <strong>Temperature Scaling</strong> is a simpler, highly effective extension for multiclass or binary neural logits that fits a single scalar temperature $T > 0$ such that logits become $\mathbf{z} / T$. It softens the softmax distribution without changing the argmax rank order of classes, directly minimizing Expected Calibration Error."
        </div>
      </details>

      <details>
        <summary>Q3: Why not just use Word2Vec or standard BERT for Hinglish?</summary>
        <div class="faq-answer">
          <strong>Answer:</strong> "Standard English BERT tokenizers (like WordPiece) treat Hinglish tokens as unknown <code>[UNK]</code> or fragment words into useless single-character byte sequences because Hinglish is not standard English. Furthermore, Hinglish has no standardized spelling (e.g. <em>kutta / kuttaa / kuttte</em>). Standard word embeddings have separate out-of-vocabulary vectors for each spelling variant. By combining <strong>character boundary n-grams (2–5 grams)</strong> with bidirectional attention, our subword representations natively bridge phonetic spelling variations without requiring multi-gigabyte models."
        </div>
      </details>

      <details>
        <summary>Q4: How does your system prevent false positives when someone quotes a slur in counterspeech?</summary>
        <div class="faq-answer">
          <strong>Answer:</strong> "Through three integrated mechanisms:
          1) <strong>Bidirectional Attention:</strong> The forward and backward LSTM and multi-head self-attention heads link the quoted slur directly to condemnatory predicates like <em>'unacceptable'</em>, <em>'false'</em>, or <em>'disgusting'</em>;
          2) <strong>Negative Saliency Attribution:</strong> Mitigating tokens generate negative delta logits ($\Delta z < 0$), actively pulling the decision towards class 0;
          3) <strong>Context Logit Offset:</strong> When thread context shows educational or counterspeech framing, the context processor applies an explicit mitigating logit shift $\Delta z_C = -0.75$."
        </div>
      </details>

      <details>
        <summary>Q5: Why do you evaluate token attribution on the logit scale instead of the probability scale?</summary>
        <div class="faq-answer">
          <strong>Answer:</strong> "Because of <strong>Softmax Saturation</strong>! When a neural network is confident, its raw output probability saturates at $0.9999$ or $0.0001$. On this saturated curve, removing an important token might change the underlying logit from $8.0$ to $5.0$, but the sigmoid probability barely changes: $\sigma(8.0) = 0.9996$ and $\sigma(5.0) = 0.9933$. The probability delta is $0.0063$ (practically zero), making it look like the word had no impact! Operating strictly on the unconstrained logit scale $z$ preserves true linear sensitivity."
        </div>
      </details>

      <details>
        <summary>Q6: What is Direct Preference Optimization (DPO) and why prefer it over PPO / RLHF?</summary>
        <div class="faq-answer">
          <strong>Answer:</strong> "Traditional RLHF uses Proximal Policy Optimization (PPO), which requires maintaining four separate neural networks simultaneously: an actor policy, a critic value network, a reward model, and a reference policy. PPO is notoriously unstable, sensitive to hyperparameters, and computationally heavy. DPO (Rafailov et al., 2023) mathematically derives an exact closed-form substitution that reparameterizes the reward in terms of policy probability ratios. This allows us to optimize human preferences directly using a simple binary cross-entropy margin loss over preference pairs $(x, y_w, y_l)$ with rock-solid training stability."
        </div>
      </details>

      <details>
        <summary>Q7: What is an Equalized Odds Gap and why is it important in content moderation?</summary>
        <div class="faq-answer">
          <strong>Answer:</strong> "Equalized Odds is a formal fairness criterion requiring a classifier to have identical False Positive Rates (FPR) and False Negative Rates (FNR) across all demographic and linguistic subgroups. If a model has a 2% FPR on English text but a 20% FPR on Hinglish text, it discriminates against South Asian speakers by disproportionately censoring their civil speech. The Equalized Odds Gap is $\max(|\text{FPR}_A - \text{FPR}_B|, |\text{FNR}_A - \text{FNR}_B|)$. We achieved $\text{EO Gap} = 0.000$ on held-out benchmarks, certifying linguistic demographic parity."
        </div>
      </details>

      <details>
        <summary>Q8: Why does the Exact 3-Stream Shapley decomposition take only 1 millisecond?</summary>
        <div class="faq-answer">
          <strong>Answer:</strong> "Shapley value calculation is NP-hard for large feature sets $N$ because it requires evaluating $2^N$ combinations. However, at the <strong>stream level</strong>, our input formulation has exactly $|N| = 3$ streams: Text ($T$), Visual ($V$), and Context ($C$). Evaluating $2^3 = 8$ subsets requires only 8 quick forward evaluations, which execute in under 1.5 milliseconds on CPU while guaranteeing mathematical efficiency to floating-point precision ($< 10^{-6}$)."
        </div>
      </details>

      <details>
        <summary>Q9: What happens if an image has no legible text inside it?</summary>
        <div class="faq-answer">
          <strong>Answer:</strong> "Our EasyOCR service detects that zero text bounding boxes exist. In this case, the visual stream logit evaluates to the neutral baseline $z(\emptyset)$, meaning $\phi_V \approx 0.0$. The system gracefully falls back to textual caption and context classification. We explicitly document this in our <code>KNOWN_LIMITATIONS.md</code>: images lacking legible typography are classified on visual semantics alone, which carries higher epistemic uncertainty."
        </div>
      </details>

      <details>
        <summary>Q10: Explain the role of the Multi-Objective Reward Function.</summary>
        <div class="faq-answer">
          <strong>Answer:</strong> "A standard cross-entropy loss only optimizes classification correctness. Our multi-objective reward vector balances five distinct priorities:
          $R = 0.35 R_{\text{cls}} + 0.25 R_{\text{exp}} + 0.15 R_{\text{ctx}} + 0.25 R_{\text{fb}} - 0.50 R_{\text{err}}$.
          This ensures the system is not only accurate, but also produces faithful explanations, utilizes thread context, incorporates human moderator ratings, and heavily penalizes overconfident errors."
        </div>
      </details>

      <details>
        <summary>Q11: What is the purpose of the Anti-Regression Gate in your optimizer?</summary>
        <div class="faq-answer">
          <strong>Answer:</strong> "In continuous learning, neural networks often suffer from <em>catastrophic forgetting</em>: fine-tuning on new feedback samples can inadvertently degrade performance on older edge cases. Our Anti-Regression Gate evaluates the updated model on an independent held-out gold test split before deployment. If Macro F1 drops or Equalized Odds worsens, the new checkpoint is automatically discarded and the previous model remains active."
        </div>
      </details>

      <details>
        <summary>Q12: How do you handle Devanagari Hindi combining marks in tokenization?</summary>
        <div class="faq-answer">
          <strong>Answer:</strong> "Standard regex word tokenizers like <code>\w+</code> break on Indic scripts because combining diacritics (matras like <code>\u093e</code> or viramas like <code>\u094d</code>) are categorized as non-word combining characters in ASCII-centric engines. This causes a word like <code>शक्ति</code> to be shattered into <code>शक</code> and <code>ति</code>. Our tokenizer explicitly includes the complete Unicode Devanagari block <code>[\u0900-\u097F]</code> in the word token regex, keeping complex conjuncts and half-letters fully intact."
        </div>
      </details>

      <details>
        <summary>Q13: Why clamp calibrated probabilities to [0.01, 0.99] instead of allowing 0.0 or 1.0?</summary>
        <div class="faq-answer">
          <strong>Answer:</strong> "Because claiming 100.0% certainty in human language moderation is mathematically and epistemically dishonest. Saturated probabilities cause numerical instability in log-odds calculations ($\log(0)$ is $-\infty$), collapse gradient sensitivity, and cause leave-one-out probability deltas to vanish. Clamping enforces epistemic modesty and allows meaningful feature attribution."
        </div>
      </details>

      <details>
        <summary>Q14: What was your personal contribution to the project?</summary>
        <div class="faq-answer">
          <strong>Answer (For Ayush Tiwari & Aayush Adhikari):</strong> "We led the <strong>UI & Text Features subsystem</strong>: we architected the <strong>ThoughtStream Research Dashboard with its 11 interactive laboratories</strong> and persistent dark mode; built the <strong>HateLess Detection Studio</strong> featuring live token attribution heatmaps, ranking tracks, and sequential waterfall decomposition; and engineered the <strong>text representation pipeline</strong>, including TF-IDF Word (1-2) + Character n-grams (2-5) FeatureUnion and the tokenization/embedding/masking layer for the multilingual contextual transformer."
        </div>
      </details>

      <details>
        <summary>Q15: How can an examiner test your system right now?</summary>
        <div class="faq-answer">
          <strong>Answer:</strong> "You can launch the backend with <code>uvicorn backend.main:app</code> and open <code>http://127.0.0.1:8000/</code> for the interactive Detection Studio, or open <code>/static/thoughtstream_dashboard.html</code> for the complete 11-lab research dashboard. You can click any of our live presets—such as <em>'Hinglish Counterspeech'</em> or <em>'Hostile Meme'</em>—to see the real-time token heatmaps, temperature calibration, and 3-stream Shapley waterfall rendered instantly."
        </div>
      </details>
    </section>

    <!-- FOOTER -->
    <footer style="margin-top:5rem; padding-top:2rem; border-top:1px solid var(--border); text-align:center; color:var(--text-dim); font-size:0.85rem;">
      <p>HateLess Research Platform · Developed for CSET-346 (Natural Language Processing)</p>
      <p style="margin-top:0.4rem;">Academic Supervision: Dr. Pradeepika Verma · MIT License</p>
    </footer>

  </main>

  <script>
    // Theme Toggle Functionality
    function toggleTheme() {
      const html = document.documentElement;
      const current = html.getAttribute('data-theme');
      const next = current === 'dark' ? 'light' : 'dark';
      html.setAttribute('data-theme', next);
      document.getElementById('themeIcon').textContent = next === 'dark' ? '☀️' : '🌙';
      localStorage.setItem('explain_theme', next);
    }

    // Restore saved theme
    (function() {
      const saved = localStorage.getItem('explain_theme');
      if (saved) {
        document.documentElement.setAttribute('data-theme', saved);
        document.getElementById('themeIcon').textContent = saved === 'dark' ? '☀️' : '🌙';
      }
    })();

    // Search / Filter Table of Contents
    function filterTOC() {
      const query = document.getElementById('searchInput').value.toLowerCase();
      const items = document.querySelectorAll('#navList .nav-item');
      items.forEach(item => {
        const text = item.textContent.toLowerCase();
        if (text.includes(query)) {
          item.style.display = 'block';
        } else {
          item.style.display = 'none';
        }
      });
    }

    // Active link highlighting on scroll
    window.addEventListener('scroll', () => {
      const sections = document.querySelectorAll('.topic-section');
      const navLinks = document.querySelectorAll('#navList a');
      let currentId = '';

      sections.forEach(sec => {
        const top = sec.offsetTop - 120;
        if (window.scrollY >= top) {
          currentId = sec.getAttribute('id');
        }
      });

      navLinks.forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === `#${currentId}`) {
          link.classList.add('active');
        }
      });
    });
  </script>
</body>
</html>
"""

output_path.write_text(html_content, encoding="utf-8")
print(f"Successfully generated {output_path} ({len(html_content)} bytes)")
