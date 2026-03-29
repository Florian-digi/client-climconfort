"""
ClimConfort — Image generation script
Uses OpenAI gpt-image-1 to generate hero + service images
Run: python generate-images.py
"""

import os
import base64
import requests
from pathlib import Path

# Load keys from .env manually (no dotenv dependency)
env_path = Path(__file__).parent / ".env"
env_vars = {}
if env_path.exists():
    for line in env_path.read_text().splitlines():
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            env_vars[k.strip()] = v.strip()

OPENAI_KEY = env_vars.get("OPENAI_API_KEY", "")

if not OPENAI_KEY:
    raise SystemExit("❌ OPENAI_API_KEY manquante dans .env")

# Output folder
out_dir = Path(__file__).parent / "landings" / "images"
out_dir.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "Authorization": f"Bearer {OPENAI_KEY}",
    "Content-Type": "application/json",
}

IMAGES = [
    {
        "filename": "hero-technician.webp",
        "prompt": (
            "Professional HVAC technician in a clean navy blue uniform installing a modern white wall-mounted "
            "air conditioning split unit in a bright, contemporary French apartment. The technician is focused, "
            "working with precision tools. Soft natural light from a window. Premium editorial photo quality, "
            "shallow depth of field, cinematic color grading. No text, no logos."
        ),
        "size": "1792x1024",
    },
    {
        "filename": "service-pac.webp",
        "prompt": (
            "Modern heat pump outdoor unit installed against a clean white wall of a contemporary French house. "
            "Lush garden in background, golden hour light. Premium product photography style, "
            "architectural photography, high-end real estate aesthetic. No text, no logos."
        ),
        "size": "1024x1024",
    },
    {
        "filename": "service-clim.webp",
        "prompt": (
            "Close-up of a sleek modern white wall-mounted air conditioning unit in a minimal, bright Scandinavian "
            "living room. The unit is on, a subtle blue LED glow. Soft light, calm atmosphere, "
            "editorial interior design photography. No text, no logos."
        ),
        "size": "1024x1024",
    },
]

def generate_image(item):
    print(f"  Generating: {item['filename']}...")
    payload = {
        "model": "gpt-image-1",
        "prompt": item["prompt"],
        "n": 1,
        "size": item["size"],
        "quality": "high",
        "output_format": "webp",
    }
    r = requests.post(
        "https://api.openai.com/v1/images/generations",
        headers=HEADERS,
        json=payload,
        timeout=120,
    )
    if r.status_code != 200:
        print(f"  ❌ Error {r.status_code}: {r.text[:300]}")
        return

    data = r.json()
    img_data = data["data"][0]

    # gpt-image-1 returns b64_json
    b64 = img_data.get("b64_json") or img_data.get("url")
    if img_data.get("b64_json"):
        img_bytes = base64.b64decode(b64)
        out_path = out_dir / item["filename"]
        out_path.write_bytes(img_bytes)
        print(f"  ✅ Saved → {out_path}")
    elif img_data.get("url"):
        # Fallback: download from URL
        img_bytes = requests.get(img_data["url"], timeout=30).content
        out_path = out_dir / item["filename"]
        out_path.write_bytes(img_bytes)
        print(f"  ✅ Saved (from URL) → {out_path}")
    else:
        print(f"  ❌ No image data in response: {data}")


if __name__ == "__main__":
    print(f"\n🎨 ClimConfort — Generating {len(IMAGES)} images...\n")
    for item in IMAGES:
        generate_image(item)
    print("\n✅ Done. Images saved in landings/images/\n")
