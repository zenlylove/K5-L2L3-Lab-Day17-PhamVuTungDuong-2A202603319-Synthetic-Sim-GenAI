"""Tạo box gợi ý (pre-label) cho ai_images/ bằng Faster R-CNN COCO, ghi XML CVAT 1.1 để mở bằng
`python scripts/label_ai.py --resume out/prelabel_ai.xml` rồi rà/sửa tay.

COCO → lớp bài: person → person; car, truck → car; bus → bus. Bỏ box nhỏ hơn 20×20 px.
"""
import sys
from pathlib import Path

import torch
from PIL import Image
from torchvision.models.detection import FasterRCNN_ResNet50_FPN_V2_Weights, fasterrcnn_resnet50_fpn_v2
from torchvision.transforms.functional import to_tensor

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.cvat import write_xml  # noqa: E402

MAP = {"person": "person", "car": "car", "truck": "car", "bus": "bus"}
SCORE = 0.5

weights = FasterRCNN_ResNet50_FPN_V2_Weights.DEFAULT
names = weights.meta["categories"]
model = fasterrcnn_resnet50_fpn_v2(weights=weights).eval()

images, found = {}, {}
for path in sorted((ROOT / "ai_images").iterdir()):
    if path.suffix.lower() not in (".png", ".jpg", ".jpeg", ".webp"):
        continue
    image = Image.open(path).convert("RGB")
    images[path.name] = image.size
    with torch.no_grad():
        pred = model([to_tensor(image)])[0]
    boxes = []
    for box, label, score in zip(pred["boxes"].tolist(), pred["labels"].tolist(), pred["scores"].tolist()):
        cls = MAP.get(names[label])
        x1, y1, x2, y2 = (round(v, 1) for v in box)
        if cls and score >= SCORE and x2 - x1 >= 20 and y2 - y1 >= 20:
            boxes.append({"label": cls, "bounds": [x1, y1, x2, y2], "occluded": "0",
                          "attributes": {"source": "auto", "truncated": "false"}})
    found[path.name] = boxes
    print(path.name, len(boxes))
write_xml(ROOT / "out/prelabel_ai.xml", "Day17-ai-images", images, found)
