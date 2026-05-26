"""
MiMo Code - AI Code Assistant powered by Xiaomi MiMo
CLI tool that reviews, explains, and refactors code using MiMo.
"""

import os
import sys
import argparse
from pathlib import Path

from openai import OpenAI
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.syntax import Syntax

load_dotenv()

# ── Config ──────────────────────────────────────────────────────────
API_KEY = os.getenv("MIMO_API_KEY", "")
BASE_URL = os.getenv("MIMO_BASE_URL", "https://api.xiaomimo.com/v1")
MODEL = os.getenv("MIMO_MODEL", "mimopro/mimo-v2.5")

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)
console = Console()

# ── Prompts ─────────────────────────────────────────────────────────
PROMPTS = {
    "review": (
        "You are an expert code reviewer. Analyze the following code for:\n"
        "1. Bugs and potential issues\n"
        "2. Security vulnerabilities\n"
        "3. Performance concerns\n"
        "4. Code style and best practices\n"
        "5. Suggested improvements\n\n"
        "Provide a structured review with severity ratings (🔴 Critical, 🟡 Warning, 🔵 Info).\n\n"
        "Code:\n```{lang}\n{code}\n```"
    ),
    "explain": (
        "You are a patient programming teacher. Explain the following code in detail:\n"
        "1. What the code does overall\n"
        "2. Line-by-line walkthrough of key parts\n"
        "3. Data flow and control flow\n"
        "4. Any notable patterns or techniques used\n\n"
        "Code:\n```{lang}\n{code}\n```"
    ),
    "refactor": (
        "You are a senior software engineer. Refactor the following code to be:\n"
        "1. More readable and maintainable\n"
        "2. More efficient where possible\n"
        "3. Following best practices and design patterns\n"
        "4. Better documented with clear comments\n\n"
        "Return ONLY the refactored code inside a code block, followed by a brief explanation of changes.\n\n"
        "Code:\n```{lang}\n{code}\n```"
    ),
}


def detect_language(filepath: str) -> str:
    """Detect language from file extension."""
    ext = Path(filepath).suffix.lower()
    lang_map = {
        ".py": "python", ".js": "javascript", ".ts": "typescript",
        ".java": "java", ".cpp": "cpp", ".c": "c", ".go": "go",
        ".rs": "rust", ".rb": "ruby", ".php": "php", ".swift": "swift",
        ".kt": "kotlin", ".sh": "bash", ".sql": "sql", ".html": "html",
        ".css": "css", ".tsx": "tsx", ".jsx": "jsx",
    }
    return lang_map.get(ext, "text")


def read_code(filepath: str | None) -> str:
    """Read code from file or stdin."""
    if filepath:
        path = Path(filepath)
        if not path.exists():
            console.print(f"[red]Error: File '{filepath}' not found.[/red]")
            sys.exit(1)
        return path.read_text(encoding="utf-8")
    # Read from stdin
    if not sys.stdin.isatty():
        return sys.stdin.read()
    console.print("[red]Error: Provide a file path or pipe code via stdin.[/red]")
    sys.exit(1)


def call_mimo(prompt: str) -> str:
    """Call MiMo API and return response."""
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=4096,
        )
        return response.choices[0].message.content
    except Exception as e:
        console.print(f"[red]API Error: {e}[/red]")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        prog="mimo-code",
        description="🤖 MiMo Code - AI Code Assistant powered by Xiaomi MiMo",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  mimo-code review src/app.py\n"
            "  mimo-code explain lib/utils.js\n"
            "  cat main.py | mimo-code refactor\n"
        ),
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Review command
    review_p = subparsers.add_parser("review", help="Review code for issues")
    review_p.add_argument("file", nargs="?", help="Source file to review")

    # Explain command
    explain_p = subparsers.add_parser("explain", help="Explain code in detail")
    explain_p.add_argument("file", nargs="?", help="Source file to explain")

    # Refactor command
    refactor_p = subparsers.add_parser("refactor", help="Suggest refactored code")
    refactor_p.add_argument("file", nargs="?", help="Source file to refactor")

    args = parser.parse_args()

    if not API_KEY:
        console.print("[red]Error: Set MIMO_API_KEY in .env or environment.[/red]")
        sys.exit(1)

    code = read_code(getattr(args, "file", None))
    lang = detect_language(getattr(args, "file", "") or "text")
    prompt = PROMPTS[args.command].format(lang=lang, code=code)

    with console.status(f"[bold green]MiMo is analyzing your code ({args.command})..."):
        result = call_mimo(prompt)

    # Display result
    title = {"review": "📋 Code Review", "explain": "📖 Code Explanation", "refactor": "🔧 Refactored Code"}
    console.print()
    console.print(Panel(Markdown(result), title=title[args.command], border_style="cyan", padding=(1, 2)))


if __name__ == "__main__":
    main()
