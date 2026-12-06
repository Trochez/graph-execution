#!/usr/bin/env python3
"""Structural readiness receipt and immutable plan fingerprints (no semantic claims)."""
import argparse
import hashlib
import json
from pathlib import Path


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def validate(original, effective, receipt, stamp=False):
    paths = [Path(p).resolve() for p in (original, effective, receipt)]
    if len(set(paths)) != 3 or any(not p.is_file() for p in paths):
        raise ValueError("three distinct regular files required")
    if any(p.suffix.lower() != ".md" or not p.read_text(encoding="utf-8").strip() for p in paths[:2]):
        raise ValueError("nonempty Markdown plans required")
    data = json.loads(paths[2].read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("receipt must be an object")
    def nonempty(value):
        return isinstance(value, str) and bool(value.strip())
    def records(key, fields, required=False):
        items = data.get(key)
        if not isinstance(items, list) or (required and not items):
            raise ValueError("invalid " + key)
        for item in items:
            if not isinstance(item, dict) or not all(nonempty(item.get(f)) for f in fields):
                raise ValueError("invalid " + key + " entry")
        return items
    reqs = records("requirements", ("id", "source", "effective"), True)
    ids = {r["id"] for r in reqs}
    if len(ids) != len(reqs) or any(r.get("preserved") is not True for r in reqs):
        raise ValueError("requirements must be unique and preserved")
    for repair in records("repairs", ("gap", "change", "reason")):
        refs = repair.get("source_ids")
        if not isinstance(refs, list) or not refs or any(not isinstance(x, str) or x not in ids for x in refs):
            raise ValueError("invalid repair source IDs")
    records("assumptions", ("text", "validation"))
    routes = records("routes", ("id", "assessment"), True)
    route_ids = {r["id"] for r in routes}
    if len(route_ids) != len(routes) or len(route_ids) < 2 or data.get("selected_route") not in route_ids or not nonempty(data.get("selection_reason")):
        raise ValueError("compare at least two distinct routes and select one")
    blockers = data.get("blockers")
    if not isinstance(blockers, list):
        raise ValueError("blockers must be a list")
    status = data.get("status")
    if status not in ("ready", "blocked") or bool(blockers) != (status == "blocked"):
        raise ValueError("status and blockers disagree")
    hashes = {"original_sha256": digest(paths[0]), "effective_sha256": digest(paths[1])}
    if hashes["original_sha256"] != hashes["effective_sha256"] and not data["repairs"]:
        raise ValueError("changed plan requires documented repairs")
    if stamp:
        data.update(hashes)
        paths[2].write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    elif any(data.get(k) != v for k, v in hashes.items()):
        raise ValueError("plan fingerprint mismatch")
    if status != "ready":
        raise ValueError("plan blocked; inspect receipt")
    return hashes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("stamp", "check"))
    parser.add_argument("original")
    parser.add_argument("effective")
    parser.add_argument("receipt")
    args = parser.parse_args()
    try:
        hashes = validate(args.original, args.effective, args.receipt, args.action == "stamp")
    except (ValueError, OSError, TypeError) as exc:
        parser.exit(1, f"READINESS_BLOCKED: {exc}\n")
    print(json.dumps({"status": "ready", **hashes}))


if __name__ == "__main__":
    main()
