"""Hard inputs that once gave a false "all good"."""
import contextlib
import importlib.util
import io
import json
import pathlib
import tempfile

P = pathlib.Path(__file__).resolve().parents[1] / "skills/ux-writer-agent/scripts/string_lint.py"
spec = importlib.util.spec_from_file_location("string_lint", P)
sl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sl)


def run(files, *args):
    with tempfile.TemporaryDirectory() as d:
        for name, body in files.items():
            body = body if isinstance(body, (str, bytes)) else json.dumps(body, ensure_ascii=False)
            pathlib.Path(d, name).write_bytes(body if isinstance(body, bytes) else body.encode("utf-8"))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = sl.main([str(pathlib.Path(d, a)) if "." in a else a for a in args] + ["--profile", str(pathlib.Path(d, "none"))])
        return code, out.getvalue()


def test_lost_placeholders_of_every_kind():
    for src, loc in (("Hi {0}", "Salut"), ("Pay %.2f", "Payer"), ("%1$s of %2$s", "%1$s"), ("Hi %@", "Salut"),
                     ("%5d left", "reste"), ("{n, plural, one {{u} file} other {{u} files}}", "{n, plural, one {f} other {f}}")):
        code, text = run({"en.json": {"k": src}, "fr.json": {"k": loc}}, "en.json", "--compare", "fr.json")
        assert code == 1 and "placeholders differ" in text, (src, text)


def test_same_placeholders_pass():
    for src, loc in (("{0} of {1}", "{1}, {0}"), ("100% sure", "100 % de"), ("%1$s of %2$s", "%2$s : %1$s"),
                     ("{n, plural, one {file} other {files}}", "{n, plural, one {fichier} many {fichiers} other {fichiers}}")):
        code, text = run({"en.json": {"k": src}, "fr.json": {"k": loc}}, "en.json", "--compare", "fr.json")
        assert code == 0, (src, text)


def test_translated_icu_keywords():
    base = {"p": "{n, plural, one {# file} other {# files}}", "g": "{who, select, male {He} other {They}}"}
    fr = {"p": "{n, plural, one {# fichier} autre {# fichiers}}", "g": "{who, select, homme {Il} other {Ils}}"}
    code, text = run({"en.json": base, "fr.json": fr}, "en.json", "--compare", "fr.json")
    assert code == 1 and "p | ICU plural of 'n' has no 'other'" in text and "g | ICU select of 'who'" in text, text
    assert run({"en.json": {"p": "{n, plural, one {# file}}"}}, "en.json")[0] == 1


def test_script_file_with_several_keys_on_a_line():
    ts = "// note: \"no\"\nexport default { a: 'Oops', b: { title: 'Fine', 'x-y': `Oops\ntwo` }, c: { title: \"Go\" + \" on\" }, d: ['One', 'Oops'], e: (n) => n };\n"
    code, text = run({"en.ts": ts}, "en.ts")
    for key in ("a", "b.x-y", "d.1"):
        assert f"| {key} | stock phrase: 'oops'" in text, text
    assert code == 1 and "6 strings" in text and "NOT CHECKED" in text and ": e" in text, text
    assert sl.read_object(ts)["c.title"] == "Go on"


def test_same_key_in_two_groups_is_read_twice():
    ts = "export default {\n  a: {\n    title: 'Oops',\n  },\n  b: {\n    title: 'Fine',\n  },\n};\n"
    code, text = run({"en.ts": ts}, "en.ts")
    assert code == 1 and "a.title" in text, text


def test_no_strings_is_exit_2():
    good = {"k": "Save"}
    for files, args in (({"en.ts": "export default {};\n"}, ("en.ts",)), ({"en.json": {}}, ("en.json",)), ({}, ("gone.json",)),
                        ({"en.json": good, "fr.json": {}}, ("en.json", "--compare", "fr.json")),
                        ({"en.json": good, "g.csv": "use,avoid\na,b\n"}, ("en.json", "--glossary", "g.csv")),
                        ({"en.json": good, "g.csv": "use,do_not_use\n"}, ("en.json", "--glossary", "g.csv")),
                        ({"en.json": good, "s.txt": "\n"}, ("en.json", "--stock", "s.txt")),
                        ({"en.json": good, "l.json": {"k": "ten"}}, ("en.json", "--limits", "l.json"))):
        code, text = run(files, *args)
        assert code == 2 and "nothing was checked" in text, (args, code, text)


