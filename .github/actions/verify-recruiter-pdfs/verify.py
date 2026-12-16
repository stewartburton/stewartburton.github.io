"""Check the reviewed portfolio files where they are stored, served and built."""

from hashlib import sha256
from io import BytesIO
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[3]


def check_file(path: Path, digest: str) -> bytes:
    data = path.read_bytes()
    # Git checkouts may use CRLF on Windows. Never normalise a PDF or image.
    if path.suffix == ".html":
        data = data.replace(b"\r\n", b"\n")
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"{path} differs from the reviewed file")
    return data


def check_pdf(root: Path, source: str, pages: int, digest: str) -> None:
    path = root / source
    data = check_file(path, digest)
    for directory in ("site/public/resume", "site/dist/resume"):
        copy = root / directory / path.name
        if copy.read_bytes() != data:
            raise ValueError(f"{copy} does not match {source}")

    pdf = PdfReader(BytesIO(data), strict=True)
    if pdf.is_encrypted or len(pdf.pages) != pages:
        raise ValueError(f"{source} must have {pages} unencrypted pages")
    if any(not page.extract_text().strip() for page in pdf.pages):
        raise ValueError(f"{source} contains a page without readable text")
    print(f"{source}: pages={pages}, bytes={len(data)}, SHA-256={digest}")


def verify(root: Path) -> None:
    # Update only after reviewing the source and the exported documents together.
    check_file(
        root / "resume/source/resume.html",
        "985d8e4db400f380c449d8c8329600efcbf9d3df2fafa306acbcb8606406e5d0",
    )
    check_file(
        root / "assets/onepager/onepager.html",
        "b9c6a681442c8aad505d49bf25d24d407a77981967eb97fd964cb6ca01cf452a",
    )
    check_file(
        root / "assets/onepager/profile.jpg",
        "c146874702a5a5d310113e861d3fb5a0e50b93ffa7a9d6037f95fb9a126250b2",
    )
    check_pdf(
        root,
        "resume/Stewart_Burton_AI_DevOps_Engineer_Resume.pdf",
        2,
        "0e2c336a9ecc1f988ddd9b59fa21107728655582858e0b505971e29447a9903e",
    )
    check_pdf(
        root,
        "assets/onepager/Stewart_Burton_AI_DevOps_Engineer_Profile.pdf",
        1,
        "044e07a4516593b067b9a1714a823302ba31d22c18591d020d28acc4601b60eb",
    )


if __name__ == "__main__":
    verify(ROOT)
