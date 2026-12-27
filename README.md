<a name="top"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/masthead-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/masthead-light.svg" />
  <img alt="Anish Kumar Pandey — Local-First Systems" src="./assets/masthead-light.svg" width="100%" />
</picture>

<p align="center">
  <a href="https://anish.askjimmy.me">Portfolio</a> &nbsp;·&nbsp;
  <a href="https://askjimmy.me">AskJimmy</a> &nbsp;·&nbsp;
  <a href="https://expenseflow.askjimmy.me">ExpenseFlow</a> &nbsp;·&nbsp;
  <a href="https://huggingface.co/anish595/expenseflow-qwen2.5-3b-upi-hinglish">Hugging Face</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/anishpandey04">LinkedIn</a> &nbsp;·&nbsp;
  <a href="mailto:anishpandey595@gmail.com">Email</a>
</p>

---

## How I Build

- **Local-First & Honest** — Deterministic code handles what rules do best; cloud or GPU models step in only when they earn their latency.
- **Visual Restraint** — Clear typography, calm surfaces, and interfaces that explain themselves without noise.
- **Ship, Break, Refine** — Write automated checks, inspect real output, fix the rough edges, and keep the source readable.

---

## Selected Works

### 01 · AskJimmy
*Multi-Model AI Workspace · React 19, TypeScript, Cloudflare Workers, Dual-T4 GPU*

<p>
  <img src="./assets/askjimmy-hero.png" width="100%" alt="AskJimmy Multi-Model AI Workspace" />
</p>

A bring-your-own-key web workspace with clean markdown/math rendering, code export, a Cloudflare Worker API proxy, and an optional Kaggle Dual-T4 GPU backend. Built to keep prompts readable, keys isolated, and everyday debugging fast.

<details>
  <summary>View live walkthrough (GIF)</summary>
  <br />
  <img src="./assets/askjimmy-demo.gif" width="100%" alt="AskJimmy Demo Walkthrough" />
</details>

[Source](https://github.com/anishpandey595/jimmy-website-chatbot) &nbsp;·&nbsp; [Live App](https://askjimmy.me) &nbsp;·&nbsp; [Portfolio](https://anish.askjimmy.me)

---

### 02 · ExpenseFlow AI
*Voice-First Hinglish Expense Cockpit & Edge SLM · Flutter, Kotlin, Qwen2.5-3B QLoRA*

<p>
  <img src="./assets/expenseflow-showcase-trio.png" width="100%" alt="ExpenseFlow AI Showcase Trio" />
</p>

An offline-first personal finance app for Android combining deterministic Kotlin UPI/SMS notification parsing with natural Hinglish voice logging, editable multi-entry previews, and cycle budgets. The fine-tuned `Qwen2.5-3B-Instruct` extraction model (`q4_k_m` GGUF) is open for local testing with Ollama or `llama.cpp`.

> Core app: Private Beta · Edge SLM & dataset pipeline: Public on GitHub & Hugging Face.

<details>
  <summary>View live walkthrough (GIF)</summary>
  <br />
  <img src="./assets/expenseflow-demo.gif" width="100%" alt="ExpenseFlow AI Voice-to-Ledger Demo" />
</details>

[Public SLM Repo](https://github.com/anishpandey595/expenseflow-slm-finetune) &nbsp;·&nbsp; [Hugging Face Model](https://huggingface.co/anish595/expenseflow-qwen2.5-3b-upi-hinglish) &nbsp;·&nbsp; [Live Preview](https://expenseflow.askjimmy.me)

---

### 03 · Hybrid Abstention RAG
*Grounded Q&A Engine · FastAPI, BM25, FAISS / NumPy, Docker*

<table>
  <tr>
    <td width="50%"><img src="./assets/hybrid-rag-01-grounded-query.png" width="100%" alt="Grounded citation query" /></td>
    <td width="50%"><img src="./assets/hybrid-rag-03-abstention-gate.png" width="100%" alt="Abstention gate refusing unsupported query" /></td>
  </tr>
</table>

A retrieval-augmented Q&A service built around one rule: cite sources when the documents actually support an answer, and abstain cleanly instead of guessing when they do not. Pairs BM25 lexical search with dense vector scoring, Reciprocal Rank Fusion, a two-layer abstention gate, and zero-key extractive synthesis out of the box.

[Source](https://github.com/anishpandey595/hybrid-abstention-rag) &nbsp;·&nbsp; [Live API (Render free tier)](https://hybrid-abstention-rag.onrender.com)

---

### 04 · Release 04
*In Production · Upcoming Local-First AI System*

<p>
  <img src="./assets/project4-coming-soon.png" width="100%" alt="Release 04 Coming Soon" />
</p>

Currently in active engineering. Source code, benchmarks, and a full demo will publish here once verified.

---

## The Workshop Ledger

<table>
  <tr>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/anishpandey595/career-autopilot-jobscraper">Career Autopilot</a></strong><br />
      <sub>Python · SQLite · Apps Script</sub><br />
      Local-first job radar, 1-page ATS PDF generator, Google Drive/Sheets sync, and Gmail status tracker.
    </td>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/anishpandey595/langgraph-mcp-career-agent">LangGraph + MCP Career Agent</a></strong><br />
      <sub>LangGraph · MCP JSON-RPC · FastAPI</sub><br />
      Stateful multi-agent ATS workflow with confidence routing, human approval interrupts, and a custom 5-tool MCP server.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/anishpandey595/mia-desktop">Mia Desktop</a></strong><br />
      <sub>Python · PySide6 · Gemini Live</sub><br />
      Windows 2D desktop companion with bidirectional voice, WebRTC echo cancellation, and guarded UI automation.
    </td>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/anishpandey595/quick-shot">QuickShot</a></strong><br />
      <sub>C# · .NET Framework 4 · WinForms</sub><br />
      Instant 1-click and <code>Alt+Q</code> Windows screenshot utility with clipboard copy and zero background bloat.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/anishpandey595/ram-guard">RAM Guard</a></strong><br />
      <sub>Python · Win32 Tray · Tkinter</sub><br />
      Offline memory watchdog with threshold alerts and a 3-mode setup wizard for low-memory laptops.
    </td>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/anishpandey595/jimmy-ai-assistant">Jimmy AI Assistant</a></strong><br />
      <sub>Python · OpenCV · Vosk</sub><br />
      Earlier modular voice assistant exploring offline speech recognition and OpenCV face verification.
    </td>
  </tr>
</table>

---

<p align="center">
  <a href="https://anish.askjimmy.me">Portfolio</a> &nbsp;·&nbsp;
  <a href="https://huggingface.co/anish595/expenseflow-qwen2.5-3b-upi-hinglish">Hugging Face</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/anishpandey04">LinkedIn</a> &nbsp;·&nbsp;
  <a href="mailto:anishpandey595@gmail.com">Email</a>
</p>
<p align="center">
  <sub>Designed with restraint. Maintained by hand.</sub>
</p>
