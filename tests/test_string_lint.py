import importlib.util
import pathlib
import tempfile

P = pathlib.Path(__file__).resolve().parents[1] / "skills/ux-writer-agent/scripts/string_lint.py"
spec = importlib.util.spec_from_file_location("string_lint", P)
sl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sl)


def test_placeholders_kinds():
    assert sl.placeholders("Hi {name}, {{count}} left, %s and %(user)s") == ["%s", "count", "name", "user"]
    assert sl.placeholders("{count, plural, one {# file} other {# files}}") == ["count"]


def test_lint_length_glossary_stock():
    base = {"a.title": "Oops! Something went wrong", "a.save": "Save workspace", "a.long": "x" * 50}
    probs = sl.lint(base, max_len=40, limits={"a.save": 10}, glossary={"workspace": "project"})
    text = "\n".join(p[2] for p in probs)
    assert "stock phrase: 'oops'" in text and "stock phrase: 'something went wrong'" in text
    assert "glossary: 'workspace', use 'project'" in text
    assert "50 characters, over the 40 limit" in text
    assert "14 characters, over the 10 limit" in text


def test_locales_compare():
    base = {"k1": "Hello {name}", "k2": "Bye"}
    fr = {"k1": "Bonjour {nom}", "k3": "Extra"}
    probs = sl.lint(base, {"fr.json": fr}, stock=[])
    got = {(p[1], p[2].split(":")[0]) for p in probs}
    assert ("k2", "missing in this locale") in got
    assert ("k3", "extra key not in the base file") in got
    assert ("k1", "placeholders differ") in got


def test_load_json_nested_and_ts():
    with tempfile.TemporaryDirectory() as d:
        j = pathlib.Path(d) / "en.json"
        j.write_text('{"empty": {"title": "No projects yet"}}')
        assert sl.load(j) == {"empty.title": "No projects yet"}
        t = pathlib.Path(d) / "en.ts"
        t.write_text("export default {\n  saveButton: 'Save',\n  \"error.network\": \"Check your connection\",\n};\n")
        assert sl.load(t) == {"saveButton": "Save", "error.network": "Check your connection"}


def _in_empty_dir(body):
    import os
    import tempfile
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            assert not os.path.exists(".crew")
            body(tmp)
        finally:
            os.chdir(old)


def test_scripts_run_with_no_crew_folder():
    import os
    import subprocess
    import sys as _sys
    scripts = sorted((pathlib.Path(__file__).resolve().parents[1] / "skills").glob("*/scripts/*.py"))
    assert scripts
    def body(tmp):
        for s in scripts:
            r = subprocess.run([_sys.executable, "-I", str(s), "--help"], capture_output=True, text=True, cwd=tmp,
                               timeout=60)
            assert r.returncode == 0, (s.name, r.stderr)
        assert not os.path.exists(".crew")
    _in_empty_dir(body)


def test_profile_switches_punctuation():
    import contextlib, io, json, os
    def body(tmp):
        pathlib.Path("en.json").write_text(json.dumps({"a": "Save files, photos" + chr(44) + " and notes", "b": "Done " + chr(0x2014) + " saved"}))
        with contextlib.redirect_stdout(io.StringIO()):
            assert sl.main(["en.json"]) == 1
        assert len(sl.punctuation(sl.load("en.json"), "en.json")) == 2
        os.makedirs(".crew")
        pathlib.Path(".crew/profile.md").write_text("serial_comma: off\nlong_dash: allow\n")
        with contextlib.redirect_stdout(io.StringIO()):
            assert sl.main(["en.json"]) == 0
    _in_empty_dir(body)
