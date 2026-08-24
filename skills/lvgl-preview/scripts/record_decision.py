#!/usr/bin/env python3
"""Record an explicit preview decision and roll back a rejected run."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from pathlib import Path
import signal
import sys


class DecisionError(RuntimeError):
    pass


def inside(root: Path, path: Path) -> Path:
    resolved = path.resolve()
    try:
        resolved.relative_to(root)
    except ValueError as exc:
        raise DecisionError(f"state path escapes project root: {resolved}") from exc
    return resolved


def stop(pid: int | None) -> None:
    if not isinstance(pid, int):
        return
    try:
        if os.name == "posix":
            os.killpg(pid, signal.SIGTERM)
        else:
            os.kill(pid, signal.SIGTERM)
    except ProcessLookupError:
        pass


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--decision", choices=("OK", "NO-GO"), required=True)
    args = parser.parse_args()
    root = Path(args.project_root).expanduser().resolve()
    directory = root / ".lvgl-preview"
    state_path = directory / "state.json"
    if not state_path.is_file():
        raise DecisionError(f"no pending preview state: {state_path}")
    state = json.loads(state_path.read_text(encoding="utf-8"))
    if state.get("user_decision") != "pending":
        raise DecisionError(f"preview decision already recorded as {state.get('user_decision')!r}")
    backup = inside(root, root / state["backup_dir"])
    touched = [str(name) for name in state["touched_files"]]
    stop(state.get("process_id"))
    state["process_id"] = None
    if args.decision == "NO-GO":
        for name in touched:
            source = inside(root, backup / name)
            target = inside(root, root / name)
            if not source.is_file():
                raise DecisionError(f"rollback backup missing: {name}")
            target.write_bytes(source.read_bytes())
        reason = "user rejected preview; exact backup restored"
        rollback = "passed"
    else:
        reason = "user approved desktop composition"
        rollback = "not required"
    state["user_decision"] = args.decision
    state["rollback"] = rollback
    state_path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    entry = {"id": state["run_id"], "decision": args.decision, "reason": reason, "rollback": rollback, "timestamp": dt.datetime.now(dt.timezone.utc).isoformat()}
    with (directory / "ledger.jsonl").open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(entry, sort_keys=True) + "\n")
    (directory / "preview-decision.md").write_text("# Preview decision\n\n" + f"Decision: `{args.decision}`\n\n" + f"Rollback: {rollback}\n\nHardware behavior remains NOT VERIFIED by the desktop preview.\n", encoding="utf-8")
    print(json.dumps({"decision": args.decision, "rollback": rollback}, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (DecisionError, OSError, json.JSONDecodeError) as error:
        print(f"FAIL {error}", file=sys.stderr)
        raise SystemExit(1)
