"""Render deck ra PNG từng slide: LibreOffice → PDF → pdftoppm.

Ảnh LibreOffice không giống hệt Canva. Dùng để bắt tràn chữ, chồng phần tử, khoảng trống;
không thay được bước xem trên Canva.
"""
from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path


class RenderError(RuntimeError):
    pass


def _find(*names: str) -> str | None:
    for n in names:
        p = shutil.which(n)
        if p:
            return p
    return None


def tools_available() -> bool:
    return bool(_find("soffice", "libreoffice") and _find("pdftoppm"))


def render(pptx: str | Path, out_dir: str | Path, dpi: int = 80, timeout: int = 180) -> list[Path]:
    soffice = _find("soffice", "libreoffice")
    pdftoppm = _find("pdftoppm")
    if not soffice or not pdftoppm:
        raise RenderError("Cần LibreOffice (soffice) và poppler (pdftoppm) trong PATH")
    pptx = Path(pptx).resolve()
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        # profile riêng để không đụng LibreOffice đang mở của người dùng
        profile = Path(tmp, "profile").as_uri()
        cmd = [soffice, f"-env:UserInstallation={profile}", "--headless",
               "--convert-to", "pdf", "--outdir", tmp, str(pptx)]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        pdf = Path(tmp, pptx.stem + ".pdf")
        if r.returncode != 0 or not pdf.exists():
            raise RenderError(f"LibreOffice không xuất được PDF: {r.stderr.strip() or r.stdout.strip()}")
        prefix = out / pptx.stem
        r = subprocess.run([pdftoppm, "-png", "-r", str(dpi), str(pdf), str(prefix)],
                           capture_output=True, text=True, timeout=timeout)
        if r.returncode != 0:
            raise RenderError(f"pdftoppm lỗi: {r.stderr.strip()}")
    return sorted(out.glob(f"{pptx.stem}-*.png"))
