#!/usr/bin/env python3
"""DS9 BackupCheck 1.3.0 — local, read-only SHA-256 backup verification."""
import argparse
import datetime as dt
import hashlib
import html
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import sys
import tempfile
import time
import unittest

VERSION = "1.3.0"
LIMIT = 200_000
MAX_MANIFEST = 100 * 1024 * 1024
CHUNK = 1024 * 1024

def utc():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def is_link(s):
    return stat.S_ISLNK(s.st_mode) or bool(getattr(s, "st_file_attributes", 0) & 0x400)

def root_dir(value):
    p = Path(value).absolute()
    s = p.lstat()
    if is_link(s) or not stat.S_ISDIR(s.st_mode):
        raise ValueError("Choose a real directory, not a symlink or junction.")
    return p.resolve(strict=True)

def fingerprint(s):
    return (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)

class ScanCancelled(RuntimeError):
    """A cancelled scan never produces a verification report."""


def check_cancel(cancel):
    if cancel is not None and cancel():
        raise ScanCancelled("Verification cancelled; no result produced.")


def hash_file(path, cancel=None):
    check_cancel(cancel)
    before = path.lstat()
    if is_link(before) or not stat.S_ISREG(before.st_mode):
        raise ValueError("Not a regular file, or link/reparse point")
    flags = os.O_RDONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    stream = path.open("rb") if os.name == "nt" else os.fdopen(os.open(path, flags), "rb")
    with stream:
        opened = os.fstat(stream.fileno())
        # Windows path and handle stat implementations can report different
        # identity/timestamp fields. Compare stable metadata within each API.
        cross_match = (before.st_size == opened.st_size and
                       before.st_mtime_ns // 1_000_000_000 == opened.st_mtime_ns // 1_000_000_000) if os.name == "nt" else fingerprint(before) == fingerprint(opened)
        if not stat.S_ISREG(opened.st_mode) or not cross_match:
            raise ValueError("File changed before read")
        digest = hashlib.sha256()
        n = 0
        while True:
            check_cancel(cancel)
            data = stream.read(CHUNK)
            if not data:
                break
            digest.update(data)
            n += len(data)
        after = os.fstat(stream.fileno())
    current = path.lstat()
    if is_link(current) or fingerprint(opened) != fingerprint(after) or fingerprint(before) != fingerprint(current) or n != before.st_size:
        raise ValueError("File changed while hashing")
    return {"size": n, "sha256": digest.hexdigest()}

def scan(directory, cancel=None, progress=None):
    check_cancel(cancel)
    root = root_dir(directory)
    files, issues = {}, []
    directories = [root]
    seen = 0
    last_update = 0.0
    while directories:
        check_cancel(cancel)
        folder = directories.pop()
        try:
            s = folder.lstat()
            if is_link(s) or not stat.S_ISDIR(s.st_mode):
                raise ValueError("Directory changed or is a link")
            with os.scandir(folder) as iterator:
                for entry in iterator:
                    check_cancel(cancel)
                    seen += 1
                    now = time.monotonic()
                    if progress is not None and now - last_update >= 0.2:
                        progress(seen, len(files))
                        last_update = now
                    if seen > LIMIT:
                        raise RuntimeError("Scan entry limit exceeded; split into smaller folders")
                    p = Path(entry.path)
                    rel = p.relative_to(root).as_posix()
                    try:
                        info = p.lstat()
                        if is_link(info):
                            issues.append({"path": rel, "reason": "Link or junction not followed"})
                        elif stat.S_ISDIR(info.st_mode):
                            directories.append(p)
                        elif stat.S_ISREG(info.st_mode):
                            files[rel] = hash_file(p, cancel)
                        else:
                            issues.append({"path": rel, "reason": "Special file not read"})
                    except (OSError, ValueError) as exc:
                        issues.append({"path": rel, "reason": str(exc)})
        except (OSError, ValueError) as exc:
            issues.append({"path": folder.relative_to(root).as_posix(), "reason": str(exc)})
    check_cancel(cancel)
    if progress is not None:
        progress(seen, len(files))
    return {"schema": "ds9-backupcheck/v1", "created": utc(),
            "algorithm": "sha256", "files": files, "issues": issues}

def safe_path_name(value):
    if not isinstance(value, str) or not value or len(value) > 32768 or "\x00" in value:
        return False
    parts = value.split("/")
    return not any(p in ("", ".", "..") for p in parts) and not PurePosixPath(value).is_absolute()

def validate(manifest):
    if not isinstance(manifest, dict) or manifest.get("schema") != "ds9-backupcheck/v1" or manifest.get("algorithm") != "sha256":
        raise ValueError("Unrecognised manifest format")
    files = manifest.get("files")
    issues = manifest.get("issues")
    if not isinstance(files, dict) or len(files) > LIMIT or not isinstance(issues, list) or len(issues) > LIMIT:
        raise ValueError("Invalid manifest file or issue list")
    for name, item in files.items():
        if not safe_path_name(name) or not isinstance(item, dict):
            raise ValueError("Invalid manifest entry")
        size, digest = item.get("size"), item.get("sha256")
        if type(size) is not int or size < 0 or not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise ValueError("Invalid size or SHA-256 checksum")
    for issue in issues:
        if not isinstance(issue, dict) or not isinstance(issue.get("path"), str) or not isinstance(issue.get("reason"), str):
            raise ValueError("Invalid issue record")
    return manifest

def no_duplicates(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("Duplicate JSON key")
        obj[key] = value
    return obj

def load_manifest(path):
    p = Path(path)
    info = p.lstat()
    if is_link(info) or not stat.S_ISREG(info.st_mode) or info.st_size > MAX_MANIFEST:
        raise ValueError("Manifest must be a regular file smaller than 100 MiB")
    with p.open("rb") as file:
        raw = file.read(MAX_MANIFEST + 1)
    if len(raw) > MAX_MANIFEST:
        raise ValueError("Manifest size limit exceeded")
    return validate(json.loads(raw, object_pairs_hook=no_duplicates))

def compare(expected, actual):
    expected, actual = validate(expected), validate(actual)
    a, b = expected["files"], actual["files"]
    shared = a.keys() & b.keys()
    # Optional metadata does not establish a content difference.
    changed = sorted(k for k in shared if a[k]["size"] != b[k]["size"]
                     or a[k]["sha256"] != b[k]["sha256"])
    missing, extra = sorted(a.keys() - b.keys()), sorted(b.keys() - a.keys())
    matched = len(shared) - len(changed)
    incomplete = bool(expected["issues"] or actual["issues"])
    status = "INCOMPLETE" if incomplete else "DIFFERENT" if changed or missing or extra else "MATCH"
    if not a and not b and status == "MATCH":
        status = "EMPTY"
    return {"schema": "ds9-backupcheck-report/v1", "created": utc(), "status": status,
            "expected_files": len(a), "actual_files": len(b), "matched": matched,
            "expected_bytes": sum(x["size"] for x in a.values()),
            "actual_bytes": sum(x["size"] for x in b.values()),
            "changed": changed, "missing": missing, "extra": extra,
            "reference_issues": expected["issues"], "backup_issues": actual["issues"]}

def separate(a, b):
    if a == b or a in b.parents or b in a.parents:
        raise ValueError("Choose separate, non-overlapping source and backup directories.")

def compare_dirs(source, backup, cancel=None, progress=None):
    a, b = root_dir(source), root_dir(backup)
    separate(a, b)
    first = scan(a, cancel, (lambda n,f: progress(1,n,f)) if progress else None)
    second = scan(b, cancel, (lambda n,f: progress(2,n,f)) if progress else None)
    check_cancel(cancel)
    result = compare(first, second)
    check_cancel(cancel)
    return result

def save_new(path, data, protected=()):
    encoded = (json.dumps(data, ensure_ascii=True, indent=2, sort_keys=True) + "\n").encode("utf-8")
    save_bytes(path, encoded, protected)

def save_bytes(path, encoded, protected=()):
    target = Path(path).absolute()
    parent = target.parent.resolve(strict=True)
    target = parent / target.name
    for root in protected:
        root = root_dir(root)
        if target == root or root in target.parents:
            raise ValueError("Save reports and manifests outside the scanned folders.")
    if len(encoded) > MAX_MANIFEST:
        raise ValueError("Report or manifest exceeds 100 MiB limit")
    # O_EXCL prevents overwriting an existing file or following a destination symlink.
    fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_BINARY", 0), 0o600)
    with os.fdopen(fd, "wb") as file:
        file.write(encoded)
        file.flush()
        os.fsync(file.fileno())

def html_report(report):
    """Static, escaped, offline HTML report; never execute filename content."""
    e = lambda value: html.escape(str(value), quote=True)
    status = report["status"]
    sections = []
    for label, key in (("Missing files", "missing"), ("Changed files", "changed"), ("Additional files", "extra")):
        rows = "".join("<li><code>" + e(repr(x)) + "</code></li>" for x in report[key][:10000])
        remaining = len(report[key]) - min(len(report[key]), 10000)
        sections.append(f"<section><h2>{label} ({len(report[key]):,})</h2>" +
                        ("<ul>" + rows + "</ul>" if rows else "<p>None reported.</p>") +
                        (f"<p>{remaining:,} more; use a full JSON report.</p>" if remaining else "") + "</section>")
    for label,key in (("Reference scan issues","reference_issues"),("Backup scan issues","backup_issues")):
        rows = "".join("<li><code>" + e(repr(x["path"])) + "</code> — " + e(repr(x["reason"])) + "</li>" for x in report[key][:10000])
        sections.append(f"<section><h2>{label} ({len(report[key]):,})</h2>" +
                        ("<ul>" + rows + "</ul>" if rows else "<p>None reported.</p>") +
                        ("<p>Additional issues omitted; use JSON for the complete list.</p>" if len(report[key])>10000 else "")+"</section>")
    return """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>DS9 BackupCheck | Verification report</title>
<style>body{margin:0;background:#f2f6fa;color:#15263a;font:16px/1.6 system-ui,sans-serif}header{background:#142a40;color:white;padding:30px max(24px,calc((100vw - 1000px)/2))}main{max-width:1000px;margin:auto;padding:24px}section{background:white;border:1px solid #cad8e6;border-radius:8px;padding:20px;margin:16px 0}h1,h2{line-height:1.2}code{overflow-wrap:anywhere;white-space:pre-wrap}li{margin:8px 0}.metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}.metric{border:1px solid #cad8e6;padding:15px;border-radius:8px}.metric b{display:block;font-size:24px}@media print{body{background:white}header{color:#111;background:white}section{break-inside:avoid}}</style></head><body><header><small>DIGITAL SOLUTION 9 / BACKUP VERIFICATION</small><h1>""" + e(status) + """</h1></header><main><p>Report time: """ + e(report["created"]) + """</p><section><h2>Verification summary</h2><div class="metrics">""" + "".join(
        f'<div class="metric"><b>{value:,}</b>{label}</div>' for label,value in
        (("Expected files",report["expected_files"]),("Matching files",report["matched"]),("Missing",len(report["missing"])),("Changed",len(report["changed"])),("Additional",len(report["extra"])),("Scan issues",len(report["reference_issues"])+len(report["backup_issues"])))) + """</div><p>Only relative paths and regular file content are compared. A match does not establish application recoverability.</p></section>""" + "".join(sections) + """<p>Private report: may contain sensitive filenames. No external resources or scripts are included. SHA-256 checks are not an authenticated audit.</p></main></body></html>"""

def save_html(path, report, protected=()):
    save_bytes(path, html_report(report).encode("utf-8"), protected)

def demo():
    with tempfile.TemporaryDirectory(prefix="ds9-backupcheck-demo-") as name:
        a,b=Path(name)/"reference",Path(name)/"backup"
        a.mkdir();b.mkdir()
        (a/"family-photo.txt").write_text("synthetic photo")
        (b/"family-photo.txt").write_text("synthetic photo")
        (a/"accounts.txt").write_text("original")
        (b/"accounts.txt").write_text("modified")
        (a/"important.txt").write_text("missing")
        (b/"unexpected.txt").write_text("extra")
        report=compare_dirs(a,b)
        if report["status"]!="DIFFERENT" or report["matched"]!=1 or len(report["missing"])!=1 or len(report["changed"])!=1 or len(report["extra"])!=1:
            raise RuntimeError("Demo result did not match expectations")
        print(summary(report))
        print("PASS: synthetic demonstration; no personal files opened.")
        return 0

def summary(report, maximum=30):
    lines = [f"DS9 BackupCheck | {report['status']}",
             f"Matching files: {report['matched']:,} / {report['expected_files']:,} expected",
             f"Missing: {len(report['missing']):,} | Changed: {len(report['changed']):,} | Extra: {len(report['extra']):,}",
             f"Scan issues: {len(report['reference_issues']) + len(report['backup_issues']):,}",
             "Only selected regular file contents and relative paths are compared."]
    for label, key in (("MISSING","missing"),("CHANGED","changed"),("EXTRA","extra")):
        for name in report[key][:maximum]:
            lines.append(f"{label}: {name!r}")
        if len(report[key]) > maximum:
            lines.append(f"... {len(report[key])-maximum:,} more; export the JSON report.")
    for key in ("reference_issues", "backup_issues"):
        for issue in report[key][:maximum]:
            lines.append(f"UNVERIFIED: {issue['path']!r}: {issue['reason']!r}")
    return "\n".join(lines)

def exit_code(report):
    return {"MATCH": 0, "DIFFERENT": 1, "INCOMPLETE": 2, "EMPTY": 2}[report["status"]]

AR_GUI = {
    "DS9 BackupCheck | Verify your backup": "DS9 BackupCheck | التحقق من النسخ الاحتياطية",
    "Your backup deserves proof.": "اطمئن إلى سلامة نسخك الاحتياطية.",
    "Compare an original folder and its backup with SHA-256. No files are uploaded, copied or deleted.": "قارن المجلد الأصلي بنسخته الاحتياطية باستخدام SHA-256 دون رفع الملفات أو تعديلها أو حذفها.",
    "Original / trusted reference": "المجلد الأصلي الموثوق",
    "Backup / restored folder": "النسخة الاحتياطية أو المجلد المستعاد",
    "Browse": "استعراض",
    "Choose two separate folders to begin.": "اختر مجلدين منفصلين للبدء.",
    "Verification could not complete.": "تعذّر إكمال التحقق.",
    "Verification result: ": "نتيجة التحقق: ",
    "Choose folders": "اختيار المجلدات",
    "Select both folders.": "يرجى اختيار المجلدين.",
    "Reading selected files locally. Large backups may take time.": "يجري فحص الملفات محلياً. قد يستغرق فحص النسخ الكبيرة بعض الوقت.",
    "Verification in progress...": "جارٍ التحقق من الملفات...",
    "HTML report": "تقرير HTML",
    "JSON report": "تقرير JSON",
    "Saved": "تم الحفظ",
    "Report saved. It may contain private filenames.": "تم حفظ التقرير. قد يحتوي على أسماء ملفات خاصة.",
    "Not saved": "لم يُحفظ التقرير",
    "Verify backup": "تحقق من النسخة",
    "Export report": "تصدير التقرير",
    "A match is not a complete restore test. Keep the trusted original and test recovery separately.": "تطابق الملفات ليس اختبار استعادة كاملاً. احتفظ بالأصل الموثوق واختبر الاستعادة بصورة مستقلة."
}
AR_STATUS = {"MATCH":"متطابقة","DIFFERENT":"توجد اختلافات","INCOMPLETE":"فحص غير مكتمل","EMPTY":"لا توجد ملفات"}

def localized_summary(report, language):
    if language == "en":
        return summary(report)
    lines = [
        "نتيجة التحقق: " + AR_STATUS[report["status"]],
        f"الملفات المتطابقة: {report['matched']:,} من {report['expected_files']:,}",
        f"المفقودة: {len(report['missing']):,} | المعدّلة: {len(report['changed']):,} | الإضافية: {len(report['extra']):,}",
        f"مشكلات الفحص: {len(report['reference_issues']) + len(report['backup_issues']):,}",
        "تقتصر المقارنة على محتوى الملفات العادية ومساراتها النسبية."
    ]
    for label, key in (("مفقود","missing"),("معدّل","changed"),("إضافي","extra")):
        for name in report[key][:30]:
            lines.append(f"{label}: {name!r}")
        if len(report[key]) > 30:
            lines.append(f"نتائج إضافية: {len(report[key])-30:,}؛ صدّر تقرير JSON لعرضها.")
    for key in ("reference_issues","backup_issues"):
        for issue in report[key][:30]:
            lines.append(f"لم يتم التحقق: {issue['path']!r}: {issue['reason']!r}")
    return "\n".join(lines)

def gui(language="en"):
    def tr(value):
        return AR_GUI.get(value,value) if language == "ar" else value
    anchor = "e" if language == "ar" else "w"
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk
    import threading
    import queue
    updates = queue.Queue()
    cancellation = threading.Event()
    root = tk.Tk()
    root.title(tr("DS9 BackupCheck | Verify your backup"))
    root.geometry("900x720")
    root.minsize(580, 500)
    outer = ttk.Frame(root, padding=22)
    outer.pack(fill="both", expand=True)
    ttk.Label(outer, text=tr("Your backup deserves proof."), font=("TkDefaultFont", 22, "bold")).pack(anchor=anchor)
    ttk.Label(outer, text=tr("Compare an original folder and its backup with SHA-256. No files are uploaded, copied or deleted."), wraplength=760).pack(anchor=anchor, pady=(4,18))
    source, backup = tk.StringVar(), tk.StringVar()
    controls = []
    for label, var in ((tr("Original / trusted reference"), source), (tr("Backup / restored folder"), backup)):
        ttk.Label(outer, text=label).pack(anchor=anchor)
        row = ttk.Frame(outer)
        row.pack(fill="x", pady=(3,10))
        entry = ttk.Entry(row, textvariable=var)
        entry.pack(side="left", fill="x", expand=True)
        def browse(v=var):
            chosen = filedialog.askdirectory(parent=root, mustexist=True)
            if chosen: v.set(chosen)
        btn = ttk.Button(row, text=tr("Browse"), command=browse)
        btn.pack(side="left", padx=(8,0))
        controls.extend([entry,btn])
    status = tk.StringVar(value=tr("Choose two separate folders to begin."))
    result = {"report": None, "roots": None}
    ttk.Label(outer, textvariable=status, wraplength=760).pack(anchor=anchor, pady=(6,8))
    meter = ttk.Progressbar(outer, mode="indeterminate")
    meter.pack(fill="x", pady=(0,8))
    text = tk.Text(outer, wrap="word", height=15, state="disabled", font=("TkFixedFont", 10))
    text.pack(fill="both", expand=True)
    buttons = ttk.Frame(outer)
    buttons.pack(fill="x", pady=(10,0))
    def display(value):
        text.configure(state="normal")
        text.delete("1.0", "end")
        text.insert("1.0", value)
        if language == "ar":
            text.tag_configure("rtl",justify="right")
            text.tag_add("rtl","1.0","end")
        text.configure(state="disabled")
    def finish(report, error, roots):
        for widget in controls: widget.configure(state="normal")
        run.configure(state="normal")
        cancel_button.configure(state="disabled")
        meter.stop()
        if cancellation.is_set():
            status.set("أُلغي التحقق" if language == "ar" else "Verification cancelled")
            display("لم تُنشأ نتيجة تحقق." if language == "ar" else "No verification result was produced.")
            return
        if error:
            status.set(tr("Verification could not complete."))
            display(str(error))
        else:
            result.update(report=report, roots=roots)
            status.set(tr("Verification result: ") + (AR_STATUS[report["status"]] if language == "ar" else report["status"]))
            display(localized_summary(report,language))
            export.configure(state="normal")
    def start():
        roots = (source.get().strip(), backup.get().strip())
        if not all(roots):
            messagebox.showwarning(tr("Choose folders"), tr("Select both folders."), parent=root)
            return
        cancellation.clear()
        result.update(report=None, roots=None)
        cancel_button.configure(state="normal")
        meter.start(12)
        export.configure(state="disabled")
        run.configure(state="disabled")
        for widget in controls: widget.configure(state="disabled")
        status.set(tr("Reading selected files locally. Large backups may take time."))
        display(tr("Verification in progress..."))
        def work():
            try:
                report = compare_dirs(*roots, cancel=cancellation.is_set,
                                      progress=lambda phase,entries,files: updates.put(("progress",phase,entries,files)))
                updates.put(("done",report,None,roots))
            except Exception as exc:
                updates.put(("done",None,str(exc),roots))
        threading.Thread(target=work, daemon=True).start()
    def export_report():
        path = filedialog.asksaveasfilename(parent=root, defaultextension=".html", filetypes=[(tr("HTML report"), "*.html"), (tr("JSON report"), "*.json")])
        if path:
            try:
                (save_html if Path(path).suffix.lower()==".html" else save_new)(path, result["report"], result["roots"])
                messagebox.showinfo(tr("Saved"), tr("Report saved. It may contain private filenames."), parent=root)
            except (OSError, ValueError) as exc:
                messagebox.showerror(tr("Not saved"), str(exc), parent=root)
    run = ttk.Button(buttons, text=tr("Verify backup"), command=start)
    run.pack(side="left")
    export = ttk.Button(buttons, text=tr("Export report"), command=export_report, state="disabled")
    export.pack(side="left", padx=10)
    def cancel_scan():
        cancellation.set()
        cancel_button.configure(state="disabled")
        status.set("جارٍ إلغاء التحقق..." if language == "ar" else "Cancelling verification...")
    cancel_button = ttk.Button(buttons, text="إلغاء" if language == "ar" else "Cancel scan", command=cancel_scan, state="disabled")
    cancel_button.pack(side="left")
    ttk.Label(outer, text=tr("A match is not a complete restore test. Keep the trusted original and test recovery separately."), wraplength=760).pack(anchor=anchor, pady=(10,0))
    def poll():
        try:
            while True:
                kind,*data = updates.get_nowait()
                if kind == "done":
                    finish(*data)
                elif not cancellation.is_set():
                    phase,entries,files = data
                    status.set(f"المرحلة {phase}/2 — العناصر: {entries:,}، الملفات المفحوصة: {files:,}" if language == "ar" else f"Phase {phase}/2 — entries visited: {entries:,}; files hashed: {files:,}")
        except queue.Empty:
            pass
        root.after(100,poll)
    root.after(100,poll)
    root.protocol("WM_DELETE_WINDOW", lambda: (cancellation.set(), root.destroy()))
    root.mainloop()
    return 0

class Checks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.a, self.b = self.root / "a", self.root / "b"
        self.a.mkdir()
        self.b.mkdir()
    def tearDown(self):
        self.tmp.cleanup()
    def put(self, folder, name, value):
        p = folder / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(value)
    def test_optional_metadata(self):
        self.put(self.a,"hello.txt",b"hello")
        reference = scan(self.a)
        reference["files"]["hello.txt"]["note"] = "archived"
        self.assertEqual(compare(reference, scan(self.a))["status"], "MATCH")

    def test_match(self):
        for p in (self.a,self.b): self.put(p,"x/hello.txt",b"hello")
        self.assertEqual(compare_dirs(self.a,self.b)["status"],"MATCH")
    def test_same_size_changed(self):
        self.put(self.a,"x",b"abc"); self.put(self.b,"x",b"abd")
        self.assertEqual(compare_dirs(self.a,self.b)["changed"],["x"])
    def test_missing_extra(self):
        self.put(self.a,"missing",b"x"); self.put(self.b,"extra",b"y")
        r=compare_dirs(self.a,self.b)
        self.assertEqual((r["missing"],r["extra"],exit_code(r)),(["missing"],["extra"],1))
    def test_empty(self):
        self.assertEqual(exit_code(compare_dirs(self.a,self.b)),2)
    def test_zero_byte(self):
        for p in (self.a,self.b): self.put(p,"empty",b"")
        self.assertEqual(compare_dirs(self.a,self.b)["status"],"MATCH")
    def test_overlap(self):
        with self.assertRaises(ValueError): compare_dirs(self.a,self.a)
        with self.assertRaises(ValueError): compare_dirs(self.root,self.a)
    def test_manifest_roundtrip(self):
        for p in (self.a,self.b): self.put(p,"data",b"abc")
        target=self.root/"manifest.json"
        save_new(target,scan(self.a),[self.a])
        self.assertEqual(compare(load_manifest(target),scan(self.b))["status"],"MATCH")
    def test_no_overwrite(self):
        path=self.root/"report.json"; path.write_text("keep")
        with self.assertRaises(FileExistsError): save_new(path,{})
        self.assertEqual(path.read_text(),"keep")
    def test_no_output_in_source(self):
        with self.assertRaises(ValueError): save_new(self.a/"report.json",{},[self.a])
    def test_bad_manifest(self):
        m=scan(self.a);m["files"]["../escape"]={"size":1,"sha256":"0"*64}
        with self.assertRaises(ValueError): validate(m)
    def test_duplicate_json(self):
        p=self.root/"duplicate.json";p.write_text('{"schema":1,"schema":2}')
        with self.assertRaises(ValueError): load_manifest(p)
    def test_symlink(self):
        self.put(self.a,"real",b"abc")
        try: (self.a/"link").symlink_to(self.a/"real")
        except (OSError,NotImplementedError): self.skipTest("Symlink creation unavailable")
        r=compare_dirs(self.a,self.b)
        self.assertEqual(r["status"],"INCOMPLETE")
        self.assertEqual(r["reference_issues"][0]["path"],"link")
    def test_unicode_name(self):
        name = "photo-\u00e9t\u00e9-\u0639\u0631\u0628\u064a.txt"
        for p in (self.a,self.b): self.put(p,name,b"test")
        report = compare_dirs(self.a,self.b)
        self.assertEqual(report["status"],"MATCH",repr(report))
        self.assertEqual(report["matched"],1,repr(report))
    def test_html_escapes(self):
        r=compare_dirs(self.a,self.b)
        r["missing"]=["<script>alert(1)</script>"]
        rendered=html_report(r)
        self.assertIn("&lt;script&gt;",rendered)
        self.assertNotIn("<script>",rendered)
        self.assertIn("Content-Security-Policy",rendered)
    def test_html_no_overwrite(self):
        r=compare_dirs(self.a,self.b)
        target=self.root/"report.html"
        save_html(target,r,[self.a,self.b])
        with self.assertRaises(FileExistsError): save_html(target,r,[self.a,self.b])
        with self.assertRaises(ValueError): save_html(self.a/"report.html",r,[self.a,self.b])
    def test_arabic_summary(self):
        r=compare_dirs(self.a,self.b)
        self.assertIn(AR_STATUS["EMPTY"],localized_summary(r,"ar"))
        self.assertEqual(localized_summary(r,"en"),summary(r))
    def test_cancel_before_scan(self):
        with self.assertRaises(ScanCancelled): compare_dirs(self.a,self.b,cancel=lambda: True)
    def test_cancel_during_hash(self):
        self.put(self.a,"large",b"x"*(CHUNK*2))
        calls=[0]
        def cancel():
            calls[0]+=1
            return calls[0]>=3
        with self.assertRaises(ScanCancelled): hash_file(self.a/"large",cancel)
    def test_scan_progress(self):
        for p in (self.a,self.b): self.put(p,"x",b"hello")
        updates=[]
        r=compare_dirs(self.a,self.b,progress=lambda *x:updates.append(x))
        self.assertEqual(r["status"],"MATCH")
        self.assertIn((1,1,1),updates)
        self.assertIn((2,1,1),updates)
    def test_known_sha256(self):
        self.put(self.a,"test",b"abc")
        self.assertEqual(scan(self.a)["files"]["test"]["sha256"],"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
    def test_incomplete_takes_precedence(self):
        a,b=scan(self.a),scan(self.b)
        a["issues"].append({"path":"unknown","reason":"not readable"})
        self.assertEqual(compare(a,b)["status"],"INCOMPLETE")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version=VERSION)
    sub=parser.add_subparsers(dest="command",required=True)
    c=sub.add_parser("compare",help="Compare two separate folders")
    c.add_argument("source"); c.add_argument("backup"); c.add_argument("--report"); c.add_argument("--html")
    s=sub.add_parser("snapshot",help="Record a trusted folder's SHA-256 manifest")
    s.add_argument("source"); s.add_argument("manifest")
    v=sub.add_parser("verify",help="Compare a folder against a trusted manifest")
    v.add_argument("manifest");v.add_argument("backup");v.add_argument("--report");v.add_argument("--html")
    sub.add_parser("demo",help="Run a synthetic comparison without selecting personal files")
    g=sub.add_parser("gui",help="Open the desktop folder comparison interface")
    g.add_argument("--lang",choices=["en","ar"],default="en")
    sub.add_parser("self-test",help="Run offline tests using temporary synthetic files")
    args=parser.parse_args()
    try:
        if args.command=="self-test":
            return 0 if unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Checks)).wasSuccessful() else 2
        if args.command=="demo":
            return demo()
        if args.command=="gui":
            return gui(args.lang)
        if args.command=="snapshot":
            data=scan(args.source)
            if data["issues"] or not data["files"]:
                print("Snapshot refused: empty or incomplete scan.",file=sys.stderr)
                for issue in data["issues"][:30]: print(repr(issue),file=sys.stderr)
                return 2
            save_new(args.manifest,data,[args.source])
            print(f"Manifest saved: {len(data['files']):,} files. Protect this trusted baseline.")
            return 0
        if args.command=="compare":
            report=compare_dirs(args.source,args.backup)
            protected=[args.source,args.backup]
        else:
            report=compare(load_manifest(args.manifest),scan(args.backup))
            protected=[args.backup]
        print(summary(report))
        if args.report:
            save_new(args.report,report,protected)
        if args.html:
            save_html(args.html,report,protected)
        return exit_code(report)
    except (OSError,ValueError,RuntimeError,ImportError) as exc:
        print(f"Verification stopped: {exc}",file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("Cancelled; no source files modified.",file=sys.stderr)
        return 2

if __name__=="__main__":
    sys.exit(main())
