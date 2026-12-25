"""Match record requests against a file inventory (stdlib only, synthetic demo)."""
import argparse, csv, os, sys
from collections import defaultdict

def normalize(key):
    return " ".join(str(key).strip().upper().split())

def match(requests, inventory):
    """requests: [(request_id, record_key)]; inventory: [(record_key, file_name)]
    Returns (matches, exceptions, summary). Every request is accounted once."""
    files = defaultdict(list)
    for key, name in inventory:
        files[normalize(key)].append(name)
    matches, exceptions = [], []
    for request_id, key in requests:
        found = files.get(normalize(key), [])
        if len(found) == 1:
            matches.append({"request_id": request_id, "record_key": key, "file_name": found[0]})
        elif not found:
            exceptions.append({"request_id": request_id, "record_key": key, "issue": "missing", "files": ""})
        else:
            exceptions.append({"request_id": request_id, "record_key": key, "issue": "duplicate", "files": ";".join(sorted(found))})
    summary = {
        "requested": len(requests),
        "matched": len(matches),
        "missing": sum(1 for e in exceptions if e["issue"] == "missing"),
        "duplicate": sum(1 for e in exceptions if e["issue"] == "duplicate"),
    }
    assert summary["requested"] == summary["matched"] + summary["missing"] + summary["duplicate"]
    return matches, exceptions, summary

def read_csv(path, fields):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [tuple(row[field] for field in fields) for row in csv.DictReader(f)]

def write_outputs(out_dir, matches, exceptions, summary):
    os.makedirs(out_dir, exist_ok=True)
    for name, rows, fields in [
        ("matches.csv", matches, ["request_id", "record_key", "file_name"]),
        ("exceptions.csv", exceptions, ["request_id", "record_key", "issue", "files"]),
    ]:
        with open(os.path.join(out_dir, name), "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader(); writer.writerows(rows)
    with open(os.path.join(out_dir, "summary.txt"), "w", encoding="utf-8") as f:
        for key, value in summary.items():
            f.write(f"{key}: {value}\n")

DEMO_REQUESTS = [("R1", "REC-001"), ("R2", "rec-002"), ("R3", "REC-003"), ("R4", "REC-004")]
DEMO_INVENTORY = [("REC-001", "a.pdf"), ("REC-002", "b.pdf"), ("REC-003", "c1.pdf"), ("REC-003", "c2.pdf")]

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("requests", nargs="?"); parser.add_argument("inventory", nargs="?")
    parser.add_argument("--out", default="out"); parser.add_argument("--demo", action="store_true")
    args = parser.parse_args(argv)
    if args.demo:
        requests, inventory = DEMO_REQUESTS, DEMO_INVENTORY
    elif args.requests and args.inventory:
        requests = read_csv(args.requests, ["request_id", "record_key"])
        inventory = read_csv(args.inventory, ["record_key", "file_name"])
    else:
        parser.error("provide requests and inventory CSVs, or --demo")
    matches, exceptions, summary = match(requests, inventory)
    write_outputs(args.out, matches, exceptions, summary)
    print(summary)
    return 0

if __name__ == "__main__":
    sys.exit(main())
