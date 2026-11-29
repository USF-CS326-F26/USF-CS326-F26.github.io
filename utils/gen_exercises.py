#!/usr/bin/env python3
"""Generate docs/assignments/exercises.md, and a page for each released README.

The master exercise table is the most-used page on the site and it must not
drift from the registry the tool actually reads, nor from the schedule. So it
is generated from both: exercise names, modes, and extra-credit flags come from
`info.toml`; the session each exercise is released in comes from
`gen_schedule.sessions()`. Extra credit sits in line with its module, marked
with a star, so the table reads in course order.

Each exercise's README.md, the lesson `oslings lesson` shows, also becomes a
page of its own, docs/assignments/exercises/<name>.md, linked from the table.
Those pages are copied from the COURSE repo (`oslings-course`), never from the
instructor repo: the course repo holds exactly what students have been given,
and a README is there only once `oslings release` has shipped it. This site
is public, so that is what keeps a README off it until its release day —
utils/publish_day.py runs this script right after each release — except for
the READMEs in EARLY, which the instructor chose to publish before their
release and which come from the instructor repo's README.md until then. The
starter code is never published here.

The registry path defaults to the instructor repo next to this one; override
with `OSLINGS_INFO=/path/to/info.toml`. The course repo defaults to
~/sync/cs326/oslings-course; override with `OSLINGS_COURSE=/path`. Old
(pre-rename) exercise names are translated through RENAME so the page is
correct before and after the OSlings repo moves to the `NN<letter>_name`
scheme.

Run from the site repo root:  python3 utils/gen_exercises.py
"""
import os
import re
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen_schedule import sessions, session_label  # noqa: E402

INFO = Path(os.environ.get(
    "OSLINGS_INFO", "/Users/benson/sync/cs326/dev/git/cs326-oslings/info.toml"))
COURSE = Path(os.environ.get(
    "OSLINGS_COURSE", "/Users/benson/sync/cs326/oslings-course"))
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs/assignments/exercises.md"
README_DIR = ROOT / "docs/assignments/exercises"
EXTRA_PAGE = ROOT / "docs/assignments/extra-credit.md"
GENERATED = "generated_by: utils/gen_exercises.py"

# READMEs the instructor chose to publish before their release: all of Week
# 15's, on Nov 29. Until an exercise is released its README is read from the
# instructor repo (README.md only, never hints or code), which is the file
# `oslings release` will copy unchanged; once released, the course repo's
# copy is used like any other.
EARLY = {'49k_exec', '50k_file_descriptors', '51k_fork_wait', '52k_userland',
         '53k_ship_your_commands', '54k_elf_loader', '60k_preemption'}
INSTRUCTOR_EXERCISES = INFO.parent / "exercises"

