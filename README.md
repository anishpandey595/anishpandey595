<a name="top"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/masthead-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/masthead-light.svg" />
  <img alt="Anish Kumar Pandey — Local-First AI Systems" src="./assets/masthead-light.svg" width="100%" />
</picture>

<p align="center">
  <a href="https://anish.askjimmy.me"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-portfolio-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-portfolio-light.svg" /><img alt="Portfolio" src="./assets/nav-portfolio-light.svg" height="32" /></picture></a>&nbsp;&nbsp;
  <a href="https://askjimmy.me"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-askjimmy-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-askjimmy-light.svg" /><img alt="AskJimmy" src="./assets/nav-askjimmy-light.svg" height="32" /></picture></a>&nbsp;&nbsp;
  <a href="https://expenseflow.askjimmy.me"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-expenseflow-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-expenseflow-light.svg" /><img alt="ExpenseFlow" src="./assets/nav-expenseflow-light.svg" height="32" /></picture></a>&nbsp;&nbsp;
  <a href="https://huggingface.co/anish595/expenseflow-qwen2.5-3b-upi-hinglish"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-huggingface-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-huggingface-light.svg" /><img alt="Hugging Face" src="./assets/nav-huggingface-light.svg" height="32" /></picture></a>&nbsp;&nbsp;
  <a href="https://www.linkedin.com/in/anishpandey04"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-linkedin-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-linkedin-light.svg" /><img alt="LinkedIn" src="./assets/nav-linkedin-light.svg" height="32" /></picture></a>&nbsp;&nbsp;
  <a href="mailto:anishpandey595@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-email-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-email-light.svg" /><img alt="Email" src="./assets/nav-email-light.svg" height="32" /></picture></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/systems-flow-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/systems-flow-light.svg" />
  <img alt="Local-First Systems Architecture Map" src="./assets/systems-flow-light.svg" width="100%" />
</picture>

---

## Selected Works

### 01 · AskJimmy — Uncensored Multi-Model AI Workspace
*React 19 · TypeScript · Cloudflare Workers · Kaggle Dual-T4 GPU*

<img src="./assets/askjimmy-hero.png" width="100%" alt="AskJimmy Workspace" />

Switching between providers usually means juggling tabs, losing chat history, or paying for wrappers that hide what is happening underneath. AskJimmy keeps everything in one clean bring-your-own-key interface—complete with fast math and code rendering, client-side PDF export, a thin Cloudflare Worker proxy, and an optional Dual-T4 GPU backend for open-weight models.

<details>
  <summary>Watch walkthrough (GIF)</summary>
  <br />
  <img src="./assets/askjimmy-demo.gif" width="100%" alt="AskJimmy Walkthrough" />
</details>

[Source](https://github.com/anishpandey595/jimmy-website-chatbot) &nbsp;·&nbsp; [Try Live at askjimmy.me](https://askjimmy.me)

---

### 02 · Mia Desktop — Bilingual Hindi & English Voice Companion
*Python · PySide6 Fluent UI · Gemini Live · WebRTC AEC3 · Sherpa-ONNX*

<img src="./assets/mia-desktop-hero.png" width="100%" alt="Mia Desktop Studio and 2D Companion" />

Desktop assistants usually break the moment music is playing on your speakers or you switch casually between English and Hindi mid-sentence. Mia pairs system-wide WebRTC AEC3 echo cancellation with a local `"Hey Mia"` wake word, bidirectional Gemini Live voice, and guarded Windows UI automation that can open apps, write notes, and stop instantly on `Esc`.

<details>
  <summary>Watch bilingual voice & Notepad control walkthrough (captioned GIF)</summary>
  <br />
  <img src="./assets/mia-desktop-demo.gif" width="100%" alt="Mia Desktop Bilingual Demo" />
</details>

[Source & Releases](https://github.com/anishpandey595/mia-desktop)

---

### 03 · ExpenseFlow AI & Edge SLM — Voice-First Personal Finance
*Flutter · Kotlin · Qwen2.5-3B QLoRA (`q4_k_m` GGUF)*

<img src="./assets/expenseflow-showcase-trio.png" width="100%" alt="ExpenseFlow AI Showcase" />

Manual expense trackers die after three days because typing every ₹20 chai or UPI debit feels like homework. ExpenseFlow parses bank/UPI notifications locally in Kotlin and lets you log expenses naturally in Hinglish (`"metro 200 aur chai 20"`) with an editable preview before anything hits your ledger. While the mobile app stays in private beta, the fine-tuned `Qwen2.5-3B` extraction model and dataset pipeline are open to run locally via Ollama or `llama.cpp`.

<details>
  <summary>Watch voice-to-ledger walkthrough (GIF)</summary>
  <br />
  <img src="./assets/expenseflow-demo.gif" width="100%" alt="ExpenseFlow Voice-to-Ledger Demo" />
</details>

[Public SLM Repo](https://github.com/anishpandey595/expenseflow-slm-finetune) &nbsp;·&nbsp; [Hugging Face Model](https://huggingface.co/anish595/expenseflow-qwen2.5-3b-upi-hinglish) &nbsp;·&nbsp; [App Preview](https://expenseflow.askjimmy.me)

---

### 04 · Hybrid Abstention RAG — Citation-Grounded Q&A Engine
*FastAPI · BM25 · FAISS / NumPy · Docker*

<table>
  <tr>
    <td width="50%"><img src="./assets/hybrid-rag-01-grounded-query.png" width="100%" alt="Grounded Citation Query" /></td>
    <td width="50%"><img src="./assets/hybrid-rag-03-abstention-gate.png" width="100%" alt="Abstention Gate Refusing Unsupported Query" /></td>
  </tr>
</table>

Standard RAG demos look great until someone asks a question that isn't in the documents—and the model cheerfully invents a plausible answer. This engine combines BM25 lexical matching with dense vectors and a two-layer abstention gate so it cites exact passages when evidence is solid, blocks prompt injections, and refuses cleanly when the answer simply isn't there.

[Source](https://github.com/anishpandey595/hybrid-abstention-rag) &nbsp;·&nbsp; [Live Demo (Render Free Tier)](https://hybrid-abstention-rag.onrender.com)

---

## The Workshop Ledger

<table>
  <tr>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/anishpandey595/langgraph-mcp-career-agent">LangGraph + MCP Career Agent</a></strong><br />
      <sub>LangGraph · Custom MCP JSON-RPC · FastAPI</sub><br />
      Stateful multi-agent ATS workflow with confidence routing, human approval interrupts, and a 5-tool MCP server that runs zero-key on CPU.
    </td>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/anishpandey595/career-autopilot-jobscraper">Career Autopilot</a></strong><br />
      <sub>Python · SQLite · Google Apps Script</sub><br />
      Local-first job radar, single-page ATS PDF generator, two-way Sheets/Drive sync, and Gmail reply tracking tuned for everyday consumer laptops.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/anishpandey595/quick-shot">QuickShot</a></strong><br />
      <sub>C# · .NET Framework 4 · WinForms</sub><br />
      A ~32 KB native Windows screenshot tool: one click or <code>Alt+Q</code> copies to clipboard and saves a crisp PNG with zero background bloat.
    </td>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/anishpandey595/ram-guard">RAM Guard</a></strong><br />
      <sub>Python · Windows Tray · Tkinter</sub><br />
      Offline Windows memory watchdog with a 3-mode setup wizard that trims idle launchers while protecting your editors and browsers.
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
  <sub>Designed with restraint. Built to run on real hardware.</sub>
</p>
