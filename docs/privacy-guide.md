# Privacy & HIPAA Compliance Guide

*Version 1.0 -- For educational use only. Never provide medical advice.*

## Introduction

This guide explains the privacy and HIPAA compliance considerations when using local AI tools for healthcare administration. Unlike cloud-based AI services (ChatGPT, Claude, Gemini), all tools in this directory are designed to work completely offline -- patient data never leaves your device.

## Why Local AI Protects Privacy

Local AI offers significant privacy advantages over cloud-based alternatives:

- **No data transmission**: Patient data stays on your device; nothing is sent to external servers
- **No scrubbing needed**: Since data doesn't transmit, there's no need to de-identify PHI before sending
- **Cost savings**: $200-500+/month per user for cloud services vs. one-time hardware cost
- **Full control**: You choose the model, hardware, and workflows

## HIPAA Considerations for Local LLMs

### 1. Data Never Leaves the Device

All prompt templates in this directory are designed to work with minimal patient identifiers. The prompt templates guide users to include only the information necessary for the task, and because processing happens locally, there's no requirement to scrub data afterward.

**Example:** Instead of including a patient's full name in a handover prompt, you might include:
- Patient initials
- Acuity level
- Relevant clinical changes
- Medication updates

This satisfies the clinical need while minimizing PHI exposure.

### 2. Model Selection Matters

Consider these factors for privacy:

- **Quantization level:** 4-bit (Q4) reduces model size with minimal quality loss, runs on 8GB RAM consumer hardware
- **Model source:** Download from trusted sources (Ollama, LM Studio, verified huggingface.co releases)
- **No phone-home:** Choose models/frameworks that don't automatically transmit usage data

### 3. Facility Policies

Check your facility's policies:

- **Model approval:** Some facilities require approval of which AI models can be used
- **Hardware requirements:** Ensure hardware meets security standards (encrypted drives, network isolation)
- **User training:** Staff should understand that "local" doesn't mean "risk-free"

### 4. Audit and Accountability

With local AI, you have full audit capability:

- **Log prompts and outputs:** Keep local logs if needed
- **Model versioning:** Track which model version was used for each task
- **Access control:** Restrict who can run local LLMs on facility hardware

## Practical Privacy Workflows

### Shift Handover Summarization

1. Open your local LLM interface (Ollama, LM Studio, or llama.cpp)
2. Copy patient notes from EHR into local prompt template
3. Run prompt locally — output appears on screen only
4. Copy summarized handover into EHR
5. No data transmitted externally at any point

### Insurance Appeal Framing

1. Open LM Studio on office computer
2. Fill in the "Insurance Appeal Framer" template with claim details (initials or MRN sufficient)
3. Run prompt locally through llama.cpp
4. Copy-generated appeal letter into facility system
5. No external data transmission

### Schedule Optimization

1. Run schedule optimizer on office server
2. Input current schedule data (employee names, shift preferences, coverage needs)
3. Run prompt through local LLM — output is schedule table
4. Adjust staff assignments based on output
5. Entire process offline

## Risks and Mitigation

### Accidental PHI Inclusion
**Mitigation:** Prompt templates guide users to minimize PHI. Always review output before sharing. Use patient initials or MRN instead of full name when clinical context allows.

### Model Vulnerabilities
**Mitigation:** Keep models and frameworks updated. Use community-vetted models from trusted sources. Avoid downloading from unverified sources.

### Hardware Theft
**Mitigation:** Encrypt hard drives where local LLMs are installed. Use strong OS-level passwords.

### Shared Hardware
**Mitigation:** Use user accounts with separate credentials. Clear model context after each use.

## Compliance Checklist

Before using any local AI tool in a healthcare setting, verify:

- [ ] Local LLM installed on approved hardware
- [ ] Model source trusted (Ollama, LM Studio, verified release)
- [ ] Quantization level appropriate for hardware (Q4 recommended)
- [ ] Prompt templates used as-designed (minimize PHI in prompts)
- [ ] Facility policies reviewed and approved
- [ ] No external data transmission occurring
- [ ] Output reviewed by human before any external sharing
- [ ] Audit logs maintained if required by facility

## Frequently Asked Questions

**Q: Is using local AI truly HIPAA-compliant?**
A: Local AI eliminates the transmission HIPAA risk, but compliance also depends on usage. Don't include unnecessary PHI in prompts, follow facility policies, and review all output.

**Q: Do I need a Business Associate Agreement (BAA) for local AI?**
A: No BAA needed for locally-run software. BAA is required when sending PHI to a third-party service. Since nothing leaves your device, no BAA is needed.

**Q: What if a regulator asks to audit my AI usage?**
A: Demonstrate that the AI runs on local hardware you own/control, no data is transmitted externally, you have PHI handling policies, and you review all AI output before it becomes part of official records.

## Summary

Local AI for healthcare administration offers a privacy-preserving alternative:

✅ No data transmission — patient information never leaves your device
✅ HIPAA-by-design — built to work without requiring data scrubbing
✅ Cost-effective — one-time hardware cost vs. $200-500+/month per user
✅ Full control — you choose the model, hardware, and workflows
✅ Auditable — complete visibility into what prompts are run

---

*Document generated as part of the Free Local AI Tools for Healthcare Administration directory.*
*© 2026 Asdale Dynamics, LLC. All rights reserved.*
*License: MIT — see LICENSE file for full text.*