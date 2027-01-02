# Changelog

All notable changes to UX Writer are listed here. Versions follow semantic versioning.

## v0.4.4

- The length check counts what a reader sees: the longest plural branch without the code around it. Before, `{count, plural, one {# file} other {# files}}` counted as 45 characters.
- A lost placeholder with a format or a hyphen is found: `{{amount, currency}}`, `{{- name}}`, `{user-name}` or `%(price).2f`. Before, the check said 0 problems.
- A comma before the final "and" is also found in a list with placeholders, such as names and a count.
- A sign written as a code in a TS or JS file is read as the sign itself, so a long dash written that way is flagged.
- The name of an ICU argument no longer counts as a glossary word.
- A YAML file stops the run. Before, only its quoted lines were read and the rest passed unseen.

## v0.4.3

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.4.2

- The page has a new title: "UX Writer: clear words for every button, error and empty page". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.4.1

Fixes to `string_lint.py`. Some of these gave a false "all good", so run it again on files you passed before.

- Fixed: a translation that lost `{0}`, `%1$s`, `%.2f` or `%@` passed. These placeholders are compared now, also inside plural branches.
- Fixed: a translated ICU keyword passed (`autre` for `other`), although the app fails on it. A message without `other`, an unknown plural keyword and changed `select` keywords are now problems.
- Fixed: a TS or JS file with several keys on one line gave "0 strings, 0 problems". Any layout is read now. Two groups with the same key no longer hide each other, so nested keys are now written `a.b`, also in your limits file.
- Fixed: a file without strings passed. That is now exit 2.
- Fixed: a glossary saved by Excel was read as empty. A glossary without the column `do_not_use` or without words now stops the run.
- Fixed: lists in JSON files were skipped. Values that are not text are named as not checked.
- Fixed: an empty translation, a limit for a key that does not exist and a phrase with a curly apostrophe passed.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `ux-writer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