def test_glossary_saved_by_excel():
    body = "Do not use,Use\r\nWorkspace|the  space,project\r\n"
    for raw in (body.encode("utf-8-sig"), body.encode("utf-16"), body.replace(",", ";").encode("utf-8-sig")):
        code, text = run({"en.json": {"k": "Workspace name", "j": "Leave the\nspace"}, "g.csv": raw}, "en.json", "--glossary", "g.csv")
        assert code == 1 and "2 problems" in text, text


def test_stock_list_with_a_mark_and_curly_apostrophe():
    code, text = run({"en.json": {"k": "We’re excited", "j": "Kindly wait"}, "s.txt": "kindly\nwe're excited\n".encode("utf-8-sig")},
                     "en.json", "--stock", "s.txt")
    assert code == 1 and "2 problems" in text, text


def test_limits_read_text_numbers_and_unknown_keys():
    code, text = run({"en.json": {"k": "Save it"}, "l.json": {"k": "4", "old": 9}}, "en.json", "--limits", "l.json")
    assert code == 1 and "over the 4 limit" in text and "old | limit for a key that is not" in text, text


def test_lists_and_empty_translations():
    code, text = run({"en.json": {"l": ["Oops"], "k": "Save", "n": 3}, "fr.json": {"l": ["Fin"], "k": ""}}, "en.json", "--compare", "fr.json")
    assert code == 1 and "l.0 | stock" in text and "k | empty in this locale" in text and "NOT CHECKED" in text, text


# Found by running the script on ordinary message files on 2 January 2027.
def test_length_counts_what_a_reader_sees():
    for text, seen in (("{count, plural, one {# file} other {# files}} left", 12), ("Due {day, date, short}", 4), ("{{n, number}} of {0} for %1$s", 9), ("Pay %.2f now", 8),
                       ("{who, select, a {He has {n, plural, one {# cat} other {# cats}}} other {They}}", 13), ("Hi %(name)s", 3), ("Save {it", 8)):
        assert sl.lint({"k": text}, max_len=seen, stock=[]) == [], text
        assert f"{seen} characters, over the {seen - 1} limit" in str(sl.lint({"k": text}, max_len=seen - 1, stock=[])), (text, sl.lint({"k": text}, max_len=seen - 1, stock=[]))


def test_words_are_checked_in_every_branch_and_not_in_the_code():
    text = "{space, plural, one {# workspace} other {# oops}}"
    assert sorted(p[2] for p in sl.lint({"k": text}, glossary={"workspace": "project", "space": "project"})) == ["glossary: 'workspace', use 'project'", "stock phrase: 'oops'"]


def test_lost_placeholders_with_a_format_or_a_hyphen():
    for src, loc in (("Pay {{amount, currency}}", "Payer"), ("Hi {{- name}}", "Salut"), ("Hi {user-name}", "Salut"), ("Pay %(price).2f", "Payer"), ("%(n)05d left", "reste")):
        code, text = run({"en.json": {"k": src}, "fr.json": {"k": loc}}, "en.json", "--compare", "fr.json")
        assert code == 1 and "placeholders differ" in text, (src, text)
        assert run({"en.json": {"k": src}, "fr.json": {"k": src + " !"}}, "en.json", "--compare", "fr.json")[0] == 0, src


def test_a_comma_before_and_with_placeholders():
    c = chr(44)
    for text in ("{a}, {b}" + c + " and {c} liked this", "Ann, Ben" + c + " and {count} others", "%s, %s" + c + " or %s", "{{a}}, {{b}}" + c + " and {{c}}"):
        assert len(sl.punctuation({"k": text}, "en")) == 1, text
    for text in ("{a}, {b} and {c} liked this", "Hi {name}" + c + " and welcome", "{n, plural, one {# file} other {# files}} and {m}"):
        assert sl.punctuation({"k": text}, "en") == [], text


def test_escapes_in_a_script_file():
    got = sl.read_object(r"""export default { a: 'Done \u2014 saved', b: 'We\u{2019}re \x41', c: '\ud83d\ude00', d: 'C:\\u2014', e: 'one \
two\n', f: 'It\'s' };""")
    assert got == {"a": "Done " + chr(0x2014) + " saved", "b": "We" + chr(0x2019) + "re A", "c": chr(0x1F600), "d": "C:\\u2014", "e": "one two\n", "f": "It's"}, got
    assert run({"en.ts": r"export default { a: 'Done \u2014 saved' };"}, "en.ts")[0] == 1


def test_a_yaml_file_is_not_read_in_part():
    code, text = run({"en.yml": 'a: "Fine"\nb: Oops\n'}, "en.yml")
    assert code == 2 and "nothing was checked" in text and "YAML" in text, text
