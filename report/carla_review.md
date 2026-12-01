# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Chập tối, đèn đường bật, trời âm u; **không thấy hạt mưa hay vệt mưa**, mặt đường chỉ hơi bóng, không có vũng nước nên chưa đạt "mưa 42". Xe buýt Fuso Rosa đứng chắn ngang ngã tư rộng, nhìn trọn thân bên phải; người đi bộ (áo nâu) đi trước xe buýt, ở giữa hai bánh, không bị che. Không thấy xe con nào dù kịch bản có "một xe con phía trước"; nền nhà gạch đỏ bên trái. Đạt phần bố trí xe buýt + người, sai phần mưa và mật độ.
- Nhận xét nhãn: Box bus (579×242, vis 0.99) bao sát thân xe, có tính cả gương chiếu hậu bên phải (đúng vì là phần nhìn thấy). Box person 42×128 sát, mask khớp bóng người. 14 xe con trong objects.json đều `bbox=null`/vis 0 → lọc bỏ khi xuất, không phải lỗi. Không thấy vật nào thiếu nhãn.
- Cần cải thiện kịch bản: Tăng `precipitation_deposits` (≥60) và `wetness` để mặt đường có vũng/phản chiếu, bật hiệu ứng giọt nước trên ống kính; spawn thêm 1 xe con trong vùng 15–25 m trước camera cho đúng mô tả "một xe con phía trước".

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Đêm, đèn đường vàng, mặt đường bên phải có phản chiếu ướt khá rõ (tốt hơn ảnh 01) nhưng vẫn không thấy hạt mưa. **Đầu xe buýt cắm vào tường đá kè bên phải** – lỗi spawn trông không thật. Cây bên trái che phần nóc đuôi xe. Người đi bộ đứng sát bánh trước, thân người chồng lên lốp, tương phản thấp. 41 instance nhưng chỉ 2 vật nhìn thấy.
- Nhận xét nhãn: Box bus 659×271 vis 0.94 đúng (phần bị cây che đã trừ). Box person 48×145 sát. Mask bus phủ cả vùng xe ăn vào tường – về mặt pixel vẫn đúng vì renderer vẽ vậy, nhưng frame này nên đánh dấu "spawn lỗi". Không thiếu nhãn.
- Cần cải thiện kịch bản: Thêm kiểm tra va chạm khi spawn xe buýt (`bus.bounding_box` không giao với static mesh/tường), nếu giao thì dịch lại 1–2 m hoặc bỏ frame. Giữ ảnh này vì người sát bánh xe là ca khó, nhưng ưu tiên lấy frame cùng góc mà xe không cắm vào tường.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Ngã tư rộng, nhiều cột đèn, nền tòa nhà trắng bên phải. Xe buýt ở xa hơn (box nhỏ hơn) và đứng ngang đường; người đi bộ đi giữa hai bánh. Trời tối, đường hơi bóng, **không có mưa thấy được**, sương rất nhẹ. Chỉ 7 instance trong cả cảnh – mật độ thấp xa so với 40 xe / 20 người.
- Nhận xét nhãn: Box bus 569×240 và person 40×120 đều sát vật, vis ~1. Người cao ~120 px vẫn đủ lớn để giữ. Không có vật thiếu nhãn.
- Cần cải thiện kịch bản: Mật độ thực tế quá thấp: dùng Traffic Manager spawn đủ 40 xe trong bán kính ~80 m quanh xe ego (không rải cả bản đồ), thêm 3–5 người đi bộ trên vỉa hè trong tầm camera.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Cây ven đường bên trái che phần đuôi xe buýt; người đi bộ đứng ngay trước thân cây, quần áo tối trên nền thân cây tối nên rất khó thấy. Bên phải xa có một xe con đỏ đang đỗ, đèn sáng. Mặt đường khô, không có mưa; vẫn là bối cảnh chập tối đúng.
- Nhận xét nhãn: Box bus 533×230 vis 0.93 hợp lý (trừ phần cây). Box person 44×123 sát. Car #16 (129×39, vis 1.0) bao đúng xe đỏ. Người đứng trước cây có visibility hình học 1.0 nhưng độ tương phản rất thấp → giữ, gắn thêm tag "low-contrast" để đánh giá riêng.
- Cần cải thiện kịch bản: Ảnh này là ca tốt (che khuất một phần, tương phản thấp); nên sinh thêm biến thể người đi ra khỏi bóng cây; cần thêm mưa để mặt đường không khô.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Xe buýt rất gần camera (713×316, chiếm gần nửa trái khung), **đầu xe leo lên mép vỉa hè/chậu hoa và bánh xe trông lơ lửng** – vật lý không thật. Người đi bộ đi trước thân xe. Phía sau có tòa nhà cao, đường ướt nhẹ, không mưa.
- Nhận xét nhãn: Box bus và person sát. **Car #4 là một dải 77×5 px, vis 0.01** (chỉ lộ bánh xe dưới gầm buýt) → phải lọc, giữ lại sẽ là nhãn nhiễu. Không thiếu nhãn khác.
- Cần cải thiện kịch bản: Đặt bus ở đúng làn (snap vào waypoint làn đường bằng `map.get_waypoint`) thay vì toạ độ cố định, để tránh leo vỉa hè; thêm ngưỡng lọc tự động `min_visible ≥ 0.1` và `min_area ≥ 400 px²` cho lớp car.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Khu dân cư, đầu xe buýt **ăn vào hàng rào/nhà bên phải**. Người đi bộ đi gần bánh trước. Mặt đường tối, có ánh sáng đèn đường; không thấy mưa, không có xe con nào trong khung.
- Nhận xét nhãn: Box bus 628×255 bao cả gương chiếu hậu lồi ra phía trước, chấp nhận được. Box person 44×138 sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Lọc frame có bus giao với nhà; đổi khoảng cách bus về phía 12 m và xoay bus lệch 10–20° (không vuông góc tuyệt đối) để trông như đang rẽ/quay đầu, tự nhiên hơn.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Có giao thông thật hơn: một xe sedan tối màu đỗ sát mép trái, và qua gầm xe buýt thấy bánh của một xe khác phía sau. Đèn hậu đỏ phản chiếu trên đường. Người đi bộ giữa hai bánh. Vẫn không thấy mưa rơi; nhà gạch đỏ bên phải.
- Nhận xét nhãn: Car #12 (0,233,207×71) bị cắt ở mép trái ảnh → nên bật `truncated`. Car #7 là phần lộ dưới gầm buýt 82×18, vis 0.18 → nhỏ và che nhiều, đề xuất lọc (hoặc để ignore). Box bus/person sát.
- Cần cải thiện kịch bản: Giữ ảnh làm ví dụ có xe khác; tăng số frame có xe con phía trước nhìn rõ (vis > 0.5) thay vì chỉ lộ dưới gầm buýt.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Gầm cầu/đường hầm, đèn tường trắng bên phải rất sáng, cột bê tông bên trái. **Mặt đường ướt phản chiếu đèn rõ nhất lô** – đúng tinh thần mưa. Người đi bộ đứng cạnh bánh sau, nền cột tối. Đầu xe buýt sát vào tường hầm.
- Nhận xét nhãn: Box bus 606×260 vis 0.99, person 49×138 sát. **Car #2 38×9 vis 0.03** (chỉ thấy dải dưới gầm) → lọc. Không thấy vật thiếu nhãn.
- Cần cải thiện kịch bản: Trong hầm thì mưa không rơi nên ảnh này không thể hiện "mưa"; nên giới hạn spawn ở đường lộ thiên khi cần mưa, hoặc tách riêng nhóm "hầm/gầm cầu" làm kịch bản khác.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: **Đầu xe buýt cắm thẳng vào mặt tiền tòa nhà trắng** (cửa sổ chồng lên kính xe) – lỗi spawn rõ nhất. Người đi bộ ở gần cầu trước. Mặt đường cong, có vạch kẻ; trời tối, không mưa.
- Nhận xét nhãn: Box bus 614×275 kéo tới cả phần nằm trong tường; box person 43×133 sát. Nhãn đúng với pixel render nhưng ảnh có hình học sai → không nên dùng để train.
- Cần cải thiện kịch bản: Loại frame này; thêm bước kiểm tra overlap giữa bounding box 3D của bus với `world.get_level_bbs()` (building) trước khi lưu.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Đường cong cạnh vòng xuyến, bãi cỏ bên phải, nền cây tối. Người đi bộ đứng trùng bánh sau, áo nâu trên lốp đen nên khó tách. Đầu xe buýt mờ vào bóng tối. Chỉ 5 instance, không xe con nào; đường khô, không mưa.
- Nhận xét nhãn: Box bus 604×255 vis 0.98, box person 45×129 nằm gọn trong box bus – đúng. Không thiếu nhãn.
- Cần cải thiện kịch bản: Cảnh quá trống so với kịch bản; nên thêm xe con phía trước và người trên vỉa hè. Có thể giữ ảnh làm ca người chồng lên bánh xe.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Đường có cột đèn và cây lá vàng bên phải, tường gạch. Xe buýt hơi xa, bánh trước gần mép vỉa hè. Người đi bộ gần bánh trước. Chỉ 3 instance trong cả cảnh – gần như không có giao thông; không có mưa.
- Nhận xét nhãn: Box bus 544×239 và person 38×115 sát, vis ~1. Không thiếu nhãn.
- Cần cải thiện kịch bản: Đây là frame minh chứng mật độ sai nhất (3 instance vs yêu cầu 40 xe/20 người) – kiểm tra lại script spawn, có thể Traffic Manager không spawn được do điểm spawn bị chiếm.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Xe buýt rất gần (680×302), nền chung cư có gara bên phải. Người đi bộ chồng hoàn toàn lên bánh sau xe buýt. Mặt đường xám, sương nhẹ, không thấy mưa.
- Nhận xét nhãn: Box bus 680×302 vis 0.98, box person 52×146 sát. Người nằm hoàn toàn trong box bus → model dễ nhầm; nhãn vẫn đúng. 36 instance nhưng chỉ 2 thấy được.
- Cần cải thiện kịch bản: Thay đổi khoảng cách bus (ví dụ 8–20 m) để có nhiều kích thước; hiện bus luôn chiếm 55–75% chiều rộng ảnh.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Đầu xe buýt sát tường đá bên phải, có **một nguồn sáng chói tròn (đèn pha) ở bên phải mà không có xe nào được gán** – có lẽ xe bị tường che hoàn toàn. Bên trái thấy một phần xe con nhỏ xa. Người đi bộ giữa hai bánh. Đường hơi ướt.
- Nhận xét nhãn: Car #17 (23×29, vis 0.27) ở bên trái: nhỏ và bị che nhiều → lọc hoặc ignore. Car #2 80×6 vis 0.03 dưới gầm → lọc. Box bus/person sát. Xe phát ra đèn pha chói không có nhãn nhưng vì không nhìn thấy thân xe nên không cần box.
- Cần cải thiện kịch bản: Giữ ảnh vì có hiệu ứng chói đèn pha (ca khó cho camera); tăng số frame có đèn pha chiếu thẳng.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Có xe thể thao đỏ đỗ ngay sau đầu xe buýt ở bên phải, cột đèn bên trái. Người đi bộ đi giữa hai bánh. Trời tối, đường khô, không mưa.
- Nhận xét nhãn: Car #14 (779,227,181×59, vis 0.97) bị cắt ở mép phải ảnh → bật `truncated`. Box bus/person sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Ảnh tốt về bố cục; chỉ cần bổ sung mưa và đặt xe con lệch vào làn trước mặt camera thay vì đỗ bên lề.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Đầu xe buýt sát tường bê tông bên phải. Người đi bộ ở góc đầu xe, che một phần bánh trước. Đường có vạch vàng bên trái, mặt đường hơi ướt; không có xe khác dù 43 instance.
- Nhận xét nhãn: Box bus 564×230 vis 0.98, box person 38×122 sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Đổi vị trí xuất hiện của người: để người bước ra từ sau đầu xe buýt (vis 0.2–0.6) – đúng ca nguy hiểm mà kịch bản muốn nhưng lô hiện không có.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Có **2 người**: người chính áo nâu cạnh bánh trước, và một phụ nữ áo xanh đứng trên vỉa hè phải cạnh ghế đá, có đèn sân vườn. Đầu xe buýt lấn vào bụi cây. Đây là frame hiếm có người thứ hai, nhưng người này đứng ở vỉa hè chứ **không khuất sau xe buýt** như kịch bản mô tả.
- Nhận xét nhãn: Person #7 (53×187, vis 1.0) sát; person #3 48×145 sát. Box bus 629×271 đúng. Không thiếu nhãn.
- Cần cải thiện kịch bản: Spawn người thứ hai phía sau xe buýt (bên kia xe so với camera) và cho đi ra, để có vis 0.1–0.7.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Xe buýt gần, đuôi xe sát mép trái ảnh và thân xe hơi nghiêng. Người đi bộ đứng ngay trước bánh sau. Tường gạch bên phải, trời tối, không mưa; chỉ 3 instance.
- Nhận xét nhãn: Box bus 656×298 vis 0.98, box person 53×148 sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Mật độ quá thấp (3 instance); kiểm tra lại seed/Traffic Manager. Thay đổi hướng xe buýt (cả quay đầu sang trái) để không lúc nào cũng thấy cùng một mặt bên.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Xe buýt rất gần (726×292), có mũi tên rẽ trên mặt đường, hàng rào gỗ và cây bên phải. Người đi bộ đi giữa hai bánh. Mặt đường sáng và khá bóng nhưng không có mưa rơi.
- Nhận xét nhãn: Box bus và box person (52×163) sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Giảm cường độ đèn môi trường/đặt mặt trời thấp hơn (−15°) để ra đúng cảm giác đêm; ảnh này trông như chiều tối hơn là đêm mưa.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Ngã tư có đèn giao thông đỏ, nhà gạch phía sau. Qua cửa kính xe buýt thấy chấm xanh của đèn tín hiệu phía sau – chi tiết thật. Người đi bộ giữa hai bánh, đang đi nghiêng nên box hẹp. Không mưa, không xe con.
- Nhận xét nhãn: Box person 27×126 – hẹp nhưng vẫn sát (người nhìn nghiêng). Box bus 582×237 đúng. Không thiếu nhãn.
- Cần cải thiện kịch bản: Nên cho người đi qua vạch sang đường tại ngã tư này (có đèn) và thêm xe con dừng đèn đỏ để có ngữ cảnh giao thông thật.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Dưới cầu cạn, có trụ bê tông và mặt tiền cửa hàng bên phải. Đầu xe buýt chạm trụ/tường. Người đi bộ đứng trước bánh trước. Ánh sáng ấm, đường hơi ướt; dưới cầu nên không thể có mưa rơi.
- Nhận xét nhãn: Box bus 594×258 vis 0.99, box person 41×128 sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Hạn chế chọn điểm spawn dưới cầu nếu mục tiêu là đêm mưa; dùng danh sách waypoint lộ thiên.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Một xe sedan tối màu ở bên trái, bị người đi bộ và đuôi xe buýt che một phần. Người đi bộ gần camera hơn thường lệ (54×154). Nền đường trên cao phía sau, cột đèn. Không mưa.
- Nhận xét nhãn: Car #4 (129×77, vis 0.58) sát vật, giữ. **Car #2 chỉ 6×2 px, vis 0.00** → nhiễu, phải lọc. Box bus 687×271, person sát.
- Cần cải thiện kịch bản: Đây là một trong số ít frame có xe con nhìn thấy rõ; nên có nhiều frame như vậy hơn (xe con chờ người đi qua).

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Trong hầm/gầm cầu tối, cột bê tông lớn bên trái che đuôi xe buýt. Người đi bộ đứng trước bánh trước trong vùng tối, độ tương phản thấp. Đèn trần hầm sáng.
- Nhận xét nhãn: Box bus 552×249 vis 0.86 (trừ phần cột che) hợp lý. Box person 44×137 sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Giữ làm ca ánh sáng yếu; nhưng cũng như ảnh 08, không có mưa trong hầm.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Đầu xe buýt chạm vào tòa nhà gạch có cửa gara xanh; hàng rào cây bên trái, khung kết cấu phía trên. Người đi bộ giữa hai bánh. Chỉ 3 instance, mặt đường khô.
- Nhận xét nhãn: Box bus 683×282 và person 49×153 sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Lọc frame bus giao với nhà; tăng mật độ.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Trong hầm; **trụ bê tông lớn đứng trước xe buýt, chia thân xe làm hai** (bus vis 0.66). Người đi bộ đứng ngay trước trụ, trong vùng tối gần như hoà vào trụ – mắt thường chỉ thấy một bóng mờ.
- Nhận xét nhãn: Box bus 628×274 bao cả hai phần nhìn thấy (đúng quy ước 1 box/vật). Person 53×150 vis **1.00**: visibility hình học đúng (không bị che) nhưng gần như không nhìn thấy do tối → giữ, gắn tag low-light; không nên dùng visibility hình học để đánh giá độ khó.
- Cần cải thiện kịch bản: Giữ ảnh làm ca khó cực đoan; bổ sung chỉ số độ sáng/tương phản của vùng người vào metadata để lọc/cân bằng.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Ảnh tối nhất lô. Có **vạch sang đường (zebra)** phía trước nhưng người đi bộ đi phía sau vạch, sát xe buýt. Bánh xe buýt trông lơ lửng, xe hơi nghiêng. Bên phải đầu xe lộ một xe con phía sau. Đèn đường xa, không mưa.
- Nhận xét nhãn: Car #6 (57×36, vis 0.46) bị buýt che một nửa, vẫn giữ được. Car #2 3×3 px vis 0.00 → lọc. Box person 33×117 sát nhưng người rất tối.
- Cần cải thiện kịch bản: Cho người đi đúng trên vạch zebra; kiểm tra vật lý của xe buýt (chờ vài tick sau spawn cho xe rơi xuống đất trước khi chụp).

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Dưới cầu cạn, ánh sáng vàng sáng rõ, cửa hàng bên phải. Đầu xe buýt sát tường cửa hàng. Người đi bộ trước xe giữa hai bánh. Mặt đường có vệt ướt.
- Nhận xét nhãn: Box bus 654×279, person 48×146 sát. **Car #4 chỉ 9×4 px** (xe rất xa) dù vis 1.0 → dưới ngưỡng 20×20, lọc.
- Cần cải thiện kịch bản: Như ảnh 20: chọn vị trí lộ thiên cho kịch bản mưa.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Rất tối; tường nhà tối bên trái che đuôi xe buýt (bus vis 0.80). Người đi bộ đứng ở đuôi xe, gần như hoà vào bóng tối, chỉ chân được đèn pha chiếu sáng. Tường bên phải được đèn chiếu sáng.
- Nhận xét nhãn: Box bus 492×243 và person 29×131 sát. Box person hẹp vì người quay nghiêng. Giữ, gắn tag low-light.
- Cần cải thiện kịch bản: Thêm đèn đường/đèn xe để tránh ảnh quá tối không học được; hoặc giữ một tỷ lệ nhỏ (≤10%) ảnh như thế này.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Xe buýt gần, chung cư bên phải. Có **2 người**: người chính đứng ở góc đầu xe, và một người mặc đồ tối đứng trên vỉa hè xa bên phải. Đường xám sáng, không mưa.
- Nhận xét nhãn: Person #29 (40×92, vis 1.0) sát và đủ lớn → giữ. Person #3 53×152 sát. Box bus đúng. Không thiếu nhãn.
- Cần cải thiện kịch bản: Nên để người thứ hai bước xuống lòng đường thay vì đứng yên trên vỉa hè.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Ngã tư có đèn tín hiệu; **cột đèn tín hiệu xuyên qua đầu xe buýt** (lỗi va chạm). Người đi bộ cạnh bánh sau. Trời tối, không mưa.
- Nhận xét nhãn: Box bus 598×245 và person 40×131 sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Kiểm tra va chạm với cột/biển báo khi đặt bus; loại frame lỗi.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Đầu xe buýt sát tường đá bên phải, có **vệt chói lớn từ đèn pha** chiếu lên tường. Cột đèn và hàng cây bên trái. Người đi bộ cạnh bánh trước.
- Nhận xét nhãn: Car #2 81×11 vis 0.09 – chỉ lộ dưới gầm buýt → lọc. Box bus 539×226, person 38×117 sát.
- Cần cải thiện kịch bản: Giữ làm ca chói; nhưng nhiều frame có cùng bố cục "đầu xe sát tường" – đa dạng hoá vị trí.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất:
  1. **Mưa không thể hiện được.** Cả 30 ảnh không có hạt/vệt mưa, không có giọt nước trên ống kính; chỉ vài ảnh (02, 08, 15, 26) có mặt đường bóng ướt. Nhiều frame còn nằm dưới cầu/trong hầm (08, 20, 22, 24, 26) nên về logic không thể có mưa. Lô đạt "chập tối" nhưng không đạt "đêm mưa".
  2. **Bố cục lặp lại và lỗi spawn xe buýt.** 30/30 ảnh dùng đúng một mẫu Fuso Rosa, cùng hướng (đầu xe sang phải, vuông góc đường), cùng khoảng cách (box rộng 490–730 px). Ít nhất 12 ảnh xe buýt cắm vào tường, nhà, cột hoặc leo vỉa hè (02, 05, 06, 08, 09, 13, 15, 20, 23, 26, 29, 30), vài ảnh bánh xe lơ lửng (05, 25).
  3. **Người đi bộ không đa dạng và không bị che.** Người chính luôn là cùng một mẫu (áo nâu), luôn ở cùng độ sâu (đỉnh box y≈204–221), luôn vis = 1.00. Không có frame nào người **khuất sau xe buýt** dù kịch bản yêu cầu. Chỉ 2/30 ảnh có người thứ hai (16, 28) và cả hai đều đứng trên vỉa hè. Mật độ cũng sai: cảnh có 3–43 instance nhưng mỗi ảnh chỉ thấy 2–4 vật; nhiều ảnh (11, 17, 23, 24) chỉ 3 instance trong cả bản đồ.
  - Về nhãn: box/mask nhìn chung sát vì do renderer sinh, nhưng có nhiều box xe con dạng dải mỏng dưới gầm buýt (vis 0.00–0.18, ví dụ 05, 07, 08, 13, 21, 25, 30) và xe xa 9×4 px (26) – cần ngưỡng lọc. Một số người có vis hình học 1.0 nhưng gần như không thấy vì tối (04, 24, 27) – visibility không phản ánh độ khó thị giác.
