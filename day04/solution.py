import re

_REQ_PATTERN = re.compile(r"^([A-Za-z0-9_.-]+)\s*(==|>=|<=)\s*(.+)$")


def parse_requirement(line):
    stripped = line.strip()
    if not stripped or stripped.startswith("#"):
        return None

    match = _REQ_PATTERN.match(stripped)
    if match:
        name, operator, version = match.groups()
        return (name.strip(), operator, version.strip())

    
    name = re.split(r"(==|>=|<=|>|<|!=|~=|===)", stripped, maxsplit=1)[0].strip()
    return (name, "", "")


def find_unpinned(lines):
    unpinned = set()
    for line in lines:
        parsed = parse_requirement(line)
        if parsed is None:
            continue
        name, operator, _ = parsed
        if operator != "==":
            unpinned.add(name)
    return sorted(unpinned)


def resolve_versions(lines):
    pinned = set()
    for line in lines:
        parsed = parse_requirement(line)
        if parsed is None:
            continue
        name, operator, version = parsed
        if operator == "==":
            pinned.add((name, version))
    return sorted(pinned)
