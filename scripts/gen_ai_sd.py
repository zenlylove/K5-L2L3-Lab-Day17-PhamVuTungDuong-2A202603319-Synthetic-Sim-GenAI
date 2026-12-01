"""Sinh ảnh AI cho 5 nhóm kịch bản bằng Stable Diffusion 1.5 (chạy local, Apple MPS / CUDA / CPU).

Ảnh thô lưu vào out/ai_raw/, kèm out/ai_raw/log.json ghi prompt + seed. Ảnh đạt được chép tay sang ai_images/.
"""
import argparse
import json
from pathlib import Path

import torch
from diffusers import DPMSolverMultistepScheduler, StableDiffusionPipeline

ROOT = Path(__file__).resolve().parents[1]
MODEL = "stable-diffusion-v1-5/stable-diffusion-v1-5"
STYLE = ", realistic photo, wide angle, eye level from car hood, sharp focus, high detail"
NEGATIVE = ("cartoon, painting, illustration, 3d render, deformed, distorted, disfigured, extra limbs, "
            "bad anatomy, blurry, lowres, text, watermark, logo, aerial view, top-down view, drone shot, "
            "motion blur, long exposure, empty road")
PROMPTS = {
    "g1": "dashcam photo, Vietnamese residential street, child stepping out from behind a parked bus, "
          "yellow school bus parked at curb, houses and shops",
    "g2": "dashcam photo, Hanoi street at night, heavy rain, a pedestrian in raincoat walking across the road "
          "in front of the car, wet road reflections, street lights, a car ahead",
    "g3": "dashcam photo, narrow Vietnamese alley, parked cars, people walking, daytime, tube houses",
    "g4": "dashcam photo, Vietnamese city road in dense fog, a bus and two cars driving ahead on the road, "
          "a person walking on the roadside, morning",
    "g5": "dashcam photo taken from inside a car, crowded Vietnamese city street at rush hour, "
          "city bus and cars in traffic jam right ahead, pedestrians on sidewalk, Ho Chi Minh City",
}

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--per-group", type=int, default=7)
parser.add_argument("--steps", type=int, default=25)
parser.add_argument("--groups", nargs="*", default=list(PROMPTS))
args = parser.parse_args()

device = "mps" if torch.backends.mps.is_available() else "cuda" if torch.cuda.is_available() else "cpu"
dtype = torch.float32 if device == "cpu" else torch.float16
pipe = StableDiffusionPipeline.from_pretrained(MODEL, torch_dtype=dtype, safety_checker=None,
                                               requires_safety_checker=False).to(device)
pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config)
pipe.enable_attention_slicing()

out = ROOT / "out/ai_raw"
out.mkdir(parents=True, exist_ok=True)
log_path = out / "log.json"
log = json.loads(log_path.read_text()) if log_path.exists() else {}
for group in args.groups:
    prompt = PROMPTS[group] + STYLE
    for i in range(args.per_group):
        seed = 1000 * (list(PROMPTS).index(group) + 1) + i
        name = f"{group}_{i:02d}.png"
        if (out / name).exists():
            continue
        generator = torch.Generator("cpu").manual_seed(seed)
        image = pipe(prompt, negative_prompt=NEGATIVE, width=768, height=432, num_inference_steps=args.steps,
                     guidance_scale=7.5, generator=generator).images[0]
        image.save(out / name)
        log[name] = {"model": MODEL, "prompt": prompt, "negative": NEGATIVE, "seed": seed,
                     "steps": args.steps, "guidance": 7.5, "size": [768, 432]}
        log_path.write_text(json.dumps(log, indent=1, ensure_ascii=False))
        print(name, flush=True)
