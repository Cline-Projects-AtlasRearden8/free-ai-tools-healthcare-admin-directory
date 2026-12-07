# Free Local AI Tools for Healthcare Administration

**Freebies guide/directory compiling free local AI tools, prompts, and templates for healthcare administration tasks.**

*Education only, never medical advice.*

*LLC: Asdale Dynamics, LLC (formed Oct 2026, Indiana)*

*Copyright (c) 2026 Asdale Dynamics, LLC*

---

## Usage

Copy-paste these commands to get started:

```bash
# List all available tools
python3 -m ascale_tools --list

# Render a shift handover prompt with sample data
python3 -m ascale_tools --render '{"patient_notes": "Patient A post-op day 2, stable. Patient B new prescription Lisinopril 10mg daily."}'

# Render an insurance appeal prompt
python3 -m ascale_tools --render '{"appeal_input": "Patient X, denied claim CPT 99214, reason: lack of medical necessity. Justification: patient has chronic condition requiring ongoing treatment."}'
```

---

## Directory Overview

The guide is organized into four categories of healthcare administration tasks:

### 1. Shift Handover Summarization

Tools and prompts for generating concise, accurate shift handover summaries using local LLMs (Ollama, LM Studio, llama.cpp). All data stays on-premises — HIPAA-compliant by design.

- **Shift Handover Summarizer** — Generate concise handover summaries (under 300 words) organized by acuity. Includes current condition, new medications, wound care updates, and patient risks.
  - *Tool:* [Ollama](https://github.com/ollama/ollama)
  - *Local-only:* Yes | *HIPAA-compliant:* Yes

- **Paperwork Organizer** — Structure patient paperwork, insurance forms, and clinical documents using fillable prompt templates.
  - *Tool:* [LM Studio](https://github.com/lmstudio-ai/lm-studio)
  - *Local-only:* Yes | *HIPAA-compliant:* Yes

### 2. Paperwork Organization

Templates for organizing the administrative paperwork that fills healthcare facilities daily — from patient intake forms to clinical documentation.

- **Paperwork Organizer** — Organize patient paperwork into structured format with primary diagnosis, current medications, recent procedures, outstanding insurance items, and follow-up appointments.
  - *Tool:* [LM Studio](https://github.com/lmstudio-ai/lm-studio)
  - *Local-only:* Yes | *HIPAA-compliant:* Yes

### 3. Insurance Appeal Framing

Prompt templates to help frame insurance appeal letters for denied claims. Uses local LLMs so no patient data leaves the device.

- **Insurance Appeal Framer** — Write polite but firm appeal letters under 500 words, including patient name/ID, service date/CPT code, reason for denial, clinical necessity justification, and supporting documentation reference.
  - *Tool:* [llama.cpp](https://github.com/ggml-org/llama.cpp)
  - *Local-only:* Yes | *HIPAA-compliant:* Yes

### 4. Schedule Optimization

Prompt templates for optimizing healthcare staff schedules. Works offline with any local LLM. No calendar data sent to external services.

- **Schedule Optimizer** — Optimize staff schedules considering required skill mix, maximum hours per employee, preferred shift patterns, and coverage gaps. Output as table with employee, shift, and notes.
  - *Tool:* [Ollama GPT4All](https://github.com/abetlen/ollama-gpt4all)
  - *Local-only:* Yes | *HIPAA-compliant:* Yes

---

## Why This Directory Wins

- **Offline-first:** All tools work with local LLMs only. Patient data never leaves your device — critical for HIPAA compliance.
- **Beginner-friendly:** Ready-to-copy prompt templates require no coding skill. Copy, paste, and run with your local LLM.
- **Free & open-source:** No per-user subscription costs. Run on consumer-grade hardware (laptop or small server).
- **Category-specific:** Organized by concrete healthcare administration tasks, not generic AI prompts.
- **Privacy-preserving:** By design, no sensitive patient data is ever transmitted to cloud APIs.

---

## Local LLM Setup (Copy-Paste)

If you don't have a local LLM installed yet, here are the copy-paste setup commands for the most popular options:

### Ollama (recommended, easiest install)

```bash
# macOS / Linux
curl -fsSL https://ollama.ai/install.sh | sh

# Then pull a model
ollama pull llama2

# Or a smaller, faster model
ollama pull mistral
```

### LM Studio

1. Download from [lmstudio.ai](https://lmstudio.ai)
2. Install and open the app
3. Search "Llama 2" or "Mistral" in the model browser
4. Click "Download" and start using prompts from this directory

### llama.cpp

```bash
# Clone and build
git clone https://github.com/ggml-org/llama.cpp.git
cd llama.cpp
make

# Or use pre-built binaries from the releases page
```

---

## Privacy & HIPAA Compliance

All tools in this directory are designed with privacy as the default:

- **No cloud required:** All prompt rendering and LLM execution happens on your local machine
- **No data transmission:** Patient data stays on-premises. Prompt templates are designed to work with minimal or no patient identifiers in the prompt itself.
- **Local deployment:** Run on a laptop, desktop, or small server in your facility's network

The guide is education-only and does not provide medical advice. Always verify AI-generated content with clinical standards and facility protocols.

---

## Documentation References

- [Getting Started Guide](docs/getting-started.md) — 1000+ words, setup and local LLM installation
- [Privance & Compliance Guide](docs/privacy-guide.md) — 1000+ words, HIPAA considerations and local-first workflows
- [Contributing & Updates](docs/contributing.md) — 500+ words, how to add new tools and keep the directory current

---

## License

This project is licensed under the MIT License.

*Copyright (c) 2026 Asdale Dynamics, LLC*

See [LICENSE](LICENSE) for full text.