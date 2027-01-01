from datetime import date
from pathlib import Path

import pymupdf
import pytest

from reality.ingestion import IngestionError, ingest_directory, ingest_file
from reality.models import Document


def write(tmp_path: Path, name: str, data: str | bytes) -> Path:
    path = tmp_path / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data.encode() if isinstance(data, str) else data)
    return path


def make_pdf(path: Path, pages: list[str], **save: object) -> Path:
    pdf = pymupdf.open()
    for text in pages:
        page = pdf.new_page()
        if text:
            page.insert_text((72, 72), text)
    pdf.set_metadata({"title": "Lab Report", "author": "R. Iyer",
                      "creationDate": "D:20240101000000"})
    pdf.save(path, **save)
    return path


def test_text_keeps_content_and_links_without_inventing_metadata(tmp_path: Path) -> None:
    doc = ingest_file(write(tmp_path, "note.txt", "Latency rose.\r\nSee https://x.org/r."))
    assert doc.content == "Latency rose.\nSee https://x.org/r."
    assert doc.links[0].url == "https://x.org/r"
    assert doc.title_is_fallback
    assert (doc.author, doc.publication_date, doc.source_url) == (None, None, None)


def test_markdown_front_matter(tmp_path: Path) -> None:
    text = ("---\ntitle: Outage\nauthor: [A, B]\ndate: 2025-03-04\nurl: https://x.org/a\n"
            "desk: infra\n---\nPer the [report](https://x.org/r), latency rose 20%.\n")
    doc = ingest_file(write(tmp_path, "a.md", text))
    assert (doc.title, doc.author) == ("Outage", "A, B")
    assert doc.publication_date == date(2025, 3, 4)
    assert doc.source_url == "https://x.org/a"
    assert doc.metadata == {"desk": "infra"}
    assert [(k.url, k.text) for k in doc.links] == [("https://x.org/r", "report")]
    assert doc.content.startswith("Per the")


def test_broken_front_matter_is_not_discarded(tmp_path: Path) -> None:
    doc = ingest_file(write(tmp_path, "a.md", "---\ntitle: [oops\n---\nBody\n"))
    assert "oops" in doc.content
    assert doc.warnings


def test_ambiguous_date_is_not_guessed(tmp_path: Path) -> None:
    doc = ingest_file(write(tmp_path, "a.md", "---\ndate: 03/04/2025\n---\nBody\n"))
    assert doc.publication_date is None
    assert doc.metadata["date"] == "03/04/2025"


def test_html_metadata_text_and_attribution(tmp_path: Path) -> None:
    html = """<!doctype html><html><head><title>T</title>
    <meta name="author" content="N. Rao">
    <meta property="article:published_time" content="2025-03-04T10:00:00Z">
    <link rel="canonical" href="https://x.org/a"></head><body>
    <nav>Home</nav><!-- hidden --><script>var a=1</script>
    <p>Latency <b>rose</b>
    by 20%.</p><footer>Source: <a href="https://x.org/r">Ops report</a></footer>
    </body></html>"""
    doc = ingest_file(write(tmp_path, "a.html", html))
    assert doc.content == "Latency rose by 20%.\n\nSource: Ops report"
    assert (doc.title, doc.author) == ("T", "N. Rao")
    assert doc.publication_date == date(2025, 3, 4)
    assert doc.source_url == "https://x.org/a"
    assert doc.links[0].url == "https://x.org/r"


def test_pdf_page_offsets_and_creation_date(tmp_path: Path) -> None:
    doc = ingest_file(make_pdf(tmp_path / "a.pdf", ["First page.", "", "Third page."]))
    assert [(p.page, doc.content[p.start:p.end]) for p in doc.pages] == [
        (1, "First page."), (3, "Third page.")]
    assert (doc.title, doc.author) == ("Lab Report", "R. Iyer")
    assert doc.publication_date is None
    assert "creationDate" in doc.metadata
    assert any("page 2" in w for w in doc.warnings)


@pytest.mark.parametrize(("name", "data"), [
    ("empty.txt", "   \n"),
    ("binary.txt", b"abc\x00def"),
    ("broken.pdf", b"not a pdf"),
    ("image.png", b"\x89PNG"),
])
def test_bad_files_raise(tmp_path: Path, name: str, data: str | bytes) -> None:
    with pytest.raises(IngestionError):
        ingest_file(write(tmp_path, name, data))


def test_encrypted_pdf_raises(tmp_path: Path) -> None:
    path = make_pdf(tmp_path / "s.pdf", ["secret"], encryption=pymupdf.PDF_ENCRYPT_AES_256,
                    user_pw="u", owner_pw="o")
    with pytest.raises(IngestionError, match="password"):
        ingest_file(path)


def test_directory_identical_copies_stay_distinct_and_failures_isolated(tmp_path: Path) -> None:
    write(tmp_path, "a.txt", "Same words.")
    write(tmp_path, "sub/b.txt", "Same words.")
    write(tmp_path, "bad.pdf", b"junk")
    write(tmp_path, "data.csv", "x")
    write(tmp_path, ".hidden/c.txt", "no")
    report = ingest_directory(tmp_path)
    a, b = report.documents
    assert a.content_sha256 == b.content_sha256
    assert a.document_id != b.document_id
    assert [f.location for f in report.failures] == ["bad.pdf"]
    assert report.skipped == ["data.csv"]
    assert ingest_directory(tmp_path).documents == report.documents
    assert Document.model_validate_json(a.model_dump_json()) == a
