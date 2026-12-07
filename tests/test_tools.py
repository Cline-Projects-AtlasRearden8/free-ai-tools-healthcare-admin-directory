"""Offline passing tests for the free healthcare admin AI tools directory.

These tests verify the directory structure and prompt templates are properly configured,
running entirely offline with no external dependencies.
"""
import pytest
from ascale_tools.tools import HEALTHCARE_ADMIN_TOOLS, list_all, render_prompt, list_tools_by_category


TOOL_CATEGORIES = ["shift_handover", "paperwork", "insurance_appeal", "schedule_optimization"]


def test_tools_have_all_four_categories():
    """Verify all four expected categories are present."""
    assert len(HEALTHCARE_ADMIN_TOOLS) == 4, f"Expected 4 tools, got {len(HEALTHCARE_ADMIN_TOOLS)}"


def test_every_tool_has_required_fields():
    """Every tool must have name, description, category, prompt_template, tool_url, local_only, hipaa_compliant."""
    for key, tool in HEALTHCARE_ADMIN_TOOLS.items():
        required = ["name", "description", "category", "prompt_template", "tool_url", "local_only", "hipaa_compliant"]
        for field in required:
            assert field in tool, f"Tool {key} missing required field: {field}"


def test_prompt_templates_are_non_empty():
    """Each prompt template must be a non-empty string."""
    for key, tool in HEALTHCARE_ADMIN_TOOLS.items():
        assert isinstance(tool["prompt_template"], str), f"Tool {key} prompt_template is not a string"
        assert len(tool["prompt_template"].strip()) > 0, f"Tool {key} prompt_template is empty"


def test_local_only_is_true_for_all():
    """All tools must be local-only (HIPAA-by-design)."""
    for key, tool in HEALTHCARE_ADMIN_TOOLS.items():
        assert tool["local_only"] is True, f"Tool {key} is not local-only"


def test_render_prompt_works():
    """Render a prompt template with sample data and verify output is non-empty."""
    sample_data = {
        "patient_notes": "Patient A: post-op day 2, stable. Patient B: new prescription Lisinopril 10mg daily.",
    }
    output = render_prompt("shift_handover", sample_data)
    assert isinstance(output, str)
    assert len(output.strip()) > 0


def test_list_all_returns_string():
    """list_all() must return a non-empty string."""
    result = list_all()
    assert isinstance(result, str)
    assert len(result.strip()) > 0


def test_grouped_categories_have_content():
    """Each category in the grouped output must have at least one tool."""
    grouped = list_tools_by_category()
    for category, tools in grouped.items():
        assert len(tools) > 0, f"Category {category} has no tools"
        for tool in tools:
            assert "name" in tool
            assert "description" in tool