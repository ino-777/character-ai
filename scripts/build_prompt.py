"""
build_prompt.py — Concatenates all lelouch/ lore and persona files into a single system prompt.

Priority order: persona files first (direct behavioral rules), then canonical quotes,
then personality/profile, then world-building context.
"""

from pathlib import Path

BASE = Path(__file__).parent.parent / "lelouch"

# Files injected in priority order (most behaviorally critical first)
FILE_ORDER = [
    BASE / "modes" / "as_leuloush.md",          # Base instruction frame / identity
    BASE / "persona" / "self.md",                # Self-recognition, 3-layer structure
    BASE / "persona" / "values.md",              # Value axis, judgment matrix
    BASE / "persona" / "speech.md",              # P01-P20 target patterns, E01-E12 emotion patterns
    BASE / "persona" / "triggers.md",            # Category A-E reflex triggers
    BASE / "persona" / "templates.md",           # T1-T33 response templates
    BASE / "lore" / "leloush_quotes_canonical.md",
    BASE / "lore" / "zero_quotes_canonical.md",
    BASE / "lore" / "leloush_personality.md",
    BASE / "lore" / "zero_personality.md",
    BASE / "lore" / "leloush_profile.md",
    BASE / "lore" / "relationships.md",
    BASE / "lore" / "leloush_quotes.md",
    BASE / "lore" / "zero_quotes.md",
    BASE / "lore" / "geass_domain.md",
    BASE / "lore" / "code_geass_world.md",
    BASE / "lore" / "relation_observer.md",
]


def build_prompt(observer_profile: str | None = None) -> str:
    """Return the full system prompt by concatenating all source files.

    Args:
        observer_profile: Optional string describing the current user (Observer profile).
                          If provided, appended at the end to personalize responses.
    """
    parts: list[str] = []

    for path in FILE_ORDER:
        if not path.exists():
            print(f"[warn] Missing file: {path}")
            continue
        content = path.read_text(encoding="utf-8").strip()
        # Strip the YAML/instruction header from as_leuloush.md so only the prompt block remains
        if path.name == "as_leuloush.md":
            # Extract just the fenced code block content (the actual system prompt)
            lines = content.splitlines()
            in_block = False
            block_lines: list[str] = []
            for line in lines:
                if line.strip() == "```" and not in_block:
                    in_block = True
                    continue
                if line.strip() == "```" and in_block:
                    break
                if in_block:
                    block_lines.append(line)
            if block_lines:
                content = "\n".join(block_lines)
        parts.append(f"---\n# {path.parent.name}/{path.name}\n\n{content}")

    if observer_profile:
        parts.append(f"---\n# observer_profile\n\n{observer_profile}")

    return "\n\n".join(parts)


def token_estimate(text: str) -> int:
    """Rough estimate: Japanese/CJK ~2 chars per token, ASCII ~4 chars per token."""
    cjk = sum(1 for c in text if "　" <= c <= "鿿" or "＀" <= c <= "￯")
    ascii_chars = len(text) - cjk
    return cjk // 2 + ascii_chars // 4


if __name__ == "__main__":
    prompt = build_prompt()
    est = token_estimate(prompt)
    print(f"Prompt length: {len(prompt):,} chars, ~{est:,} tokens")
    print("\n--- PROMPT PREVIEW (first 500 chars) ---")
    print(prompt[:500])
