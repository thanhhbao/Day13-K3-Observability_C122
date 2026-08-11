from __future__ import annotations

import argparse
import os
from pathlib import Path
from typing import Any

import yaml
from dotenv import load_dotenv
from langfuse import Langfuse

from .cli import configure_utf8_stdio


CONFIG_PATH = Path(__file__).resolve().parents[1] / "config" / "prompts.yaml"
REQUIRED_VARIABLES = ("{{feature}}", "{{docs}}", "{{message}}")


def load_prompt_catalog(path: Path = CONFIG_PATH) -> dict[str, Any]:
    payload = yaml.safe_load(path.read_text(encoding="utf-8"))
    prompt = payload.get("prompt") if isinstance(payload, dict) else None
    versions = prompt.get("versions") if isinstance(prompt, dict) else None
    if not prompt or not isinstance(versions, list) or len(versions) != 2:
        raise ValueError("Prompt catalog phải chứa đúng hai version")
    for version in versions:
        template = version.get("template", "")
        if not all(variable in template for variable in REQUIRED_VARIABLES):
            raise ValueError(f"{version.get('id', 'unknown')} thiếu prompt variables")
    return prompt


def create_prompts(prompt: dict[str, Any]) -> list[int]:
    required_env = ("LANGFUSE_PUBLIC_KEY", "LANGFUSE_SECRET_KEY")
    if missing := [name for name in required_env if not os.getenv(name)]:
        raise RuntimeError(f"Thiếu biến môi trường: {', '.join(missing)}")

    client = Langfuse(host=os.getenv("LANGFUSE_HOST", "https://cloud.langfuse.com"))
    if not client.auth_check():
        raise RuntimeError("Langfuse authentication thất bại")

    created = []
    for version in prompt["versions"]:
        result = client.create_prompt(
            name=prompt["name"],
            prompt=version["template"],
            labels=version["labels"],
            type=prompt.get("type", "text"),
            commit_message=version["commit_message"],
            tags=["day13", version["id"]],
        )
        created.append(result.version)
        print(f"Created {prompt['name']} version={result.version} labels={version['labels']}")
    return created


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(description="Tạo prompt v1/v2 cho Langfuse")
    parser.add_argument("--apply", action="store_true", help="Ghi hai version lên Langfuse")
    args = parser.parse_args()
    load_dotenv()
    prompt = load_prompt_catalog()

    if not args.apply:
        print(f"DRY RUN: {prompt['name']}")
        for version in prompt["versions"]:
            print(f"- {version['id']}: labels={version['labels']}")
        print("Chạy lại với --apply sau khi kiểm tra project và .env.")
        return 0

    create_prompts(prompt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