# Old info.toml name -> new name. Identity for names already renamed.
RENAME = {
    'r00_hello_rust': '00r_hello_rust', 'r01_control_flow': '01r_control_flow',
    'r02_ownership': '02r_ownership', 'r03_borrowing': '03r_borrowing',
    'r04_structs_impl': '04r_structs_impl', 'r05_enums_match': '05r_enums_match',
    'r06_collections': '06r_collections', 'r07_traits': '07r_traits',
    'r08_errors': '08r_errors',
    'c00_echo': '10c_echo', 'c01_cat': '11c_cat', 'c02_wc': '12c_wc',
    'c04_grep': '13c_grep', 'c03_head': '14c_head',
    'a00_asm_bridge': '20a_asm_bridge', 'r09_unsafe_bridge': '21r_unsafe_bridge',
    '00_rust_kernel_basics': '30k_kernel_basics', '01_boot': '31k_boot',
    '02_physical_memory': '32k_physical_memory', '03_paging': '33k_paging',
    '04_processes': '34k_processes', '05_context_switch': '35k_context_switch',
    '06_scheduling': '36k_scheduling', '07_spinlocks': '37k_spinlocks',
    '08_semaphores': '38k_semaphores', '09_virtual_memory': '39k_virtual_memory',
    '10_filesystem': '40k_filesystem', '11_devices': '41k_devices',
    '12_boot_to_life': '42k_boot_to_life', '13_traps': '43k_traps',
    '14_interrupts': '44k_interrupts', '15_console': '45k_console',
    '16_shell': '46k_shell', '17_file_commands': '47k_file_commands',
    '18_user_mode': '48k_user_mode', '19_exec': '49k_exec',
    '20_file_descriptors': '50k_file_descriptors', '21_fork_wait': '51k_fork_wait',
    '22_userland': '52k_userland', '25_ship_your_commands': '53k_ship_your_commands',
    '23_elf_loader': '54k_elf_loader', '24_pipes': '55k_pipes',
}
# Extra credit, with the points the Extra Credit page's table gives each one
# (main() checks them against that table and warns on any difference).
EXTRA_CREDIT = {
    '14c_head': 0.5, '41k_devices': 0.5, '47k_file_commands': 0.5,
    '54k_elf_loader': 1.0, '55k_pipes': 1.0, '60k_preemption': 0.5,
}
# Extra credit with no OSlings exercise at all, so no registry entry and no
# README: its row is written by hand and links its spec on the Extra Credit page.
DESIGN_ONLY = {
    '55k_pipes': ('extra-credit.md#55k', 'design only, no starter',
                  'shown in office hours'),
}

WHAT = {
 '00r_hello_rust': 'Bindings, integer types, hex literals, and the numbers a kernel is written in',
 '01r_control_flow': 'Functions, `if`/`loop`/`while`, and integer overflow',
 '02r_ownership': 'Ownership and moves — why a kernel needs no garbage collector',
 '03r_borrowing': '`&` and `&mut`, the aliasing rule, and lifetimes by example',
 '04r_structs_impl': 'Structs, methods, `const fn`, newtypes, and a guard that frees its page in `Drop`',
 '05r_enums_match': 'Enums, `Option`, and exhaustive `match`',
 '06r_collections': 'Arrays, slices, `Vec`, and fixed kernel tables',
 '07r_traits': 'Traits, generics, and the abstractions the scheduler needs',
 '08r_errors': '`Option`, `Result`, and `?` — errors without exceptions',
 '10c_echo': 'Your first command: argv, writing bytes, separators vs terminators',
 '11c_cat': 'Streaming a file through a fixed buffer; the short-read contract',
 '12c_wc': 'Counting with O(1) state — a word-boundary state machine',
 '13c_grep': 'Substring search and its edge cases',
 '14c_head': 'Parsing an argument, and stopping early',
 '20a_asm_bridge': 'RISC-V assembly called from Rust: `add3`, a byte copy, and a baby context switch',
 '21r_unsafe_bridge': 'Raw pointers, `unsafe`, `volatile` MMIO, and leaving `std`',
 '30k_kernel_basics': '`no_std`, `no_main`, the panic handler, and `_entry`',
 '31k_boot': 'The entry trampoline, the linker script, and printing over the UART',
 '32k_physical_memory': 'A page allocator built on an intrusive free list',
 '33k_paging': 'Sv39 page tables: the `Pte` newtype, `walk`, and `mappages`',
 '34k_processes': 'The process control block, the state enum, and the process table',
 '35k_context_switch': '`swtch` — saving and restoring registers in assembly',
 '36k_scheduling': 'A round-robin scheduler driven by real context switches',
 '37k_spinlocks': 'A `SpinLock` on atomics, with `Send`/`Sync` and an RAII guard',
 '38k_semaphores': 'A counting semaphore — and the kernel heap comes online',
 '39k_virtual_memory': 'Build the kernel page table and turn the MMU on',
 '40k_filesystem': 'An in-memory filesystem of inodes and directories',
 '41k_devices': 'A real polled UART driver, tested by loopback',
 '42k_boot_to_life': 'Assemble the boot sequence — `cargo run` boots rv6 for real',
 '43k_traps': 'The M→S transition and supervisor trap handling',
 '44k_interrupts': 'Timer interrupts via the CLINT, delegated to supervisor mode',
 '45k_console': 'Interrupt-driven UART input routed through the PLIC',
 '46k_shell': 'A kernel-mode REPL: `pwd`, `ls`, `cd`, `mkdir`',
 '47k_file_commands': '`touch`, `cat`, `echo >`, `rm`, `rmdir`',
 '48k_user_mode': 'The trampoline, the trapframe, `ecall`, and the first `sret`',
 '49k_exec': 'Load a named program of any size, with `argv`',
 '50k_file_descriptors': 'A per-process fd table over the filesystem',
 '51k_fork_wait': '`fork`, `exit`, `wait`, and a real multi-process scheduler',
 '52k_userland': '`exec` as a system call — a shell running in user mode',
 '53k_ship_your_commands': 'Run the commands you wrote in Module 1 on your own kernel',
 '54k_elf_loader': 'Read a real ELF executable — entry point, per-segment permissions, and `.bss`',
 '55k_pipes': 'Design a pipe: a bounded buffer between two processes (design only)',
 '60k_preemption': 'Timer preemption — a time slice per process, so round robin shares the CPU',
}
MODE = {'test': '`cargo test`', 'build': 'compiles', 'qemu': 'boots in QEMU'}

