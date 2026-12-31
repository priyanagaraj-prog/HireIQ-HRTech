"""Parse a text file: python parse.py my_resume.txt"""
import json
import sys
from pathlib import Path

from hireiq.parser import parse_resume

if len(sys.argv) != 2:
    sys.exit("usage: python parse.py <resume.txt>")
print(json.dumps(parse_resume(Path(sys.argv[1]).read_text(encoding="utf-8")), indent=2))
