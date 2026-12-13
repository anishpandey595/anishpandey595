<a name="top"></a>

<div align="center">

<img src="./assets/hero-terminal.svg" width="100%" alt="Anish Kumar Pandey — Live Systems Terminal" />

<br />

[![Portfolio](https://img.shields.io/badge/Portfolio-anishpandey595.github.io-0D1117?style=for-the-badge&logo=githubpages&logoColor=10B981)](https://anishpandey595.github.io)
[![AskJimmy](https://img.shields.io/badge/AskJimmy-askjimmy.me-0D1117?style=for-the-badge&logo=googlechrome&logoColor=10B981)](https://askjimmy.me)
[![ExpenseFlow AI](https://img.shields.io/badge/ExpenseFlow_AI-expenseflow.askjimmy.me-161B22?style=for-the-badge&logo=flutter&logoColor=10B981)](https://expenseflow.askjimmy.me)
[![Hybrid RAG API](https://img.shields.io/badge/Hybrid_RAG_API-Render_Live-0D1117?style=for-the-badge&logo=fastapi&logoColor=10B981)](https://hybrid-abstention-rag.onrender.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-anishpandey04-0D1117?style=for-the-badge&logo=linkedin&logoColor=F59E0B)](https://www.linkedin.com/in/anishpandey04)
[![Email](https://img.shields.io/badge/Email-anishpandey595%40gmail.com-161B22?style=for-the-badge&logo=gmail&logoColor=F59E0B)](mailto:anishpandey595@gmail.com)

<br />

[Architecture](#system-architecture) · [Flagship Bento](#flagship-systems) · [Tools Ledger](#tools-assistants--systems-ledger) · [Stack & Credentials](#stack--credentials)

<br />

<img src="./assets/telemetry-bar.svg" width="100%" alt="Engineering Telemetry Bar" />

</div>

> [!IMPORTANT]
> **Engineering Philosophy:** Deterministic code first — cloud AI only when it earns its latency. B.Sc. (Hons) CS undergraduate at **Keshav Mahavidyalaya, University of Delhi (2023–2027)** building tested local-first AI apps, abstention-aware RAG pipelines, native Android/Flutter automation, and lightweight Windows utilities.

---

## System Architecture

```mermaid
flowchart LR
    A["Deterministic Local Layer: Kotlin SMS Parser / Python Rules / faster-whisper"] --> B["Edge & Proxy Layer: Cloudflare Workers / Zero-Secret Drive Sync"]
    B --> C["AI & GPU Layer: Gemini / Groq / Kaggle Dual-T4 / Abstention RAG"]
    C --> D["Verification Gate: 2,190+ Automated Tests & CI"]
```

---

## Flagship Systems

<table>
  <tr>
    <td width="50%" valign="top">
      <strong>1. Hybrid Abstention RAG API</strong><br />
      <a href="https://hybrid-abstention-rag.onrender.com">Live API</a> · <a href="https://hybrid-abstention-rag.onrender.com/docs">Swagger Docs</a> · <a href="https://github.com/anishpandey595/hybrid-abstention-rag">GitHub</a> · <kbd>162 pytest</kbd> <kbd>Docker CI</kbd>
      <p>Production Dockerized FastAPI Hybrid RAG API combining BM25, FAISS/NumPy vector search, RRF reranking, and a Two-Layer Abstention Gate (0.0% hallucination rate &amp; 100.0% abstention F1 across 64 eval queries, 2.95 ms P50 latency).</p>
      <code>FastAPI</code> <code>BM25</code> <code>FAISS</code> <code>Docker</code> <code>pytest</code>
    </td>
    <td width="50%" valign="top">
      <strong>2. LangGraph + Custom MCP Career Agent</strong><br />
      <a href="https://github.com/anishpandey595/langgraph-mcp-career-agent">GitHub Repository</a> · <kbd>159 pytest</kbd> <kbd>5 MCP Tools</kbd> <kbd>Docker CI</kbd>
      <p>Custom Python MCP JSON-RPC 2.0 server paired with a stateful LangGraph <code>StateGraph</code> featuring confidence routing, bounded retries, and human-in-the-loop (HITL) approval interrupts wrapped in FastAPI + interactive UI.</p>
      <code>LangGraph</code> <code>MCP JSON-RPC</code> <code>FastAPI</code> <code>Docker</code> <code>pytest</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong>3. UPI &amp; Hinglish SLM Fine-Tuning (Qwen2.5-3B QLoRA)</strong><br />
      <a href="https://huggingface.co/anish595/expenseflow-qwen2.5-3b-upi-hinglish">HuggingFace Model</a> · <a href="https://github.com/anishpandey595/expenseflow-slm-finetune">GitHub Repository</a> · <kbd>78.0% Exact (+61.5 pp)</kbd> <kbd>97.0% Amount</kbd> <kbd>155 pytest</kbd>
      <p>PII-free Indian Bank/UPI SMS &amp; Hinglish voice dataset (1,200/200), Pydantic v2 JSON repairer, Unsloth 4-bit QLoRA + 1.93 GB <code>q4_k_m</code> GGUF &amp; Ollama <code>Modelfile</code> (85.83% Merchant F1, 100% JSON validity, $0/10K).</p>
      <code>Unsloth QLoRA</code> <code>Qwen2.5-3B</code> <code>GGUF</code> <code>Pydantic v2</code> <code>pytest</code>
    </td>
    <td width="50%" valign="top">
      <strong>4. ExpenseFlow AI v2.3 &amp; AskJimmy Ecosystem</strong><br />
      <a href="https://expenseflow.askjimmy.me">ExpenseFlow Live</a> · <a href="https://askjimmy.me">AskJimmy Live</a> · <a href="https://github.com/anishpandey595/jimmy-website-chatbot">GitHub</a> · <kbd>1,149 Tests</kbd>
      <p>Offline-first Flutter &amp; Android personal finance app (969 Flutter + 180 Kotlin JUnit tests, deterministic SMS parser, 6h <code>WorkManager</code> watchdog; core app source stays proprietary) &amp; BYOK React 19/Kaggle T4 AI assistant.</p>
      <code>Flutter</code> <code>Kotlin</code> <code>React 19</code> <code>Cloudflare Workers</code> <code>Kaggle T4</code>
    </td>
  </tr>
</table>

---

## Tools, Assistants & Systems Ledger

| System | Stack | Architecture & Capabilities | Link |
|---|---|---|---|
| **Career Autopilot Job Scraper** | `Python` `Pydantic` `SQLite` | ATS/RSS job radar, 1-page Edge ATS PDF engine, two-way Sheets/Drive sync, Gmail classifier &amp; 578 pytest cases | [GitHub](https://github.com/anishpandey595/career-autopilot-jobscraper) |
| **Developer Portfolio** | `HTML5` `CSS3` `Vanilla JS` | Zero-bloat GitHub Pages portfolio showcasing live demos, architecture modals &amp; 2,190+ verified tests | [Live Site](https://anishpandey595.github.io) |
| **QuickShot** | `C#` `.NET 4` `WinForms` | 1-click & <kbd>Alt</kbd>+<kbd>Q</kbd> system-tray Windows full-screen screenshot utility with instant clipboard copy & shutter feedback | [GitHub](https://github.com/anishpandey595/quick-shot) |
| **RAM Guard** | `Python` `Win32 Tray` `Tkinter` | Offline GUI & Windows system-tray memory watchdog with configurable threshold alerts and 3-mode setup wizard | [GitHub](https://github.com/anishpandey595/ram-guard) |
| **C: Drive Cleaner** | `Python 3` `PowerShell 5.1` | Deterministic Windows 10 C: Drive analyzer and reversible quarantine cleaner with NTFS junction, denylist & media guardrails | Local Utility |
| **Jimmy AI Assistant** | `Python` `OpenCV` `Vosk` | Local voice-enabled AI desktop assistant with face recognition, speech recognition, and News, Weather, Calendar, YouTube & Wikipedia API workflows | [GitHub](https://github.com/anishpandey595/jimmy-ai-assistant) |
| **Single Brain Vault & MCP Automation** | `Markdown` `MCP` `Drive Sync` | Cross-project engineering memory map (`master-brain`), reusable lesson playbooks, secret-scanned Google Drive sync, and Notion/Canva MCP workspace automation | Private Vault |

---

## Stack & Credentials

<table>
  <tr>
    <td width="55%" valign="top">
      <strong>Tech Stack</strong>
      <p>
        <strong>Languages:</strong> <code>Python</code> <code>Dart</code> <code>Kotlin</code> <code>TypeScript</code> <code>JavaScript</code> <code>C#</code> <code>SQL</code> <code>PowerShell 5.1</code><br />
        <strong>AI &amp; LLMs:</strong> <code>Gemini API</code> <code>Groq</code> <code>NVIDIA NIM</code> <code>Kaggle T4 GPU</code> <code>Abstention RAG</code> <code>FAISS</code> <code>BM25</code> <code>faster-whisper</code><br />
        <strong>Mobile &amp; Web:</strong> <code>FastAPI</code> <code>Flutter</code> <code>Android Services</code> <code>React 19</code> <code>Vite</code> <code>Firebase</code> <code>Cloudflare Workers</code> <code>GitHub Pages</code><br />
        <strong>Cloud &amp; Automation:</strong> <code>Docker</code> <code>GitHub Actions CI</code> <code>Google Drive/Sheets API</code> <code>Apps Script</code> <code>Pydantic</code> <code>SQLite</code> <code>pytest</code><br />
        <strong>Media &amp; Desktop:</strong> <code>FFmpeg libx264</code> <code>Remotion</code> <code>HyperFrames</code> <code>freecut</code> <code>DaVinci Resolve</code> <code>.NET 4</code>
      </p>
    </td>
    <td width="45%" valign="top">
      <strong>Education &amp; Leadership</strong>
      <ul>
        <li><strong>B.Sc. (Hons) Computer Science</strong> — Keshav Mahavidyalaya, University of Delhi (<code>2023–2027</code>)</li>
        <li><strong>Video Editor Intern</strong> — DU Buddy (<code>Nov 2023 – Feb 2024</code>)</li>
        <li><strong>Former President</strong> — NAKSH Fashion Society, KMV DU (<code>Jun 2025 – Jun 2026</code>)</li>
      </ul>
    </td>
  </tr>
</table>

---

<div align="center">

[↑ Back to Top](#top)

<br />

<img src="./assets/footer-statusbar.svg" width="100%" alt="Anish Kumar Pandey — Terminal Status Bar" />

</div>
