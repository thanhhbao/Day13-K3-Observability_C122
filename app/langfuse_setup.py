from __future__ import annotations

import argparse
import os
from pathlib import Path
from typing import Any

import yaml
from dotenv import load_dotenv
from langfuse import Langfuse

from .cli import configure_utf8_stdio

# Đường dẫn mặc định tới file cấu hình config/prompts.yaml
CONFIG_PATH = Path(__file__).resolve().parents[1] / "config" / "prompts.yaml"
REQUIRED_VARIABLES = ("{{feature}}", "{{docs}}", "{{message}}")


def load_prompt_catalog(path: Path = CONFIG_PATH) -> dict[str, Any]:
    """Đọc và kiểm tra cấu hình prompt catalog từ file YAML."""
    if not path.exists():
        raise FileNotFoundError(f"Không tìm thấy file cấu hình prompt: {path}")

    payload = yaml.safe_load(path.read_text(encoding="utf-8"))
    prompt = payload.get("prompt") if isinstance(payload, dict) else None
    versions = prompt.get("versions") if isinstance(prompt, dict) else None

    if not prompt or not isinstance(versions, list) or len(versions) != 2:
        raise ValueError("Prompt catalog phải chứa đúng hai version (v1 và v2)")

    for version in versions:
        template = version.get("template", "")
        if not all(variable in template for variable in REQUIRED_VARIABLES):
            raise ValueError(f"{version.get('id', 'unknown')} thiếu các prompt variables bắt buộc: {REQUIRED_VARIABLES}")

    return prompt


def create_prompts(prompt: dict[str, Any]) -> list[int]:
    """Kết nối Langfuse SDK và push các version prompt lên server."""
    required_env = ("LANGFUSE_PUBLIC_KEY", "LANGFUSE_SECRET_KEY")
    if missing := [name for name in required_env if not os.getenv(name)]:
        raise RuntimeError(f"Thiếu biến môi trường bắt buộc: {', '.join(missing)}")

    client = Langfuse(host=os.getenv("LANGFUSE_HOST", "https://cloud.langfuse.com"))
    if not client.auth_check():
        raise RuntimeError("Langfuse authentication thất bại! Kiểm tra lại API Keys trong .env")

    created = []
    for version in prompt["versions"]:
        result = client.create_prompt(
            name=prompt["name"],
            prompt=version["template"],
            labels=version["labels"],
            type=prompt.get("type", "text"),
            commit_message=version.get("commit_message", f"Auto-created {version['id']}"),
            tags=["day13", version["id"]],
        )
        created.append(result.version)
        print(f"Created {prompt['name']} version={result.version} labels={version['labels']}")

    return created


def main() -> int:
    """Hàm thực thi chính hỗ trợ chế độ --dry-run (mặc định) và --apply."""
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(description="Tạo và đồng bộ prompt v1/v2 cho Langfuse")
    parser.add_argument("--apply", action="store_true", help="Ghi/push hai version lên Langfuse")
    args = parser.parse_args()

    load_dotenv()
    prompt = load_prompt_catalog()

    # Mặc định chỉ chạy DRY RUN nếu không truyền cờ --apply
    if not args.apply:
        print("=" * 60)
        print(f"🔍 DRY RUN MODE: {prompt['name']}")
        print("=" * 60)
        for version in prompt["versions"]:
            print(f"- Version ID: {version['id']}")
            print(f"  Labels:     {version['labels']}")
            print(f"  Commit Msg: {version.get('commit_message', 'N/A')}")
        print("=" * 60)
        print("👉 Trạng thái: Kiểm tra cấu hình HỢP LỆ.")
        print("💡 Hãy chạy lại với cờ '--apply' sau khi kiểm tra thông số và file .env.")
        return 0

    print("🚀 APPLY MODE: Bắt đầu đẩy dữ liệu lên Langfuse...")
    create_prompts(prompt)
    print("✅ Hoàn tất đăng ký Prompt trên Langfuse!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())