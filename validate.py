"""Offline checks for the public foundation. Run from the repository root."""
import json
import re
import subprocess
from datetime import datetime
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


def read(path):
    return json.loads(Path(path).read_text())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(name, data):
    schema = read(f"schemas/{name}.json")
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(data)
    if name == "instance":
        for field in ("priority", "destination"):
            value = data["settings"][field]
            require(value is None or value in data["resources"]["calendars"], field)
    if name == "deployment" and "verified current" in data["findings"]:
        observed = data["observed"]
        require(len(data["findings"]) == 1, "conflicting findings")
        require(observed["applied"] == data["approved"], "revision mismatch")
        require(observed["evidence"] and observed["coverage"], "missing evidence")
        require(observed["settings"] == data["intended"], "configuration drift")
    if name != "records":
        return
    for table, rows in data.items():
        for keys in (("id",), ("source", "source_key")):
            unique = {tuple(row[k] for k in keys) for row in rows}
            require(len(unique) == len(rows), f"duplicate {table} {keys}")
        fields = schema["properties"][table]["items"]["properties"]
        for row in rows:
            for key, field in fields.items():
                kind = field.get("anyOf", [field])[0]
                target = kind.get("items", kind).get("relation")
                value = row[key]
                if target and value is not None:
                    ids = {item["id"] for item in data[target]}
                    links = value if isinstance(value, list) else [value]
                    require(set(links) <= ids, f"dangling {table}.{key}")
            if row.get("start") and row.get("end"):
                span = datetime.fromisoformat(row["end"]) - datetime.fromisoformat(row["start"])
                require(span.total_seconds() > 0, "invalid interval")
                if table == "allocations":
                    require(span.total_seconds() == 60 * row["allocated_min"], "minutes")


RISK = re.compile(
    r"-{5}BEGIN .*PRIVATE KEY|gh[pousr]_\w{20,}|github_pat_\w+|AKIA[A-Z0-9]{16}"
    r"|[\w.+-]+@[\w.-]+\.\w+|\b[\da-f]{32}\b|\b[\da-f]{8}-(?:[\da-f]{4}-){3}[\da-f]{12}\b"
    r"|(?:password|api[_-]?key|token|secret)[\"']?\s*[:=]\s*[\"']?[^\s\"']{6,}",
    re.I,
)


def privacy(path, content):
    require(not re.search(r"(^|/)(private|exports|instances|\.env[^/]*)(/|$)|\.(pem|key|ics|csv|log)$", path, re.I), path)
    require(not RISK.search(path + "\n" + content), f"review sensitive pattern in {path}")


def git(*args):
    return subprocess.check_output(["git", *args]).decode()


def scan(ref=""):
    names = git("ls-tree", "-rz", "--name-only", ref) if ref else git("ls-files", "-z")
    for name in names.split("\0")[:-1]:
        privacy(name, git("show", f"{ref}:{name}"))
    if ref:
        privacy(ref, git("log", "-1", "--format=%B", ref))


def main():
    scan()
    validate("records", read("tests/sample.json"))
    for name in ("automations", "pages", "instance"):
        data = read(f"config/{name}.json")
        validate(name, data)
    require(read("config/instance.json")["approved_commit"] is None, "public commit must be unset")
    for role, entry in read("config/automations.json").items():
        require(role in Path(entry["directory"]).read_text(), role)
        require("Automation" in Path(entry["prompt"]).read_text(), role)
    headings = [p.read_text().splitlines()[0] for p in Path("docs").glob("*.rst")]
    for key in "SPEC ADM WF SCHED PERF REL REG DEC DATA TEST".split():
        for number in range(1, 4 if key == "REG" else 2):
            prefix = f"POS-{key}-{number:03} "
            require(sum(h.startswith(prefix) for h in headings) == 1, prefix)


if __name__ == "__main__":
    main()
