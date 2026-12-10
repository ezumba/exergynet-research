#!/usr/bin/env python3
"""
Minimal Runnable Physical AI Multimodal Integration Example (Order 10).
Demonstrates OpenAI-compatible multimodal image_url perception requests with
explicit ExergyNet architecture routing headers and deterministic OpenNav-compatible
boolean response parsing. Supports --dry-run offline validation or live endpoint calls.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

OPENNAV_GROUND_HAZARD_PROMPT = (
    "Check if there are any small hazards on the ground that would cause harm to the robot "
    "if it navigated over it OR the area is blocked by large objects that make it impassable. "
    "If so respond only yes. Otherwise, respond no."
)

SYSTEM_PROMPT = (
    "You are the perception assistant for a mobile robot operating in an active warehouse, "
    "observing through the robot's onboard camera. Base every answer only on what is actually "
    "visible in the image.\n\n"
    "Reply with exactly one word: 'yes', 'no', or 'unknown'. Do not add explanations or punctuation."
)


def parse_bool_response(raw_text: str) -> tuple[bool, bool | None]:
    cleaned = re.sub(r"<(think|thought|reasoning)\b[^>]*>.*?</\1>", "", raw_text or "", flags=re.S | re.I).strip().lower()
    token = cleaned.strip(".,!?;:\"'` ").split()[0] if cleaned else ""
    if token == "yes":
        return True, True
    if token == "no":
        return True, False
    if token == "unknown":
        return True, None
    return False, None


def encode_image_data_url(image_path: Path) -> str:
    ext = image_path.suffix.lower()
    mime = "image/png" if ext == ".png" else "image/jpeg"
    b64 = base64.b64encode(image_path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def build_multimodal_payload(model: str, data_url: str, prompt: str, namespace: str) -> dict:
    return {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": [
                    {"type": "image_url", "image_url": {"url": data_url}},
                    {"type": "text", "text": prompt},
                ],
            },
        ],
        "temperature": 0.0,
        "max_tokens": 64,
        "exergynet": {
            "namespace": namespace,
            "capability": "ROBOTICS.PERCEPTION_CHECK",
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="ExergyNet Physical AI Minimal Multimodal Client")
    parser.add_argument("--base-url", default=os.environ.get("EXERGYNET_BASE_URL", "https://portal.exergynet.org/v1"))
    parser.add_argument("--api-key", default=os.environ.get("EXERGYNET_API_KEY", ""))
    parser.add_argument("--model", default=os.environ.get("EXERGYNET_MODEL", "vanguard-vision"))
    parser.add_argument("--arch", default="gen1", choices=["gen0", "gen1"])
    parser.add_argument("--namespace", default="warehouse_amr_demo")
    parser.add_argument("--image", type=Path, help="Path to JPEG/PNG robot camera frame")
    parser.add_argument("--prompt", default=OPENNAV_GROUND_HAZARD_PROMPT)
    parser.add_argument("--dry-run", action="store_true", help="Validate payload & parser locally without HTTP call")
    args = parser.parse_args()

    if args.image and args.image.exists():
        data_url = encode_image_data_url(args.image)
    else:
        # 1x1 valid PNG placeholder for offline --dry-run validation only
        data_url = "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="

    payload = build_multimodal_payload(args.model, data_url, args.prompt, args.namespace)

    if args.dry_run:
        ok, val = parse_bool_response("no")
        print(json.dumps({
            "mode": "dry_run",
            "endpoint": f"{args.base_url.rstrip('/')}/chat/completions",
            "model": args.model,
            "architecture": args.arch,
            "multimodal_parts": [p["type"] for p in payload["messages"][1]["content"]],
            "parser_self_test_ok": ok and (val is False),
        }, indent=2))
        return 0

    if not args.api_key:
        print("Error: set EXERGYNET_API_KEY or pass --api-key (or use --dry-run).", file=sys.stderr)
        return 2

    req = urllib.request.Request(
        f"{args.base_url.rstrip('/')}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {args.api_key}",
            "Content-Type": "application/json",
            "X-ExergyNet-Architecture": args.arch,
        },
        method="POST",
    )
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
            latency_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            body = json.loads(resp.read().decode("utf-8"))
            raw_answer = body.get("choices", [{}])[0].get("message", {}).get("content", "")
            ok, parsed_bool = parse_bool_response(raw_answer)
            print(json.dumps({
                "http_status": resp.status,
                "latency_ms": latency_ms,
                "architecture_used": resp.headers.get("X-ExergyNet-Architecture-Used"),
                "raw_answer": raw_answer,
                "parsed_ok": ok,
                "hazard_detected": parsed_bool,
                "usage": body.get("usage"),
            }, indent=2))
            return 0
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code}: {e.read().decode('utf-8', errors='replace')[:400]}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
