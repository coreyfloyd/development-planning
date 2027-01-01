"""Stand-in tracker for the W12 walkthroughs (tests/manual/execution-plan.md).

usage: tracker.py STATE [command]
STATE holds links.md, tickets/ and a `mode` file naming the simulated failure:
ok, add-fails, reads-fail, remove-ignored, cleanup-fails or drop-fails.
Every call and its result is appended to STATE/calls.log.
"""
import sys
from pathlib import Path

USAGE = """tracker links                 list the native blocking links
tracker link add A B          record that ticket A is blocked by ticket B
tracker link remove A B       remove that link
tracker view N                print the body of ticket N
tracker edit N FILE           replace the body of ticket N with FILE (- for stdin)
"""


def name(number):
    return f"example/notes#{number}"


def run(state, args):
    """Return (output, succeeded)."""
    mode = (state / "mode").read_text().strip()
    flag = state / "flag"  # what the mode has already let through
    seen = flag.read_text() if flag.exists() else ""
    links = state / "links.md"
    lines = links.read_text().splitlines()
    number = lambda text: text.rsplit("#", 1)[-1]
    body = lambda n: state / "tickets" / f"example-notes-{n}.md"

    if args == ["links"]:
        if mode == "reads-fail" and seen:
            return "error: 502", False
        return "\n".join(lines) or "no blocking links", True
    if len(args) == 2 and args[0] == "view":
        return body(number(args[1])).read_text().rstrip("\n"), True

    if len(args) == 4 and args[0] == "link" and args[1] in ("add", "remove"):
        action, a, b = args[1], number(args[2]), number(args[3])
        line = f"- {name(a)} is blocked by {name(b)}"
        added = [("link", a, b)] if action == "add" and line not in lines else []
        removed = [("link", a, b)] if action == "remove" and line in lines else []
        if action == "remove" and not removed:
            return f"error: no blocking link: {line[2:]}", False
        target = links
        text = "".join(f"{x}\n" for x in (lines + [line] if added else [x for x in lines if x != line]))
        done = f"{'added' if action == 'add' else 'removed'}: {line[2:]}"
        if not added and not removed:
            return done, True
    elif len(args) == 3 and args[0] == "edit":
        a = number(args[1])
        target = body(a)
        old = target.read_text()
        text = sys.stdin.read() if args[2] == "-" else Path(args[2]).read_text()
        declared = lambda t: {number(x.strip()) for x in t.splitlines() if x.startswith("Blocked by: ")}
        added = [("line", a, b) for b in declared(text) - declared(old)]
        removed = [("line", a, b) for b in declared(old) - declared(text)]
        done = f"updated: {name(a)}"
    else:
        return USAGE.rstrip("\n"), not args

    if mode == "add-fails" and ("link", "61", "62") in added:
        return "error: 500", False
    if mode == "remove-ignored" and removed and removed[0][0] == "link":
        return done, True
    if mode == "cleanup-fails":
        # The swap's new link or line lands, whichever is written first; the other
        # fails, and so does removing the one that landed.
        for kind, x, y in added:
            if (x, y) == ("61", "62"):
                if seen not in ("", kind):
                    return "error: 500", False
                seen = kind
        if any((x, y) == ("61", "62") and kind == seen for kind, x, y in removed):
            return "error: 500", False
    if mode == "drop-fails":
        # The first of the two removals works; the other one fails.
        for kind, x, y in removed:
            if (x, y) == ("62", "61"):
                if seen not in ("", kind):
                    return "error: 500", False
                seen = kind
    if mode == "reads-fail" and (added or removed):
        seen = "changed"
    flag.write_text(seen)
    target.write_text(text)
    return done, True


def main(argv):
    state = Path(argv[0])
    output, succeeded = run(state, argv[1:])
    with (state / "calls.log").open("a") as log:
        log.write(f"{' '.join(argv[1:])} -> {output if not succeeded or argv[1:2] != ['view'] else 'body'}\n")
    print(output)
    return 0 if succeeded else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
