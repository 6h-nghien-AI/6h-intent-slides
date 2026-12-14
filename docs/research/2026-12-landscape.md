# Khảo sát hiện trạng: AI làm / hoàn thiện slide (12/2026)

> Ngày khảo sát: 2026-12-14. Số sao lấy từ GitHub Search API ngày này; sẽ thay đổi theo thời gian.
> Một số lượt tìm (vd. `pptx vietnamese`) bị GitHub giới hạn tần suất → **chưa kiểm chứng**, cần tìm lại.

## 1. Bản đồ các nhóm

| Nhóm | Ví dụ (sao) | Nhận xét |
|---|---|---|
| Tạo slide từ đầu | `hugohe3/ppt-master` (~84k), `zarazhangrui/frontend-slides` (~34k), `alchaincyf/huashu-design` (~32k), `op7418/guizang-ppt-skill` (~31k), `chuspeeism/dashi-ppt-skill` (~12k), `icip-cas/PPTAgent` (~5k) | Rất đông — không nên cạnh tranh trực diện |
| MCP server điều khiển PowerPoint | `GongRzhe/Office-PowerPoint-MCP-Server` (~1.9k, ngừng cập nhật từ 12/2025), `ppt-mcp` (COM), `easychen/keynote-mcp`, Google Slides MCP (preview) | Thiên về hạ tầng |
| Skill ngách | `Gabberflast/academic-pptx-skill`, `Noi1r/beamer-skill`, `AI272/speaker`, `kez-lab/korean-presentation-skill`, `minorun365/minorun-marp-skill` | Theo lĩnh vực / ngôn ngữ |
| Lint / QA kỹ thuật | `Love-Ash/archforge`, `ccgagako/ppt-check`, `leppardwang/pptx-lint`, `dislop-ai/dislop`, `borghei/Claude-Skills` (pptx-toolkit) | 1–11 sao, chỉ kiểm tra kỹ thuật |
| Chấm / góp ý deck | `Aarya-Sutar/DeckLens`, các "pitch deck judge" | Web app, 0–1 sao, không cài vào AI |
| Coach luyện nói | Orator, Mock-Buddy, PresentCoach (paper, arXiv 2511.15253) | Tách rời khỏi file slide |

## 2. Các repo lớn đa dạng ở tầng nào

| Repo | Đa dạng ở |
|---|---|
| dashi-ppt-skill | 12 theme × **1020 bố cục**, chia theo 20 "vai trò trang" |
| guizang-ppt-skill | 2 trường phái (tạp chí / Swiss), 10 + 22 bố cục **khoá cứng** |
| huashu-design | 92 phong cách; 6 hướng → chọn 3; "sổ ghi diện mạo" chống trùng **giữa các dự án** |
| frontend-slides | Bộ style preset + bold template pack, chọn 1 trong 3 bản xem trước |
| ppt-master | Đối tượng PowerPoint gốc; có thể đổ nội dung vào .pptx có sẵn, giữ thiết kế |

**Kết luận:** họ đã đa dạng ở tầng *skin* (màu, font, phong cách) và có catalog bố cục rất lớn.

## 3. Điểm giống nhau = khoảng trống

Pipeline chung: **chọn theme → gán slide vào "vai trò trang" → bốc bố cục từ catalog → điền chữ.**

1. **Chọn bố cục theo nhãn, không theo nghĩa.** "So sánh" luôn thành 2 cột thẻ, dù nội dung thật là trước/sau, phổ A↔B hay lầm tưởng vs sự thật.
2. **Không ai lo nhịp trong một deck.** Chống trùng chỉ có ở mức giữa các dự án (huashu).
3. **Gần như tất cả tạo mới (thường bằng HTML).** Chưa ai làm đa dạng cách thể hiện *trên deck có sẵn của người dùng*, trong giới hạn template/brand của họ.

Các khoảng trống phụ (ghi lại, chưa ưu tiên): review nội dung + hình thức gộp chung; sửa có duyệt từng slide; gói chuẩn bị thuyết trình (speaker notes, thời lượng, câu hỏi dự kiến); tiếng Việt (font lỗi dấu, xuống dòng); accessibility; checklist theo loại deck.

## Nguồn

- https://tessl.io/registry/skills/github/davepoon/buildwithclaude/pptx/review
- https://claudeskills.info/skill/pptx-toolkit/
- https://plusai.com/blog/best-mcp-servers-presentations
- https://pypi.org/project/ppt-mcp
- https://dev.to/grove_chatforest/presentation-slides-mcp-servers-powerpoint-google-slides-keynote-canva-and-more-1gna
- https://arxiv.org/html/2511.15253
- README của các repo trong bảng mục 2 (đọc ngày 2026-12-14)
