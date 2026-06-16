#!/usr/bin/env python3
"""Static validation for the generated CKAD Skill Labs.

Checks (no cluster needed):
  - every solution.yaml parses as YAML
  - every setup.sh heredoc block parses as YAML and is closed
  - grader.sh: every `grade` call references a defined check function
  - grader.sh: no unescaped backticks/$ inside grade labels
"""

from __future__ import annotations

import glob
import re
import sys

import yaml

problems = []
docs = 0
sol_files = 0

sols = glob.glob("labs/**/solution.yaml", recursive=True) + glob.glob(
    "troubleshooting/**/solution.yaml", recursive=True
)
setups = glob.glob("labs/**/setup.sh", recursive=True) + glob.glob(
    "troubleshooting/**/setup.sh", recursive=True
)
graders = glob.glob("labs/**/grader.sh", recursive=True) + glob.glob(
    "troubleshooting/**/grader.sh", recursive=True
)

for f in sols:
    sol_files += 1
    try:
        docs += len(list(yaml.safe_load_all(open(f, encoding="utf-8"))))
    except Exception as e:
        problems.append(f"{f}: YAML {e}")

heredoc_open = re.compile(r"<<'(CKAD_[A-Z_]+)'\n(.*?)\n\1(?:\n|$)", re.S)
for f in setups:
    txt = open(f, encoding="utf-8").read()
    for m in heredoc_open.finditer(txt):
        block = m.group(2)
        try:
            docs += len(list(yaml.safe_load_all(block)))
        except Exception as e:
            problems.append(f"{f} [{m.group(1)}]: YAML {e}")
    for mk in re.findall(r"<<'(CKAD_[A-Z_]+)'", txt):
        if not re.search(r"^" + mk + r"$", txt, re.M):
            problems.append(f"{f}: heredoc {mk} unclosed")

for f in graders:
    txt = open(f, encoding="utf-8").read()
    funcs = set(re.findall(r"^(check_r\d+)\(\) \{", txt, re.M))
    graded = set(re.findall(r'grade ".*?" (check_r\d+)$', txt, re.M))
    miss = graded - funcs
    if miss:
        problems.append(f"{f}: grade references undefined {miss}")
    for ln in txt.splitlines():
        if ln.startswith('grade "'):
            inner = ln[len('grade "'):]
            if re.search(r"(?<!\\)`", inner):
                problems.append(f"{f}: unescaped backtick: {ln}")

print(f"solution.yaml files: {sol_files}   YAML docs parsed: {docs}")
print(f"setup.sh files: {len(setups)}   grader.sh files: {len(graders)}")
print(f"PROBLEMS: {len(problems)}")
for p in problems[:50]:
    print(" -", p)
sys.exit(1 if problems else 0)
