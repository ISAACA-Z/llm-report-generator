"""Rebuild the eight source texts, four generation packets and 24 judge requests.

Use a new output directory. Install the pinned pypdf version first. With
--from-dir, read SOURCE_ID/original.pdf or original.html without network access.
"""
import argparse
import hashlib
import html
import io
import json
import re
import tempfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

STUDY = Path(__file__).resolve().parents[1] / "replication" / "heldout_comparison_14"


def read(path):
    return json.loads(path.read_bytes())


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write_record(path, record, expected=None):
    data = (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode()
    if expected and sha(data) != expected:
        raise ValueError(f"Reconstruction differs from archive: {path.name}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


class ReleaseBody(HTMLParser):
    """Render the publisher's release-body section with the study's spacing."""
    def __init__(self):
        super().__init__()
        self.tokens = []
        self.hidden = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("style", "script", "svg", "noscript"):
            self.hidden += 1
        if tag in ("p", "li", "div", "tr", "br", "h1", "h2", "h3", "h4"):
            self.tokens.append("\n")

    def handle_endtag(self, tag):
        if tag in ("style", "script", "svg", "noscript"):
            self.hidden -= 1
        if tag in ("p", "li", "div", "tr"):
            self.tokens.append("\n")

    def handle_data(self, data):
        if self.hidden == 0:
            self.tokens.append(data)


def extract(data, record):
    if record["raw_file"].endswith(".pdf"):
        from pypdf import PdfReader
        pages = PdfReader(io.BytesIO(data)).pages
        return "".join(f"\n--- Page {i} ---\n{page.extract_text() or ''}"
                       for i, page in enumerate(pages, 1)).strip()
    page = data.decode("utf-8", errors="replace")
    marker = '<section class="release-body container">'
    start = page.index(marker)
    end = page.index("</section>", start) + len("</section>")
    parser = ReleaseBody()
    parser.feed(page[start:end])
    parser.close()
    spaced = re.sub(r"[ \t\r\f\v]+", " ", html.unescape(" ".join(parser.tokens)))
    return re.sub(r"\n\s*\n+", "\n\n", spaced).strip()


def restore(work, originals):
    texts, provenance = {}, {}
    for doc, record in read(STUDY / "source_records.json").items():
        if originals:
            data = (originals / doc / record["raw_file"]).read_bytes()
        else:
            request = Request(record["url"], headers={"User-Agent": "DissertationReplication/1.0"})
            with urlopen(request, timeout=45) as response:
                data = response.read(record["limits"]["bytes"] + 1)
        if len(data) > record["limits"]["bytes"]:
            raise ValueError(f"Document exceeds recorded byte limit: {doc}")
        text = extract(data, record)
        raw_hash = sha(data)
        if sha(text.encode()) != record["text_sha256"]:
            raise ValueError(f"{doc}: extracted text differs from the frozen input")
        folder = work / "sources" / doc
        folder.mkdir(parents=True)
        (folder / record["raw_file"]).write_bytes(data)
        (folder / "extracted.txt").write_bytes(text.encode())
        texts[doc] = text
        provenance[doc] = {"downloaded_sha256": raw_hash, "frozen_raw_sha256": record["raw_sha256"],
                           "raw_matches": raw_hash == record["raw_sha256"], "text_sha256": record["text_sha256"]}
        print(f"{doc}: exact text; archived raw bytes match = {provenance[doc]['raw_matches']}")
    write_record(work / "restoration.json", provenance)

    packets = {}
    for name, entry in read(STUDY / "packet_templates.json").items():
        packet = entry["packet"]
        for source in packet["uploaded"] + packet["web"]:
            source["text"] = texts[source["document_id"]]
        write_record(work / "evidence" / name, packet, entry["sha256"])
        packets[name] = packet

    tasks = {row["id"]: row for row in read(STUDY / "tasks.json")}
    rubric = read(STUDY / "judge_rubric.json")
    hashes = read(STUDY / "judge_request_hashes.json")
    for job in read(STUDY / "jobs.json"):
        run = job["run_id"]
        task = tasks[job["task_id"]]
        packet = packets[Path(task["evidence_path"]).name]
        sources = [{"citation": f"[S{i}]", "title": source["title"], "text": source["text"]}
                   for i, source in enumerate(packet["uploaded"] + packet["web"], 1)]
        report = (STUDY / "runs" / run / "evaluated_report.md").read_bytes()
        user = {"request": task["common_input"], "business_reference": task["highlights"],
                "criteria": rubric["criteria"], "report": report.decode(), "sources": sources}
        request = {"system": rubric["system"], "user": user, "report_sha256": sha(report)}
        write_record(work / "judge" / run / "request.json", request, hashes[run])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--from-dir", type=Path)
    args = parser.parse_args()
    target = args.output.resolve()
    if target.exists():
        parser.error("Choose a new output directory")
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as temporary:
        work = Path(temporary) / "verified"
        restore(work, args.from_dir)
        work.rename(target)
    print(f"Verified 8 source texts, 4 evidence packets and 24 judge requests in {target}")


if __name__ == "__main__":
    main()
