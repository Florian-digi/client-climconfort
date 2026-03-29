"""
ClimConfort — Image generation via Google Gemini
Run: python generate-images-gemini.py
"""

import os
import base64
from pathlib import Path
from google import genai
from google.genai import types

# Load .env
env_path = Path(__file__).parent / ".env"
env_vars = {}
if env_path.exists():
    for line in env_path.read_text().splitlines():
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            env_vars[k.strip()] = v.strip()

GOOGLE_KEY = env_vars.get("GOOGLE_API_KEY", "")
if not GOOGLE_KEY:
    raise SystemExit("❌ GOOGLE_API_KEY manquante dans .env")

client = genai.Client(api_key=GOOGLE_KEY)

out_dir = Path(__file__).parent / "landings" / "images"
out_dir.mkdir(parents=True, exist_ok=True)

IMAGES = [
    {
        "filename": "hero-technician.webp",
        "prompt": (
            "Professional HVAC technician in a clean navy blue uniform installing a modern white wall-mounted "
            "air conditioning split unit in a bright contemporary French apartment. Focused worker, precision tools. "
            "Soft natural light from a window. Premium editorial photo, shallow depth of field, cinematic. No text."
        ),
    },
    {
        "filename": "service-pac.webp",
        "prompt": (
            "Modern heat pump outdoor unit installed against a clean white wall of a contemporary French house. "
            "Lush garden background, golden hour light. Premium product photography, architectural style. No text."
        ),
    },
    {
        "filename": "service-clim.webp",
        "prompt": (
            "Sleek modern white wall-mounted air conditioning unit in a minimal bright Scandinavian living room. "
            "Subtle blue LED glow, soft light, calm atmosphere. Editorial interior design photography. No text."
        ),
    },
]

def generate_image(item):
    print(f"  Generating: {item['filename']}...")
    try:
        response = client.models.generate_content(
            model="gemini-3.1-flash-image-preview",
            contents=item["prompt"],
            config=types.GenerateContentConfig(
                response_modalities=["IMAGE", "TEXT"],
            ),
        )
        for part in response.candidates[0].content.parts:
            if part.inline_data is not None:
                img_bytes = part.inline_data.data
                # Save as PNG (Gemini returns PNG), rename .webp is fine for browser
                fname = item["filename"].replace(".webp", ".png")
                out_path = out_dir / fname
                out_path.write_bytes(img_bytes)
                print(f"  ✅ Saved → {out_path}")
                return
        print(f"  ❌ No image in response")
    except Exception as e:
        print(f"  ❌ Error: {e}")

if __name__ == "__main__":
    print(f"\n🎨 ClimConfort — Generating {len(IMAGES)} images via Gemini...\n")
    for item in IMAGES:
        generate_image(item)
    print("\n✅ Done.\n")