GROUPS = {
 'm1': ('Module 1 — Rust, Commands, and Bridges to Bare Metal',
        'Exercises `00r`–`21r`. Everything here runs on your own laptop with '
        '`cargo test`, and every exercise is self-contained — none depends on code '
        'from an earlier one. The two bridges at the end are the exception in kind: '
        '`20a_asm_bridge` runs bare metal and is the deadline for a working QEMU '
        '(Thu Oct 1), and `21r_unsafe_bridge` is the last stop before the kernel.'),
 'm2': ('Module 2 — Build the Kernel',
        'Exercises `30k`–`60k`. From an empty crate to a kernel that boots, pages, '
        'schedules, takes interrupts, runs a shell, and finally runs your own Module 1 '
        'commands in user mode. Kernel exercises are cumulative: each starts from the '
        'reference version of everything before it, so read the given code before you '
        'write the marker. Later exercises give more code and ask for one focused piece.'),
}

HEADER = """# All Exercises

Every exercise in the course, in order. Each is released at the start of the
session listed and you run `oslings submit` before you leave the room, passed
or not. Work finished after the session still counts — three quarters at a
make-up session on the class network, half anywhere else — until that
exercise's solution ships with the next release. Two hints ship with each
exercise; the reference solution ships with the next release
(`oslings solution <name>`).

An exercise's name links to its README, the lesson `oslings lesson` shows.
The starter code is not published here; it reaches you through OSlings, in
class on the class network.

★ marks **extra credit**: optional, released alongside the session listed, and
worked once that day's core exercises pass. Nothing later depends on it, and
it is capped at +3% of the course grade. See [Extra Credit](extra-credit.md).

Run one with `oslings run <name>`, or just `oslings` for the full-screen app.
"""

BANNER = """!!! info "Released {when}, in class"
    This is the README OSlings gives every student for `{name}` (`oslings
    lesson` shows it). The starter code is not published here: it reaches you
    through OSlings, in class on the class network.{extra} Back to
    [All Exercises](../exercises.md).
"""
BANNER_EARLY = """!!! info "Released {when}, in class: posted here early"
    This is the README OSlings will give every student for `{name}` (`oslings
    lesson` shows it) when the exercise is released on {when}. The starter code
    is not published here: it reaches you through OSlings, in class on the
    class network.{extra} Back to [All Exercises](../exercises.md).
"""


def group_of(name):
    """'m1' | 'm2' — the module a row sits in. Extra credit sits in line."""
    return 'm2' if name[2] == 'k' else 'm1'


def order_key(row):
    """Sort table rows by exercise number, then track letter."""
    n = row.split('**')[1]
    return (int(n[:2]), n)


