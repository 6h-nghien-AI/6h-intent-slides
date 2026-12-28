# Quy trình: từ report đến deck trên Canva

> Lấy từ spec New Gen Academic (mục 4), chỉnh theo quyết định 0003. Phiên bản 0.1 — 2026-12-18.

8 bước, **3 cổng duyệt**. Ở mỗi cổng, chưa ổn thì sửa ngay tại đó rồi mới đi tiếp. AI không tự nhảy qua bước.

| # | Bước | Đầu ra | Cổng |
|---|---|---|---|
| 1 | Người dùng đưa **full report / full content** + **template** của họ | | |
| 2 | AI hỏi brief: mục đích, số slide, chế độ **Present / Read**, ngôn ngữ, kiểu citation (`point` mặc định / `source_line` / `hybrid`, quyết định 0005) | Brief | |
| 3 | **Bảng ý + content**: đánh số ý, gắn mức A/B/C, ý nào vào slide nào, ý nào bị bỏ | Bảng ý (`content-fidelity.md`) | **Duyệt 1** |
| 4 | **Storyboard**: mỗi slide một thông điệp, ý định chính/phụ, cách thể hiện, figure, nguồn ý | Storyboard + đối chiếu ngược lần 1 | **Duyệt 2** |
| 5 | **Làm thử 3 slide** trên template của người dùng | 3 slide trên Canva | **Duyệt 3** |
| 6 | Dựng cả deck: chữ và bảng là object sửa được; chart qua Claude in Chrome trên Canva hoặc bằng shape | Deck | |
| 7 | AI tự soát trên ảnh render: tràn chữ, đè, khoảng trống, nhịp lặp khung + đối chiếu ngược lần 2 | Báo cáo soát | |
| 8 | Giao deck trên Canva | | |

Deck dài làm **theo từng section** để giữ chất lượng và tiết kiệm lượt dùng.
