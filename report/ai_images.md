# Ảnh sinh bằng AI

- Model / công cụ: **Stable Diffusion 1.5** (`stable-diffusion-v1-5/stable-diffusion-v1-5`, giấy phép CreativeML OpenRAIL-M) chạy local bằng `diffusers` trên Apple M1 Pro (MPS, fp16), scheduler DPM-Solver++ 25 bước, guidance 7.5, kích thước 768×432, seed cố định cho từng ảnh. Script: [`scripts/gen_ai_sd.py`](../scripts/gen_ai_sd.py); prompt + seed của từng ảnh giữ lại ghi ở [`ai_images/generation_log.json`](../ai_images/generation_log.json).
  Gán nhãn: chạy Faster R-CNN ResNet50-FPN v2 (COCO, torchvision) để tạo box gợi ý ([`scripts/prelabel_ai.py`](../scripts/prelabel_ai.py), map `truck → car`, bỏ `motorcycle`/`bicycle`, bỏ box < 20 px), sau đó **rà từng ảnh bằng mắt và sửa tay**: xoá box trùng hoặc sai (xe máy bị gán car, biển hiệu bị gán person, khách ngồi trong cửa sổ xe buýt, phần đầu xe ego), đổi lớp (xe buýt nhỏ nhận nhầm là car, xe tải nhỏ nhận nhầm là bus), thêm người bị sót trong sương mù (g4_02, g4_04, g5_01), bật `occluded` cho vật bị che, `truncated` cho box chạm mép ảnh. Box đã sửa có `source=fixed`. Kết quả nằm trong `ai_images/boxes.xml`: **176 box = 75 person, 82 car, 19 bus**; đã mở lại được bằng `python scripts/label_ai.py --resume ai_images/boxes.xml`.
- Prompt (ghi các prompt đã dùng): mọi prompt đều thêm hậu tố `, realistic photo, wide angle, eye level from car hood, sharp focus, high detail`.
  Negative prompt: `cartoon, painting, illustration, 3d render, deformed, distorted, disfigured, extra limbs, bad anatomy, blurry, lowres, text, watermark, logo, aerial view, top-down view` (từ vòng 2 thêm `drone shot, motion blur, long exposure, empty road`).

  | Nhóm | Prompt | Ảnh giữ |
  |---|---|---|
  | G1 Trẻ em sau xe buýt đỗ | `dashcam photo, Vietnamese residential street, child stepping out from behind a parked bus, yellow school bus parked at curb, houses and shops` | g1_01 … g1_05 (5) |
  | G2 Đêm mưa, người băng qua | v1: `dashcam photo, Hanoi street at night, heavy rain, pedestrian with umbrella crossing the road, wet road reflections, street lights, cars ahead` → v2: `dashcam photo, Hanoi street at night, heavy rain, a pedestrian in raincoat walking across the road in front of the car, wet road reflections, street lights, a car ahead` | g2_01 … g2_05 (5) |
  | G3 Ngõ hẹp ban ngày | `dashcam photo, narrow Vietnamese alley, parked cars, people walking, daytime, tube houses` | g3_01 … g3_06 (6) |
  | G4 Sương mù | v1: `dashcam photo, Vietnamese road in dense fog, bus and cars ahead, person on roadside, morning` → v2: `dashcam photo, Vietnamese city road in dense fog, a bus and two cars driving ahead on the road, a person walking on the roadside, morning` | g4_01 … g4_06 (6) |
  | G5 Giờ tan tầm | v1: `dashcam photo, crowded Vietnamese city street at rush hour, buses, cars, pedestrians, Ho Chi Minh City` → v2: `dashcam photo taken from inside a car, crowded Vietnamese city street at rush hour, city bus and cars in traffic jam right ahead, pedestrians on sidewalk, Ho Chi Minh City` | g5_01 … g5_05 (5) |

  Prompt v1 của G2/G4/G5 được sửa sau vòng thử: G2 v1 ra ảnh phơi sáng dài, nhoè chuyển động, không có người; G4 v1 ra con đường trống trong sương, không có xe hay người; G5 v1 ra góc nhìn từ trên cao (drone) với vật thể rất nhỏ.