def points(p):
    """0.5 -> "+0.5", 1.0 -> "+1.0" — the Extra Credit page's form."""
    return f"+{p:.1f}"


def check_points():
    """Warn where EXTRA_CREDIT disagrees with the Extra Credit page's table."""
    page = EXTRA_PAGE.read_text() if EXTRA_PAGE.exists() else ""
    listed = dict(re.findall(r"^\| \[`(\w+)`\]\(#\w+\) \|[^|]*\| \+(\d\.\d) \|", page, re.M))
    for name, p in EXTRA_CREDIT.items():
        if name not in listed:
            print(f"  ! {name} is not in the Extra Credit page's table")
        elif float(listed[name]) != p:
            print(f"  ! {name}: +{p} here, +{listed[name]} on the Extra Credit page")


# ---- README pages ------------------------------------------------------------
MARKER = re.compile(r"^( *)([-*+]|\d+[.)])( +)(?=\S)")
FENCE = re.compile(r"^ *(`{3,}|~{3,})")


def normalize(md):
    """Re-indent a README's lists for Python-Markdown, which MkDocs uses.

    The READMEs are written for GitHub's renderer, which nests a list item's
    content under the item's text: 2 spaces under "- ", 3 under "1. ".
    Python-Markdown nests by 4, so those nested lists flatten and code blocks
    in a list item fall out of it. Every line inside a list item is shifted so
    the item's content starts 4 columns past its marker, a fenced block
    moving with the item that holds it. And since a list cannot interrupt a
    paragraph in Python-Markdown, a blank line goes before a top-level list
    that follows paragraph text directly. Nothing else changes.
    """
    out = []
    stack = []        # open list items: (original content column, new content column)
    fence = None      # (fence characters, shift) while inside a fenced block
    prev = "blank"    # "blank" | "list" | "text": what the previous line was
    for line in md.split("\n"):
        if fence:
            seq, shift = fence
            body = line.lstrip(" ")
            ind = len(line) - len(body)
            out.append(" " * max(0, ind + shift) + body if body else line)
            if body.rstrip() and set(body.rstrip()) == {seq[0]} and len(body.rstrip()) >= len(seq):
                fence = None
            continue
        if not line.strip():
            out.append("")
            prev = "blank"
            continue
        ind = len(line) - len(line.lstrip(" "))
        while stack and ind < stack[-1][0]:
            stack.pop()
        m = MARKER.match(line)
        if m:
            new = stack[-1][1] if stack else ind
            if not stack and prev == "text":
                out.append("")
            stack.append((ind + len(m.group(2)) + len(m.group(3)), new + 4))
            out.append(" " * new + line[ind:])
            prev = "list"
            continue
        shift = stack[-1][1] - stack[-1][0] if stack else 0
        out.append(" " * (ind + shift) + line[ind:])
        if (f := FENCE.match(line)):
            fence = (f.group(1), shift)
        prev = "list" if stack else "text"
    return "\n".join(out)


def readme_page(name, text, when, early=False):
    """The site page for one README: its H1, a banner, then the README."""
    first, _, rest = text.partition("\n")
    if not first.startswith("# "):
        raise SystemExit(f"{name}: README.md does not start with an H1")
    extra = ""
    if name in EXTRA_CREDIT:
        extra = (f" It is extra credit, {points(EXTRA_CREDIT[name])}: see\n    "
                 f"[Extra Credit](../extra-credit.md#{name.split('_')[0]}).")
    banner = (BANNER_EARLY if early else BANNER).format(when=when, name=name, extra=extra)
    return (f"---\nrender_macros: false\n{GENERATED}\n---\n\n"
            f"{first}\n\n{banner}\n{normalize(rest.lstrip(chr(10)))}")


