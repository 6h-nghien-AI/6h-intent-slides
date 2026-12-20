"""Engine dựng deck cho intent-slides, viết bằng python-pptx (quyết định 0004).

Các phần:
- ``helpers``: hàm dựng phần tử đã sửa sẵn các lỗi biết trước (M0 và bản chạy thử 0004)
- ``template``: đọc template .pptx của người dùng ra token JSON
- ``readback``: đọc ngược deck đã sinh (chữ, ``sources``, notes) cho đối chiếu ngược lớp 1–2
- ``render``: render deck ra PNG từng slide bằng LibreOffice để tự soát lỗi
"""

__version__ = "0.1.0"
