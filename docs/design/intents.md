# Danh mục ý định (intent taxonomy)

> Nguồn tham khảo: Visual Vocabulary (Financial Times) cho dữ liệu, nguyên tắc Minto cho lập luận,
> Duarte cho kể chuyện. Phiên bản 0.1 — 2026-12-14. Chủ sở hữu: vai **A**.

Mỗi ý định có `id` (tiếng Anh, dùng trong code/schema) và tên tiếng Việt.
Đánh dấu **[MVP]** cho 8 ý định làm trước.

## A. Định lượng — dữ liệu nói gì

| id | Ý định |
|---|---|
| `magnitude` | Độ lớn / một con số đắt giá **[MVP]** |
| `change-over-time` | Thay đổi theo thời gian **[MVP]** |
| `ranking` | Xếp hạng |
| `part-to-whole` | Bộ phận / tổng thể |
| `deviation` | Độ lệch so với mục tiêu, trung bình, kế hoạch |
| `distribution` | Phân bố (tập trung hay phân tán) |
| `correlation` | Tương quan giữa hai biến |
| `flow` | Dòng chảy / chuyển đổi (từ đâu đến đâu) |
| `spatial` | Không gian / địa lý |
| `scale-analogy` | Quy mô so sánh trực quan ("bằng 3 sân bóng") |

## B. Cấu trúc — các phần liên hệ thế nào

| id | Ý định |
|---|---|
| `classification` | Phân loại / nhóm |
| `process` | Quy trình tuần tự **[MVP]** |
| `cause-effect` | Nhân quả |
| `hierarchy` | Phân cấp (cây) |
| `cycle` | Vòng lặp / chu kỳ |
| `network` | Mạng lưới / hệ sinh thái |
| `layers` | Tầng / kiến trúc chồng lớp |
| `funnel` | Phễu / thu hẹp dần |
| `matrix-2x2` | Ma trận hai trục |
| `conditional` | Phụ thuộc / điều kiện (nếu… thì…) |

## C. Lập luận — thuyết phục

| id | Ý định |
|---|---|
| `claim-evidence` | Khẳng định + bằng chứng **[MVP]** |
| `tension` | Mâu thuẫn / căng thẳng |
| `comparison` | So sánh **[MVP]** |
| `objection` | Phản biện và trả lời phản biện |
| `myth-fact` | Lầm tưởng vs sự thật |
| `trade-off` | Đánh đổi (được gì, mất gì) |
| `problem-solution` | Vấn đề → giải pháp **[MVP]** |
| `options-criteria` | Các phương án kèm tiêu chí chọn |
| `recommendation` | Khuyến nghị / đề nghị ra quyết định |
| `risk` | Rủi ro / mức độ bất định |
| `priority` | Ưu tiên (làm gì trước) |

## D. Kể chuyện & cảm xúc — làm người nghe nhớ

| id | Ý định |
|---|---|
| `story` | Câu chuyện / ví dụ |
| `quote` | Trích dẫn / tiếng nói thật |
| `metaphor` | Ẩn dụ / so sánh hình ảnh |
| `provocation` | Câu hỏi khơi gợi |
| `reveal` | Bất ngờ / tiết lộ |
| `persona` | Chân dung người dùng / nhân vật |
| `emotional-moment` | Khoảnh khắc cảm xúc (một hình, một câu) |
| `vision` | Tầm nhìn / tương lai mong muốn |

## E. Điều hướng — người nghe đang ở đâu

| id | Ý định |
|---|---|
| `agenda` | Mục lục / lộ trình bài nói |
| `section-divider` | Ngăn chương **[MVP]** |
| `recap` | Tóm tắt / ý chính cần nhớ **[MVP]** |
| `bridge` | Cầu nối chuyển ý |
| `call-to-action` | Kêu gọi hành động |
| `definition` | Định nghĩa thuật ngữ |
| `walkthrough` | Hướng dẫn từng bước / demo màn hình |
| `roadmap` | Roadmap / kế hoạch |
| `status` | Trạng thái / tiến độ |
| `team` | Giới thiệu đội ngũ |
| `appendix` | Phụ lục / tham khảo |

## Hai chiều tách riêng khỏi ý định

1. **Bối cảnh trình bày** (`delivery`): `projected` (chiếu khi nói) · `read` (gửi tự đọc) · `print` (in).
   Cùng ý định nhưng chiếu thì thoáng, gửi đọc thì chi tiết hơn.
2. **Ý chính / ý phụ:** mỗi slide có `primary_intent` + tối đa 1 `secondary_intent`.
   Từ 3 ý định ngang nhau trở lên → skill **đề xuất tách slide**.

## Câu hỏi mở

- [ ] Có cần nhóm F cho slide "thủ tục" (bìa, cảm ơn, liên hệ) hay xếp vào E?
- [ ] Ngưỡng nào để kết luận một slide nên tách?
