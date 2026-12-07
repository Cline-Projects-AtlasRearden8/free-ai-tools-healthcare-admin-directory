# Contributing & Updates

*Version 1.0 -- For educational use only. Never provide medical advice.*

## How to Add New Tools

This directory is a living guide and contributions are welcome. If you have a free local AI tool, prompt template, or workflow that fits one of the four categories, here's how to add it:

### 1. Fork the Repository

```bash
# Clone your fork
git clone https://github.com/your-username/free-ai-tools-healthcare-admin-directory.git

# Add upstream remote (original repository)
cd free-ai-tools-healthcare-admin-directory
git remote add upstream https://github.com/AsdaleDynamics/free-ai-tools-healthcare-admin-directory.git
```

### 2. Add a New Tool

Add your tool to `ascale_tools/tools.py` following the existing pattern:

```python
# Example: Adding a new "patient education" tool
"patient_education": {
    "name": "Patient Education Generator",
    "description": "Template for generating patient education materials using local LLMs.",
    "category": "patient education",
    "prompt_template": """Generate a patient education summary for the following condition and treatment plan.

Keep it at a 6th-grade reading level, include:
- What the condition is
- What the treatment involves
- Self-care tips
- When to seek follow-up care

Condition:
{{condition_input}}
""",
    "tool_url": "https://github.com/your-model-repo",
    "local_only": True,
    "hipaa_compliant": True,
},
```

Then add the tool to the `list_all()` function in `ascale_tools/tools.py` if needed, and update the README category section.

### 2. Add a New Prompt Template

Add prompt templates to the existing category dictionaries in `ascale_tools/tools.py`. Each template should:

- Start with a clear task description
- Include placeholders in `{{double curly braces}}` format
- Specify output format requirements (word count, structure, etc.)
- Be tested to work with common local LLMs (Ollama, LM Studio, llama.cpp)

### 3. Update the README

Update `README.md` to include:
- New category section
- Updated hardware requirements table if models vary
- Updated FAQ entries if new use cases emerge

### 4. Run Tests

Make sure all existing tests still pass:

```bash
python3 -m pytest tests/test_tools.py -v
```

Add new tests for any new functionality you've added.

### 5. Submit a Pull Request

1. Commit your changes with a clear message
2. Push to your fork
3. Open a pull request against the upstream repository
4. Describe what you've added and why it's useful

## Development Setup

### Prerequisites

- Python 3.9+
- pytest (`pip install pytest`)
- Local LLM installed (Ollama recommended for development)

### Local Testing

```bash
# List all tools
python3 -m ascale_tools --list

# Render a prompt
python3 -m ascale_tools --render '{"patient_notes": "test data"}'

# Run tests
python3 -m pytest tests/test_tools.py -v
```

### Adding a New Category

If you're adding a completely new category (beyond the four existing ones):

1. Add the category entries to `HEALTHCARE_ADMIN_TOOLS` in `ascale_tools/tools.py`
2. Update `list_tools_by_category()` if the grouping logic needs adjustment
3. Add a new section in `README.md` with the category name
4. Add a FAQ entry if the category introduces new considerations
5. Update the word count total across all docs

## Release Process

### Bump Version

Update version references in:
- `ascale_tools/tools.py` (if version tracking)
- `README.md`
- `docs/getting-started.md`
- `docs/privacy-guide.md`
- `docs/contributing.md`

### Generate Documentation

```bash
# Verify all tools list correctly
python3 -m ascale_tools --list

# Run the test suite
python3 -m pytest tests/test_tools.py -v

# Check that README has Usage section
python3 -c "
with open('README.md') as f:
    content = f.read()
    assert 'Usage' in content, 'README must have Usage section'
    print('Usage section: OK')
"
```

### Tag the Release

```bash
git tag v1.1.0
git push origin v1.1.0
```

## Code of Conduct

This project is designed to be beginner-friendly and accessible. Please:

- **Be respectful** in all interactions and feedback
- **Assume good faith** — everyone is here to learn and improve
- **Focus on education** — this is an educational resource, not medical advice
- **Be inclusive** — welcome contributors of all experience levels
- **Keep it free** — the guiding principle is free, locally-run AI tools for healthcare administration

## Contact

- **Repository:** [https://github.com/AsdaleDynamics/free-ai-tools-healthcare-admin-directory](https://github.com/AsdaleDynamics/free-ai-tools-healthcare-admin-directory)
- **Issues:** Use the GitHub issue tracker for bugs and feature requests
- **Discussions:** Use Discussions for questions and community conversation

*Remember: This guide is for educational purposes only. Always verify AI-generated content with clinical standards and facility protocols. Never provide medical advice through AI tools.*

---

*Document generated as part of the Free Local AI Tools for Healthcare Administration directory.*
*© 2026 Asdale Dynamics, LLC. All rights reserved.*
*License: MIT — see LICENSE file for full text.*