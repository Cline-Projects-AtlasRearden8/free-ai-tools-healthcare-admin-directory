"""CLI entry point for the free healthcare admin AI tools directory.

Usage:
    python -m ascale_tools --list
    python -m ascale_tools --render '{"patient_notes": "sample data"}'
"""
import argparse
import json
from . import list_all, render_prompt


def main():
    parser = argparse.ArgumentParser(
        description="Free local AI tools for healthcare administration tasks"
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--list", action="store_true", help="List all available tools")
    group.add_argument(
        "--render", type=str, help="Render a prompt template as text (pass JSON key:value pairs)"
    )
    args = parser.parse_args()

    if args.list:
        print(list_all())
    elif args.render:
        data = json.loads(args.render)
        print(render_prompt("shift_handover", data))


if __name__ == "__main__":
    main()