- Tình huống còn thiếu: người bước ra từ sau đầu/đuôi xe buýt (vis 0.1–0.7); trẻ em và người có ô/áo mưa, xe máy; xe con phía trước nhìn rõ (chỉ 3–4 ảnh có); mưa thật sự (vệt mưa, vũng nước, giọt nước trên kính); xe buýt ở nhiều góc (xiên, quay đầu trái), nhiều khoảng cách; người đi trên vạch sang đường; nhiều người cùng lúc; đường đông.
- Đề xuất kịch bản cho lần chạy sau:
  - Thời tiết: `precipitation=70, precipitation_deposits=60, wetness=80, fog_density=15`, bật hiệu ứng giọt nước trên ống kính; chỉ chọn waypoint lộ thiên (loại hầm/gầm cầu).
  - Xe buýt: snap vào waypoint làn đường, góc lệch ngẫu nhiên −30°…+30° so với vuông góc, khoảng cách 8–20 m, thêm 1–2 mẫu xe buýt khác; kiểm tra va chạm bbox với building/pole trước khi chụp và chờ 5–10 tick cho xe ổn định.
  - Người đi bộ: random trong 10+ blueprint walker (có trẻ em), 1–3 người; ít nhất 30% frame có người xuất phát **sau** xe buýt đi ra (vis 0.1–0.7); một số frame người đi trên zebra.
  - Mật độ: spawn 40 xe/20 người trong bán kính 80 m quanh xe ego, đảm bảo luôn có một xe con ở 15–25 m phía trước.
  - Lọc nhãn khi xuất: `min_area ≥ 400 px²` (≈20×20 ở 960×540), `min_visible ≥ 0.1` cho car/person, bật `truncated` khi box chạm mép ảnh; thêm độ sáng trung bình vùng vật vào metadata.