- Số ảnh sinh ra: **38** (3 ảnh thử với prompt v1 + 35 ảnh, mỗi nhóm 7). Số ảnh giữ lại: **27** (G1 5, G2 5, G3 6, G4 6, G5 5); **loại 11 ảnh**:
  - 3 ảnh thử v1 (G2, G4, G5) vì các lý do nêu trên;
  - G1: 1 ảnh trẻ em bị cắt nửa người, chân tay biến dạng ở mép ảnh; 1 ảnh không có trẻ em (không đúng kịch bản);
  - G2: 1 ảnh nhoè chuyển động, không có người; 1 ảnh chỉ có xe, không có người đi bộ;
  - G3: 1 ảnh méo phối cảnh kiểu fisheye, nhà cong;
  - G4: 1 ảnh chỉ có một xe nhoè trong sương, không có bus/người;
  - G5: 1 ảnh có mui xe biến dạng chắn giữa khung và đám đông người méo mặt; 1 ảnh có vật thể lạ (màn hình/gương) ở tiền cảnh.
- Lỗi thường gặp ở ảnh AI:
  - **Không giữ được góc dashcam**: dù prompt ghi "dashcam", SD 1.5 hay ra ảnh chụp từ vỉa hè hoặc từ trên cao (G1, G3, G5), không thấy nắp capo/không đúng độ cao 1,5 m.
  - **Xe buýt kiểu nước ngoài**: "bus" gần như luôn thành xe buýt trường học vàng kiểu Mỹ hoặc xe 2 tầng đỏ kiểu Anh (g4_03), chữ trên xe là ký tự vô nghĩa; hiếm khi giống xe buýt Hà Nội/TP.HCM thật.
  - **Người và tay chân biến dạng**: trẻ em có bàn tay/chân lạ, mặt người trong đám đông bị nhoè; khi "child stepping out" thì model thường vẽ trẻ đứng **trước** xe chứ không ló ra **từ sau** xe buýt – tình huống che khuất thật khó sinh.
  - **Vật thể vô lý**: xe máy dính vào xe hơi, xe nửa ô tô nửa xe tải, hai xe chồng lên nhau trong ảnh đêm mưa (G2), đèn phản chiếu không khớp nguồn sáng.
  - **Ảnh đêm mưa bị "cinematic" quá mức**: màu neon bão hoà, mặt đường như gương; đẹp nhưng khác thống kê camera thật (nhiễu, chói, giọt nước trên kính).
  - **Nhãn khó**: xe ở xa trong sương/đêm bị dính vào nhau, rất khó tách box; nhiều vật ở ranh giới lớp (xe tải nhỏ, xe buýt mini, tuk-tuk) phải tự quyết định car hay bus.
- So với ảnh CARLA, ảnh AI hơn gì và kém gì:
  - **Hơn**: bối cảnh Việt Nam thật hơn hẳn (nhà ống, dây điện, xe máy, biển hiệu, ngõ hẹp); đa dạng thời tiết và ánh sáng (mưa có hạt và vũng nước rõ ở G2, sương dày ở G4 – điều mà lô CARLA không đạt); nhiều người với quần áo, tuổi (có trẻ em), dáng khác nhau; mật độ đông thật sự ở G5 (đúng điều CARLA thiếu); sinh nhanh, không cần dựng bản đồ.
  - **Kém**: **không có nhãn tự động** – phải gán tay, box kém chính xác hơn mask/box pixel-perfect của CARLA và không có visibility, instance mask, depth; **không điều khiển được hình học** (khoảng cách xe buýt, góc camera, vị trí người so với xe) nên không tái tạo đúng kịch bản S-01 hay sinh chuỗi frame liên tục; có lỗi giải phẫu/vật thể vô lý cần lọc tay (11/38 ảnh bị loại); không lặp lại chính xác được dù cùng seed nếu đổi phần cứng/phiên bản; rủi ro bias về hình mẫu xe buýt nước ngoài. → Hợp lý nhất là dùng ảnh AI để bổ sung **đa dạng ngoại hình/bối cảnh**, còn CARLA (sau khi sửa kịch bản) để có **ca che khuất có kiểm soát và nhãn chính xác**.
