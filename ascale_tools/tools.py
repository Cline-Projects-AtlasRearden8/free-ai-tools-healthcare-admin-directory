"""Concrete tool utilities for the free healthcare admin AI directory.

Run: python -m ascale_tools --list
or: python -m ascale_tools --prompt shift_handover
"""

HEALTHCARE_ADMIN_TOOLS = {
    "shift_handover": {
        "name": "Shift Handover Summarizer",
        "description": "A local LLM prompt template for generating concise shift handover summaries. "
                       "Works with Ollama, LM Studio, or any local LLM supporting template-based prompts.",
        "category": "shift handover summarization",
        "prompt_template": """Generate a shift handover summary for the following patients. 
Keep it concise (under 300 words), organized by acuity, and include: 
- Current condition and vitals if available
- New medications or changes
- Wound care or treatment updates
- Patient concerns or flagged risks

Patients:
{{patient_notes}}
""",
        "tool_url": "https://github.com/ollama/ollama",
        "local_only": True,
        "hipaa_compliant": True,
    },
    "paperwork": {
        "name": "Paperwork Organizer",
        "description": "Template for organizing patient paperwork, insurance forms, and clinical documents "
                       "using a local-first approach with fillable prompt templates.",
        "category": "paperwork organization",
        "prompt_template": """Organize the following patient paperwork into a structured format:
- Primary diagnosis
- Current medications (name, dose, frequency)
- Recent procedures or treatments
- Outstanding insurance items
- Follow-up appointments

Input:
{{paperwork_input}}
""",
        "tool_url": "https://github.com/lmstudio-ai/lm-studio",
        "local_only": True,
        "hipaa_compliant": True,
    },
    "insurance_appeal": {
        "name": "Insurance Appeal Framer",
        "description": "A prompt template to help frame insurance appeal letters for denied claims. "
                       "Uses local LLMs so no patient data leaves the device.",
        "category": "insurance appeal framing",
        "prompt_template": """Write a polite but firm insurance appeal letter for the following denied claim. 
Include:
- Patient name and ID
- Service date and CPT code
- Reason for denial (as stated by insurer)
- Clinical necessity justification
- Supporting documentation reference

Keep it under 500 words, professional tone, no speculative language.

Claim details:
{{appeal_input}}
""",
        "tool_url": "https://github.com/ggml-org/llama.cpp",
        "local_only": True,
        "hipaa_compliant": True,
    },
    "schedule_optimization": {
        "name": "Schedule Optimizer",
        "description": "Prompt template for optimizing healthcare staff schedules. "
                       "Works offline with any local LLM. No calendar data sent to external services.",
        "category": "schedule optimization",
        "prompt_template": """Optimize the following staff schedule for the upcoming week. Consider:
- Required skill mix per shift
- Maximum hours per employee (per policy)
- Preferred shift patterns
- Coverage gaps and overlap needs

Output format: table with employee, shift, and notes.

Current schedule:
{{schedule_input}}
""",
        "tool_url": "https://github.com/abetlen/ollama-gpt4all",
        "local_only": True,
        "hipaa_compliant": True,
    },
}


def list_tools_by_category():
    """Return tools grouped by category."""
    grouped = {}
    for key, tool in HEALTHCARE_ADMIN_TOOLS.items():
        cat = tool["category"]
        grouped.setdefault(cat, []).append(tool)
    return grouped


def get_prompt_template(category):
    """Return the prompt template for a given category."""
    tool = HEALTHCARE_ADMIN_TOOLS.get(category)
    return tool["prompt_template"] if tool else None


def list_all():
    """Return all tools formatted for display."""
    grouped = list_tools_by_category()
    lines = []
    for category, tools in sorted(grouped.items()):
        lines.append(f"## {category.replace('_', ' ').title()}")
        for t in tools:
            lines.append(f"- **{t['name']}**: {t['description']}")
            lines.append(f"  *Local-only:* {t['local_only']} | *HIPAA-compliant:* {t['hipaa_compliant']}")
            lines.append(f"  Tool: {t['tool_url']}")
        lines.append("")
    return "\n".join(lines)


def render_prompt(category, data):
    """Render a prompt template with the given data dict."""
    template = get_prompt_template(category)
    if template is None:
        raise ValueError(f"Unknown category: {category}")
    return template.format(**data)