"""Write the skills and commands from Feen's catalog (assistant-tools.json, exported by feen-api).

    python scripts/generate.py --source path/to/assistant-tools.json [--check]

The skills match the ones Feen's MCP server serves (skill://feen-<topic>/SKILL.md).
"""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def skill(guide: dict, instructions: str) -> tuple[str, str]:
    name = "feen-" + guide["id"].replace("_", "-")
    description = (
        f"{guide['title']} in Feen: which Feen tools to call and how to read their results. "
        "Use it before answering about this topic from Feen's data."
    )
    text = (
        f"---\nname: {name}\ndescription: {json.dumps(description, ensure_ascii=False)}\n---\n"
        f"# {guide['title']}\n\n{instructions}\n\n{guide['text']}\n"
    )
    return f"skills/{name}/SKILL.md", text


def command(prompt: dict) -> tuple[str, str]:
    names = [argument["name"] for argument in prompt["arguments"]]
    body = prompt["text"]
    for name in names:
        body = body.replace("{" + name + "}", "$ARGUMENTS")
    front = [f"description: {json.dumps(prompt['description'], ensure_ascii=False)}"]
    if names:
        hint = " ".join(f"<{a['name']}>" for a in prompt["arguments"])
        front.append(f"argument-hint: {json.dumps(hint, ensure_ascii=False)}")
    header = "\n".join(front)
    return f"commands/{prompt['id'].replace('_', '-')}.md", f"---\n{header}\n---\n{body}\n"


def files(spec: dict) -> dict[str, str]:
    out = dict(skill(guide, spec["x-feen-instructions"]) for guide in spec["x-feen-guides"])
    out.update(command(prompt) for prompt in spec["x-feen-prompts"])
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    wanted = files(json.loads(args.source.read_text(encoding="utf-8")))
    present = {
        str(p.relative_to(ROOT)): p.read_text(encoding="utf-8")
        for folder in ("skills", "commands")
        for p in (ROOT / folder).rglob("*.md")
    }
    if args.check:
        drift = sorted(set(wanted) ^ set(present) | {k for k in wanted if present.get(k) != wanted[k]})
        for path in drift:
            print(f"out of date: {path}")
        return 1 if drift else 0
    for path in set(present) - set(wanted):
        (ROOT / path).unlink()
    for path, text in wanted.items():
        target = ROOT / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    print(f"wrote {len(wanted)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