def write_readmes(names, session):
    """Write a page for every README in the course repo; drop stale pages.

    Returns the set of exercise names that have a page.
    """
    shipped = COURSE / "exercises"
    if not shipped.is_dir():
        raise SystemExit(f"no course repo at {COURSE} (set OSLINGS_COURSE)")
    README_DIR.mkdir(parents=True, exist_ok=True)
    released = set()
    for n in names:
        src, early = shipped / n / "README.md", False
        if not src.exists():
            if n not in EARLY:
                continue
            src, early = INSTRUCTOR_EXERCISES / n / "README.md", True
            if not src.exists():
                raise SystemExit(f"{n} is in EARLY but {src} does not exist")
        when = session.get(n, "")
        page = readme_page(n, src.read_text(), when or "in class", early)
        dst = README_DIR / f"{n}.md"
        if not dst.exists() or dst.read_text() != page:
            dst.write_text(page)
        released.add(n)
    for old in README_DIR.glob("*.md"):
        if old.stem not in released and GENERATED in old.read_text():
            old.unlink()
            print(f"  removed {old.relative_to(ROOT)}: not in the course repo")
    return released


def main():
    info = tomllib.load(open(INFO, "rb"))
    old_file = any(e['name'] in RENAME for e in info['exercises'])

    # Session label per exercise, from the schedule.
    session = {}
    for s in sessions():
        for n in s['exercises'] + s['extra']:
            session[n] = session_label(s)

    entries = [(RENAME.get(e['name'], e['name']), e) for e in info['exercises']]
    released = write_readmes([n for n, _ in entries], session)

    rows = {'m1': [], 'm2': []}
    unknown = []
    for n, e in entries + [(n, None) for n in DESIGN_ONLY]:
        if n not in WHAT:
            unknown.append(n)
        short = f"`{n.split('_')[0]}`"
        what = WHAT.get(n, '')
        if n in EXTRA_CREDIT or (e and e.get('extra_credit')):
            short += " ★"
            what = f"*Extra credit, {points(EXTRA_CREDIT.get(n, 0))}.* {what}"
        if n in DESIGN_ONLY:
            link, when, passes = DESIGN_ONLY[n]
            name = f"[**{n}**]({link})"
        else:
            when, passes = session.get(n, 'TBA'), MODE[e['mode']]
            name = (f"[**{n}**](exercises/{n}.md)" if n in released
                    else f"**{n}** (README on release day)")
        rows[group_of(n)].append(f"| {short} | {name} | {what} | {when} | {passes} |")

    out = [HEADER]
    for g in ('m1', 'm2'):
        title, blurb = GROUPS[g]
        out += [f"\n## {title}\n\n{blurb}\n",
                "| # | Exercise | What you build | Session | Passes when |",
                "|---|---|---|---|---|"]
        out += sorted(rows[g], key=order_key)

    out.append("""

Every layer under this line is yours:

```text
rv6$ run mygrep cat notes.txt
the cat sat
```
""")

    OUT.write_text("\n".join(out))
    n = len(info['exercises'])
    n_ec = sum(1 for r in rows['m1'] + rows['m2'] if '★' in r)
    print(f"exercises.md: {n} exercises + {len(DESIGN_ONLY)} design-only — "
          f"Module 1 {len(rows['m1'])}, Module 2 {len(rows['m2'])}, "
          f"{n_ec} of them extra credit"
          f"{' (names translated from the old scheme)' if old_file else ''}")
    early = sorted(e for e in released
                   if not (COURSE / "exercises" / e / "README.md").exists())
    print(f"README pages: {len(released) - len(early)} released (from {COURSE}), "
          f"{len(early)} posted early (from {INSTRUCTOR_EXERCISES}), "
          f"{n - len(released)} not yet")
    check_points()
    unscheduled = [r.split('**')[1] for g in rows.values() for r in g if '| TBA |' in r]
    if unscheduled:
        print(f"  ! not on the schedule: {', '.join(unscheduled)}")
    if unknown:
        print(f"  ! no WHAT blurb for: {', '.join(unknown)}")
    scheduled = set(session)
    registered = {n for n, _ in entries}
    for n in sorted(scheduled - registered):
        print(f"  ! scheduled but not in info.toml: {n}")


if __name__ == "__main__":
    main()
