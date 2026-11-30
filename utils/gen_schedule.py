"""Generate docs/schedule.yml for CS 326 Fall 2026.

`sessions()` below is the source of truth for dates, types, topics, and the
exercises each session releases. Links are attached automatically by matching
a row's date against the filenames, so they cannot drift as pages are added or
renamed:

  - an exercise row gets the Prep page dated that day (docs/prep/);
  - a lecture row gets the lecture page dated that day as "Lecture", plus its
    deck as "Slides" — every lecture page is dated the Tuesday it is presented;
  - an exam row gets the page dated that day, if any, as "Optional reading"
    (the Dec 8 final-review page, which is read, not lectured);
  - any row gets the short talk deck dated that day (docs/talks/), as
    "Talk · slides" — Week 15's exercise days open with one, and a deck built
    from the exercise READMEs is copied in only on its release day
    (utils/publish_day.py), so the link appears then and not before.

No other lecture or prep page is attached by date. A lecture presented on a different day from
the sessions it serves (week 9's on Oct 13, week 15's on Nov 24) is linked
from those sessions by hand in `sessions()` ("Lecture · given Oct 13"), and so
is the Dec 1 page, written for a lecture that became an exercise day, which
Dec 3 and Dec 4 link as "Reading".
Meeting summaries in docs/summaries/ are attached by date too, as are the
handwritten notes in docs/notes/; the Zoom recordings they go with are listed
in RECORDINGS below, since no local file names those. The interactive
explainers, which are Claude artifacts and so only URLs as well, are listed in
EXPLAINERS and follow a row's manual links.

`utils/check_links.py` checks the result: one Lecture link per lecture row,
every lecture page dated to a lecture or exam row, and more.

Other generators import this module (`from gen_schedule import sessions`), so
keep the table inside `sessions()` and the file writing inside `main()`.

Run from the site repo root:  python3 utils/gen_schedule.py
"""
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LECTURES = ROOT / "docs/lectures"
PREP = ROOT / "docs/prep"
TALKS = ROOT / "docs/talks"
SUMMARIES = ROOT / "docs/summaries"
NOTES = ROOT / "docs/notes"
SECTIONS = ("01", "02")
MONTHS = {m: i for i, m in enumerate(
    ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun",
     "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])}
DAY_ABBR = {"tuesday": "Tue", "thursday": "Thu", "friday": "Fri"}

# Zoom cloud recordings, keyed by (date, section). The meeting summaries in
# docs/summaries/ are found on the filesystem by date, the way Prep and lecture
# pages are, but a recording is only a URL Zoom hands back — nothing local
# names it — so add a line here when one is published. The link is the
# "Shareable link" in Zoom's "Meeting assets ... are ready!" email (or the one
# the recordings page copies). A lecture recorded in more than one piece, because
# the meeting was ended and started again, is a list of links in class order;
# the schedule numbers them "Recording 1", "Recording 2", ...
RECORDINGS = {
    # Aug 25, section 01 was recorded in three pieces: 1:01:52, 0:04:44, 0:29:00.
    ("Aug 25", "01"): [
        "https://usfca.zoom.us/rec/share/z7prfLm1YikFwrwOD3e8txDBxm5LA9DJf6sgmSyoblTcK8KsEmVHYoHrPwmlZp-L.Z1_R2ID1ZD217wSD",
        "https://usfca.zoom.us/rec/share/i3qkzGRSv_b7zrKNf26_zY-Pf1Y6ZCc44F2qrtCguVCa69NLUtjrs8PyUvxWOivF.GMjv-yVfMsY57FDT",
        "https://usfca.zoom.us/rec/share/OvPhAOVSu8y2xitULb28UIcLfjuRG2CDKiA9OiTmkMUZ0u8qoCjXAudxnh6FiTyD.BCKTtCRGEFpuSB4R",
    ],
    ("Aug 25", "02"): "https://usfca.zoom.us/rec/share/L5SSj9jsHJ4gQJ1xYRUeVyvS-zaNtqIVtFeevkJkD24VZv9g2z7rAl32Ap4tWHLY.F0XBjeiygwntJaDq",
    ("Sep 1", "01"): "https://usfca.zoom.us/rec/share/yefQondgg__w5cX22SkF9KE7IQJRJfuJ7oPJ42u0eI3JIZCJyBewhrgQh4ZH0E1Z.jZ9IsKy8sHgOkNJT",
    ("Sep 1", "02"): "https://usfca.zoom.us/rec/share/1hTUJ5B9GP5HyW-5fH52i0WyYJqYUuyfUgCh1ni-YercJgl0x5rdIJ3gq26h5oug.L_6UlW_im3llbIip?startTime=1788300688000",
    ("Sep 8", "01"): "https://usfca.zoom.us/rec/share/FMwxTDEek1wfPfl9tilLEa5RP3cMAaCnJoq6f7YR79yk8VAfj5la9Mc7K9fBy0mp.LyM0m-3mJVxuJ_mm",
    ("Sep 15", "01"): "https://usfca.zoom.us/rec/share/rgQAEYFeV-wa7ww7v6WOoQ-1bjKAPHKvNzbaFpn04UNQPqS5jQi6g7Khs1DYXs_i.43iheLAm9LQXRkCC",
    ("Sep 15", "02"): "https://usfca.zoom.us/rec/share/rkdkJscYX9BItlDWnxLXeDXSGkWqTJKBmcxSSiOdy9fXWboG8_ewXqzUsQLVEH07.wy5KtjnEuukz5H9r",
    ("Sep 22", "01"): "https://usfca.zoom.us/rec/share/UKsLDyxHP_cDO8VzQK6D39xhH7mX6FzJBRx-Ewe0LjFhutyebqh4AdDyldJXla_w.XcCGLLS6554hW0jl",
    ("Sep 22", "02"): "https://usfca.zoom.us/rec/share/TYYJa0DjpmH-m_2ULM2wDjO2cZBjTmV-R5rdNdU0BxZPopktn646WCgQugTTC0G2.CPy0Ye8Pp_rvTE0e",
    ("Sep 29", "01"): "https://usfca.zoom.us/rec/share/Hqq99Q8F9Z3Jm10ZsV3HZ0BpD6gkGJbraC-fxY2_KMBR2AvO7Bkx_EragWWD0Mvk.mLJCJOLhgxogZXdc",
    ("Sep 29", "02"): "https://usfca.zoom.us/rec/share/BlVQiD4OdDuWJmU9jN-er0kuS8rtssYS6deb-G_Ar0O91RyEkDkw1vKsi2e2AjaP.UIxldOUOIETYMOE7",
    ("Oct 6", "01"): "https://usfca.zoom.us/rec/share/8g-j3Phys_08umjl8_0JSZf9_XUeyupN5fEYgzClkFqHo_PCCBhBKew6B45Y0vIc.q4t6JG1hSTlCMnNp",
    ("Oct 6", "02"): "https://usfca.zoom.us/rec/share/CZUmGjWgJDkFbkeupLSCm_ODoIt_QjXxhLsudbfAdBlZa-05SrDMt5-ScrDDSyv1.5jPkDYsmEh0LsT8s",
    ("Oct 13", "01"): "https://usfca.zoom.us/rec/share/DfZrhJwGXrpACDRs-C9P_Zi-tZnX-nZxVgyqUNAKJ_ldhojoUN-gb7oV3L9FujMq.Dp7H6neI5kwzsL1l",
    ("Oct 13", "02"): "https://usfca.zoom.us/rec/share/Q9jZ1UehdmMa4uY4NgEQqwklESyA8smqQ-rIlbmpXe2FQWtwopgTKxpy4apjsKHl.VlC1rAWfa1HT9U7Y",
    ("Oct 27", "01"): "https://usfca.zoom.us/rec/share/YZt81EHrpRdh1_YLWkvSwfOvpMKyiUIaWhV2tRaFaXKC4BxcnhuZwctzwG0gZEJl.wy5HQrtKA57DWyuI",
    ("Oct 27", "02"): "https://usfca.zoom.us/rec/share/-r2zUMCoLHVxitUHZNB4K9gQpZvFDiBz6AiGVGU_MSndHVRzU6K6xrPQaxXd7lLh.tmjBxqCzB3gDvLBM",
    ("Nov 3", "01"): "https://usfca.zoom.us/rec/share/lDIcY9ddZoy3anZUhg9HvNMoTvSkfigA0g86bFLu4rzyFyqY1GAHmU8yNTw9I0DF.5yhI0EeAEf4J_gsX",
    ("Nov 3", "02"): "https://usfca.zoom.us/rec/share/44asZ3Dq1S7VX3mheux3wA4HVe7u_0j8i8-FJXMmBHcinRxVi7A-i9lfrHQWnA6R.QP2v6oGCv6vci1Ws",
    ("Nov 10", "01"): "https://usfca.zoom.us/rec/share/knnQPNqsDvnJjTu2zJqujgdki-n20xMeh87d4JvzG3bE6hoAxpJRENApEDOMUPf0.yaRIdUVXHKcAwSDp",
    ("Nov 10", "02"): "https://usfca.zoom.us/rec/share/-qo02J9arZkOhlKiaGGl6fWa3MML-WVaaDFeRqG_SpEMx8N3X-4hlyB05dAmCopW.xml5jGYL789ipXyE",
    ("Nov 17", "01"): "https://usfca.zoom.us/rec/share/MgQPyRb1-5koY0buCZ6E9cl2v3Js6pd4uO-z8nuXjah9OEsJyJXwgfG2e2VE1mhQ.s3SMJERLp8LjIqqP",
    # Nov 17, section 02: Zoom kept only 0:16:33 of the session, the one recording it sent.
    ("Nov 17", "02"): "https://usfca.zoom.us/rec/share/yoTbPAdVSfZccNdBBr44K9eVyIkHl7xoIjk3Nyzy9CEXdrbuA_RkWAWdKUQ0T8P1.J-PWtmVeEpNssARE",
    ("Nov 24", "01"): "https://usfca.zoom.us/rec/share/cvV68UxaIUPIGsoDLb02M_9t_uAfKxrElkean-F4uBKfxis-pubbZeKP9dqQHFyN.7KV4OBoULLMffAmS",
    ("Nov 24", "02"): "https://usfca.zoom.us/rec/share/VcilqJa-wUp30Ildaq8ErgvMK1PLiS_PhmBq2Tkuud_2FeaaJQIstwOV21vM14Ci.QBzkY6z6Vfjlqaqh",
}

# Interactive explainers, published as Claude artifacts: (session date, the
# artifact's own title, its id). Like a recording, an explainer is only a URL
# that nothing local names, so add a line here once it is shared on claude.ai as
# "Anyone with the link". An explainer for an exercise is one of two kinds, and
# CONTRIBUTING.md ("Explainers and videos") has the rules for each:
#   - Solution-bearing: it walks through that day's reference solution. Its
#     line goes up only once that solution has shipped, on the session's row,
#     and no page read before the session links it.
#   - Solution-free, like Weeks 7's, 9's, 10's, 11's, 12's and 15's: it shows
#     no code for anything a student writes, only machine state, given code and
#     test output, and the instructor vouches for that. Its line may go up
#     before the session. It is also linked from the hub page on the lecture's
#     row and the week's first session's row (docs/videos/week07.md for Week 7,
#     docs/videos/week09.md for Week 9, docs/videos/week10.md for Week 10,
#     docs/videos/week11.md for Week 11, docs/videos/week12.md for Week 12,
#     docs/videos/week15.md for Week 15), and that week's prep pages link the
#     film that walks through it, whose player page links it.
# The ones that walk through only given `ulib` code are neither: their lines
# may go up at any time, on the session's row alone.
# A flat list rather than a dict keyed by date, so a second line for the same
# day adds to that day instead of silently replacing it.
ART = "https://claude.ai/artifact/"
EXPLAINERS = [
    ("Sep 10", "page_align_up, Bit by Bit", "AUziX2eDdauYroECE1cZ4F"),
    ("Sep 17", "One Name, Many Types", "LctgcmEEgUCqqAvxZ8NLYB"),
    ("Sep 18", "read_file, Step by Step", "LYdAVow7q9teRVPQsyo41B"),
    ("Sep 18", "One Source, Two Machines", "EkLSyVkPKox7nnUR6DsY8a"),
    ("Sep 18", "The ulib Surface", "RoZQbRWrrSYnRzg3i641dX"),
    ("Sep 25", "wc, the Vec Way", "E9YxsV8HHD4hDepe1ko5Qc"),
    ("Sep 25", "Lines, Buffer by Buffer", "BpgM2kHRFvut8j4VX31fGR"),
    ("Oct 1", "The RISC-V Assembly Bridge", "PJa4qsFhcmyyrg8w1fGLJS"),
    ("Oct 8", "Reset to Rust", "B9yNe3QyxKETWh6vx4NEMo"),
    ("Oct 8", "The Free List", "27NDxWWruWL9fM7HsicED7"),
    ("Oct 9", "Sv39, Field by Field", "Fnb8VPHZPKGMqBR9LX2wP3"),
    ("Oct 9", "Sv39, Level by Level", "PGDBiEroHNUFMc9BqeucV9"),
    ("Oct 22", "The Process Table", "2facgHTFnageeBWSvgYVPY"),
    ("Oct 23", "Save Here, Load There", "6egDZD6t2RrmoDoen2YuaJ"),
    ("Oct 23", "Round Robin, by the Cursor", "VxxxuK5B3AEeHFCZdZGfFL"),
    ("Oct 23", "The Double Switch", "WZFaf1My4MZTrudwutMTEy"),
    ("Oct 29", "One Atomic Step", "R7FQ5qGPtLLYMmANurEaDJ"),
    ("Oct 29", "The Guard Holds It", "4AGctGPCFZQM4SLvpv16tK"),
    ("Oct 29", "Two Counts on One Page", "EXGs5GbbrrPuzfrsdy2fhx"),
    ("Oct 30", "The Identity Map", "KyhnBTLZ8d97SXBw7Jwqd8"),
    ("Oct 30", "Packing satp", "4Kx6PtPXmr9tegvpH7VUyz"),
    ("Nov 5", "Names Live in Directories", "RSj4CPZFpb9qJHD6USUH8P"),
    ("Nov 5", "Errors Are Values", "Cb9F5ZqKSTVrQN4U1mxwBP"),
    ("Nov 6", "Needs This First", "4Ca1P5C4ww4eG7tfNp628U"),
    ("Nov 6", "Step Past the Breakpoint", "1DoaeiwFVGQfNmPjucggQz"),
    ("Nov 6", "Three Gates and a Pending Bit", "TUYjAEYqa8g7VbRJKFk5mr"),
    ("Nov 12", "Four Bytes, One Claim", "TYhow86F3N4K4R9cAqY7SH"),
    ("Nov 12", "The First Word Decides", "JD4PbgeJoyTEqSwFRSW6RW"),
    ("Nov 12", "Each Command Decides", "69tjrJXenApSEWYXf8Vxdx"),
    ("Nov 13", "One Bit Is the Wall", "D7rgr68HdWzKV2cADtnAg2"),
    ("Nov 13", "Parked in the Trapframe", "UtJxmBPPaTWJvHHdxymvo2"),
    ("Nov 13", "A Number in a7", "GEDojfRveMi5jn7Sm7sXuG"),
    ("Dec 1", "Strings Above, Pointers Below", "9wu81QpguTtcoYAA5GuACC"),
    ("Dec 1", "Four Registers Start It", "GxrSkCV5ddu56RuJchdfwC"),
    ("Dec 1", "A Slot in Your Table", "3Qswjn3NsUhD2T1hhGnMhP"),
    ("Dec 1", "The Offset Remembers", "EFC9tRmj3c5EazoUMoQN8z"),
    ("Dec 3", "One Fork, Two Paths", "6ECwpF44qgTXfQfxUwvxP4"),
    ("Dec 3", "Exit, Then Wait", "27hUGfhqXxLzZNR4e4eBV4"),
    ("Dec 3", "New Program, Same Process", "Ag7YkojbjxoChZo8SP5QiX"),
    ("Dec 4", "Shipped Without an Edit", "CDEnn8ordtoJd4wwSwY2yn"),
    ("Dec 4", "From Keypress to Exit", "4UU9Q2pVQT7CVysiv3Bzre"),
    ("Dec 4", "Headers Say Where", "9zsP6AY1tpZmeKj5kHqyaL"),
    ("Dec 4", "The Timer Takes It Back", "HxX9xDiAcyp99Gf7cJvsTb"),
]


def stamp(date_str):
    """"Oct 6" -> "2026-10-06"."""
    mon, day = date_str.split()
    return f"2026-{MONTHS[mon]:02d}-{int(day):02d}"


def prep_links(date_str):
    """[("Prep", url)] for the prep page written for `date_str`, if any."""
    return [("Prep", f"prep/{md.stem}/")
            for md in sorted(PREP.glob(f"*-cs326-{stamp(date_str)}-prep-*.md"))]


def talk_links(date_str):
    """[("Talk · slides", url)] for the short talk deck dated `date_str`, if any.

    A deck drawn from the exercise READMEs is public only once it sits in
    docs/talks/, which happens on its release day, so the schedule links it
    from then on and never before.
    """
    return [("Talk · slides", f"talks/{deck.name}")
            for deck in sorted(TALKS.glob(f"*-cs326-{stamp(date_str)}-*-slides.html"))]


def rel(url):
    """Site-root-relative form of an internal URL; external URLs pass through."""
    return url if url.startswith("http") else url.lstrip("/")


def lecture_links(date_str, label="Lecture"):
    """[(label, url), ("Slides", url)] for the lecture page dated `date_str`.

    The deck is added only when a `-slides.html` sits beside the page (the
    Dec 8 reading has none). `main()` calls this for lecture rows ("Lecture")
    and exam rows ("Optional reading") only.
    """
    out = []
    for md in sorted(LECTURES.glob(f"*-cs326-{stamp(date_str)}-*.md")):
        out.append((label, f"lectures/{md.stem}/"))
        if (LECTURES / f"{md.stem}-slides.html").exists():
            out.append(("Slides", f"lectures/{md.stem}-slides.html"))
    return out


def section_resources(date_str):
    """{"01": {"recording": url, "notes": url, "summary": url}, ...} for `date_str`.

    A lecture recorded in pieces has "recordings": [url, ...] in place of
    "recording". Sections with nothing published yet are left out, so a session
    carries a Sec01/Sec02 line only once it has one of the three.
    """
    out = {}
    for sec in SECTIONS:
        res = {}
        if rec := RECORDINGS.get((date_str, sec)):
            if isinstance(rec, str):
                res["recording"] = rec
            else:
                res["recordings"] = list(rec)
        # Handwritten notes, exported from class: "CS326-02 2026-09-01 Topic.pdf".
        # The topic is free text, so match on the section and date only.
        pdfs = sorted(NOTES.glob(f"CS326-{sec} {stamp(date_str)} *.pdf"))
        if pdfs:
            res["notes"] = f"notes/{pdfs[0].name}"
        md = SUMMARIES / f"cs326-{sec}-{stamp(date_str)}-summary.md"
        if md.exists():
            res["summary"] = f"summaries/{md.stem}/"
        if res:
            out[sec] = res
    return out


def short(name):
    """"33k_paging" -> "33k"."""
    return name.split("_")[0]


def sessions():
    """The confirmed Fall 2026 calendar, one dict per class meeting.

    type: lecture | exercise | exam | holiday
      lecture   Tuesday: the week's lecture, ending with a walk-through of the
                Thursday and Friday Prep pages. The lecture page and deck dated
                that day attach as "Lecture" and "Slides".
      exercise  Thursday / Friday: an exercise session, and Week 15's Tuesday,
                Dec 1, too. Its Prep page attaches by date; its lecture is the
                Tuesday row's, except where a manual "Lecture · given <date>"
                or "Reading" link below says otherwise.
      exam      in-class exam: the two midterms (Thursday) and the final,
                which is given in the last Tuesday slot, not in finals week.
                A page dated that day attaches as "Optional reading".
      holiday   no meeting
    exercises: the long names released at the start of the session
    extra:     extra-credit exercises released the same day
    due:       derived — the short forms, e.g. "12c, 13c · 14c extra credit"
    """
    S = []

    def add(week, day, date, typ, topic, exercises=(), extra=(), links=None):
        exercises, extra = list(exercises), list(extra)
        due = ", ".join(short(n) for n in exercises)
        if extra:
            ec = ", ".join(short(n) for n in extra)
            due = f"{due} · {ec} extra credit" if due else f"{ec} extra credit"
            ec_topic = " · ".join(f"{short(n)} {'_'.join(n.split('_')[1:])}" for n in extra)
            topic = f"{topic} · extra credit {ec_topic}"
        S.append(dict(week=week, day=day, date=date, type=typ, topic=topic,
                      exercises=exercises, extra=extra, due=due or None,
                      links=links or []))

    L = lambda *pairs: [{"text": t, "url": u} for t, u in pairs]

    # Week 9 has no Tuesday (fall break), so its lecture is given the Tuesday
    # before, Oct 13, and both of its sessions link back to it.
    WEEK9 = "/lectures/09-cs326-2026-10-13-processes-context-switch-and-scheduling"
    WEEK9_LECTURE = (("Lecture · given Oct 13", f"{WEEK9}/"),
                     ("Slides · given Oct 13", f"{WEEK9}-slides.html"))
    # Week 15's lecture is given the Tuesday before Thanksgiving, Nov 24, and
    # its three exercise days follow: Tue Dec 1, Thu Dec 3 and Fri Dec 4, each
    # opening with a 15-minute talk. (Dec 1 was planned as a second lecture
    # until Nov 29.) Dec 1 links the Nov 24 page back; Dec 3 and Dec 4 link the
    # page written for that second lecture, which is now reading.
    WEEK15A = "/lectures/15-cs326-2026-11-24-exec-and-file-descriptors"
    WEEK15A_LECTURE = (("Lecture · given Nov 24", f"{WEEK15A}/"),
                       ("Slides · given Nov 24", f"{WEEK15A}-slides.html"))
    WEEK15B = "/lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell"
    WEEK15B_READING = (("Reading · fork, wait, and the User Shell", f"{WEEK15B}/"),)

    # ---- Module 1 : Rust, commands, and the bridges to bare metal ---------
    add(1, 'tuesday', 'Aug 25', 'lecture', 'Building an Operating System, and Your First Rust',
        links=L(("Syllabus", "/syllabus/"), ("Setup", "/assignments/setup/"),
                ("Dev Setup", "/guides/dev-setup/")))
    add(1, 'thursday', 'Aug 27', 'exercise', 'Setup session · 00r hello_rust',
        exercises=['00r_hello_rust'],
        links=L(("Setup", "/assignments/setup/"), ("Dev Setup", "/guides/dev-setup/"),
                ("Using OSlings", "/guides/oslings-usage/")))
    add(1, 'friday', 'Aug 28', 'exercise', '01r control_flow',
        exercises=['01r_control_flow'],
        links=L(("Rust for Systems", "/guides/rust-for-systems/")))

    add(2, 'tuesday', 'Sep 1', 'lecture', 'Ownership and Borrowing',
        links=L(("In-class slides", "/inclass/week02-slides.html"),
                ("Code and output", "/inclass/week02-examples.html")))
    add(2, 'thursday', 'Sep 3', 'exercise', '02r ownership', exercises=['02r_ownership'])
    add(2, 'friday', 'Sep 4', 'exercise', '03r borrowing', exercises=['03r_borrowing'])

    add(3, 'tuesday', 'Sep 8', 'lecture', 'Structs, impl, Enums, and match',
        links=L(("In-class slides", "/inclass/week03-slides.html"),
                ("Code and output", "/inclass/week03-examples.html")))
    add(3, 'thursday', 'Sep 10', 'exercise', '04r structs_impl', exercises=['04r_structs_impl'])
    add(3, 'friday', 'Sep 11', 'exercise', '05r enums_match', exercises=['05r_enums_match'])

    add(4, 'tuesday', 'Sep 15', 'lecture', 'Collections, Traits, Errors, and Your First Command',
        links=L(("In-class slides", "/inclass/week04-slides.html"),
                ("Code and output", "/inclass/week04-examples.html")))
    add(4, 'thursday', 'Sep 17', 'exercise', '06r collections · 07r traits',
        exercises=['06r_collections', '07r_traits'])
    add(4, 'friday', 'Sep 18', 'exercise', '08r errors · 10c echo',
        exercises=['08r_errors', '10c_echo'],
        links=L(("ulib and Commands", "/guides/ulib-and-commands/")))

    add(5, 'tuesday', 'Sep 22', 'lecture', 'Streams of Bytes: cat, wc, and grep',
        links=L(("Code and output", "/inclass/week05-examples.html")))
    add(5, 'thursday', 'Sep 24', 'exercise', '11c cat', exercises=['11c_cat'])
    add(5, 'friday', 'Sep 25', 'exercise', '12c wc · 13c grep',
        exercises=['12c_wc', '13c_grep'], extra=['14c_head'],
        links=L(("Extra Credit", "/assignments/extra-credit/")))

    add(6, 'tuesday', 'Sep 29', 'lecture', 'Below Rust: Assembly, unsafe, and no_std',
        links=L(("Code and output", "/inclass/week06-examples.html")))
    add(6, 'thursday', 'Oct 1', 'exercise', '20a asm_bridge — QEMU deadline',
        exercises=['20a_asm_bridge'],
        links=L(("RISC-V", "/guides/riscv/"), ("QEMU and GDB", "/guides/qemu-gdb/"),
                ("Video · baby_swtch, Step by Step", "/videos/babyswtch/")))
    add(6, 'friday', 'Oct 2', 'exercise', '21r unsafe_bridge · 30k kernel_basics',
        exercises=['21r_unsafe_bridge', '30k_kernel_basics'],
        links=L(("Memory Map", "/guides/memory-map/")))

    # ---- Module 2 : Build the kernel --------------------------------------
    add(7, 'tuesday', 'Oct 6', 'lecture', 'From Reset to Page Tables: Boot, the Free List, and Sv39',
        links=L(("Watch first · Week 7", "/videos/week07/"),
                ("Practice Set 1", "/assignments/practice-set-01/"),
                ("Code and output", "/inclass/week07-examples.html")))
    add(7, 'thursday', 'Oct 8', 'exercise', '31k boot · 32k physical_memory',
        exercises=['31k_boot', '32k_physical_memory'],
        links=L(("Watch first · Week 7", "/videos/week07/"),
                ("Video · Reset to Rust", "/videos/week07-reset-to-rust/"),
                ("Video · The Free List", "/videos/week07-free-list/")))
    add(7, 'friday', 'Oct 9', 'exercise', '33k paging', exercises=['33k_paging'],
        links=L(("Sv39 Paging", "/guides/sv39-paging/"),
                ("Video · Sv39, Field by Field", "/videos/week07-sv39-fields/"),
                ("Video · Sv39, Level by Level", "/videos/week07-sv39-walk/")))

    add(8, 'tuesday', 'Oct 13', 'lecture', "Week 9's lecture: Processes, the Context Switch, and Scheduling",
        links=L(("Watch first · Week 9", "/videos/week09/"),
                ("Exam Prep", "/guides/exam-prep/"),
                ("Practice Set 1", "/assignments/practice-set-01/")))
    add(8, 'thursday', 'Oct 15', 'exam', 'MIDTERM 1 — Module 1 + kernel through 33k paging',
        links=L(("Midterm 1", "/assignments/midterm-1/"), ("Solutions", "/assignments/midterm-1-solutions/"),
                ("Exam Prep", "/guides/exam-prep/")))
    add(8, 'friday', 'Oct 16', 'holiday', 'No class — exam week')

    add(9, 'tuesday', 'Oct 20', 'holiday', 'Fall Break — no class')
    add(9, 'thursday', 'Oct 22', 'exercise', '34k processes', exercises=['34k_processes'],
        links=L(*WEEK9_LECTURE,
                ("Watch first · Week 9", "/videos/week09/"),
                ("Video · The Process Table", "/videos/week09-process-table/")))
    add(9, 'friday', 'Oct 23', 'exercise', '35k context_switch · 36k scheduling',
        exercises=['35k_context_switch', '36k_scheduling'],
        links=L(*WEEK9_LECTURE,
                ("Video · Save Here, Load There", "/videos/week09-context-switch/"),
                ("Video · Round Robin, by the Cursor", "/videos/week09-round-robin/"),
                ("Video · The Double Switch", "/videos/week09-double-switch/")))

    add(10, 'tuesday', 'Oct 27', 'lecture', 'Locks, Semaphores, and Turning the MMU On',
        links=L(("Watch first · Week 10", "/videos/week10/")))
    add(10, 'thursday', 'Oct 29', 'exercise', '37k spinlocks · 38k semaphores',
        exercises=['37k_spinlocks', '38k_semaphores'],
        links=L(("Watch first · Week 10", "/videos/week10/"),
                ("Video · One Atomic Step", "/videos/week10-atomic-step/"),
                ("Video · The Guard Holds It", "/videos/week10-guard/"),
                ("Video · Two Counts on One Page", "/videos/week10-two-counts/")))
    add(10, 'friday', 'Oct 30', 'exercise', '39k virtual_memory',
        exercises=['39k_virtual_memory'],
        links=L(("QEMU and GDB", "/guides/qemu-gdb/"),
                ("Video · The Identity Map", "/videos/week10-identity-map/"),
                ("Video · Packing satp", "/videos/week10-satp/")))

    add(11, 'tuesday', 'Nov 3', 'lecture', 'Files, Boot Order, and Traps',
        links=L(("Watch first · Week 11", "/videos/week11/")))
    add(11, 'thursday', 'Nov 5', 'exercise', '40k filesystem',
        exercises=['40k_filesystem'], extra=['41k_devices'],
        links=L(("Extra Credit", "/assignments/extra-credit/"),
                ("Watch first · Week 11", "/videos/week11/"),
                ("Video · Names Live in Directories", "/videos/week11-names/"),
                ("Video · Errors Are Values", "/videos/week11-errors/")))
    add(11, 'friday', 'Nov 6', 'exercise', '42k boot_to_life · 43k traps · 44k interrupts',
        exercises=['42k_boot_to_life', '43k_traps', '44k_interrupts'],
        links=L(("Withdraw deadline", "/syllabus/"),
                ("Video · Needs This First", "/videos/week11-boot-order/"),
                ("Video · Step Past the Breakpoint", "/videos/week11-step-past/"),
                ("Video · Three Gates and a Pending Bit", "/videos/week11-three-gates/")))

    add(12, 'tuesday', 'Nov 10', 'lecture', 'The Console, the Shell, and User Mode',
        links=L(("rv6 Architecture", "/guides/rv6-architecture/"),
                ("Practice Set 2", "/assignments/practice-set-02/"),
                ("Watch first · Week 12", "/videos/week12/")))
    add(12, 'thursday', 'Nov 12', 'exercise', '45k console · 46k shell',
        exercises=['45k_console', '46k_shell'], extra=['47k_file_commands'],
        links=L(("Extra Credit", "/assignments/extra-credit/"),
                ("Watch first · Week 12", "/videos/week12/"),
                ("Video · Four Bytes, One Claim", "/videos/week12-ring/"),
                ("Video · The First Word Decides", "/videos/week12-words/"),
                ("Video · Each Command Decides", "/videos/week12-facts/")))
    add(12, 'friday', 'Nov 13', 'exercise', '48k user_mode', exercises=['48k_user_mode'],
        links=L(("Video · One Bit Is the Wall", "/videos/week12-wall/"),
                ("Video · Parked in the Trapframe", "/videos/week12-trapframe/"),
                ("Video · A Number in a7", "/videos/week12-a7/")))

    add(13, 'tuesday', 'Nov 17', 'lecture', 'Midterm 2 Review',
        links=L(("Exam Prep", "/guides/exam-prep/"),
                ("Practice Set 2", "/assignments/practice-set-02/")))
    add(13, 'thursday', 'Nov 19', 'exam', 'MIDTERM 2 — 34k processes through 48k user mode',
        links=L(("Midterm 2", "/assignments/midterm-2/"), ("Exam Prep", "/guides/exam-prep/")))
    add(13, 'friday', 'Nov 20', 'holiday', 'No class — exam week')

    add(14, 'tuesday', 'Nov 24', 'lecture', "Week 15's lecture: exec and File Descriptors",
        links=L(("Watch first · Week 15", "/videos/week15/")))
    add(14, 'thursday', 'Nov 26', 'holiday', 'Thanksgiving — no class')
    add(14, 'friday', 'Nov 27', 'holiday', 'Thanksgiving — no class')

    add(15, 'tuesday', 'Dec 1', 'exercise', '49k exec · 50k file_descriptors',
        exercises=['49k_exec', '50k_file_descriptors'],
        links=L(*WEEK15A_LECTURE,
                ("Watch first · Week 15", "/videos/week15/"),
                ("Video · Strings Above, Pointers Below", "/videos/week15-argv/"),
                ("Video · Four Registers Start It", "/videos/week15-start/"),
                ("Video · A Slot in Your Table", "/videos/week15-fds/"),
                ("Video · The Offset Remembers", "/videos/week15-offset/")))
    add(15, 'thursday', 'Dec 3', 'exercise', '51k fork_wait · 52k userland',
        exercises=['51k_fork_wait', '52k_userland'],
        links=L(*WEEK15B_READING,
                ("Video · One Fork, Two Paths", "/videos/week15-fork/"),
                ("Video · Exit, Then Wait", "/videos/week15-wait/"),
                ("Video · New Program, Same Process", "/videos/week15-exec/")))
    add(15, 'friday', 'Dec 4', 'exercise', '53k ship_your_commands',
        exercises=['53k_ship_your_commands'],
        extra=['54k_elf_loader', '60k_preemption'],
        links=L(*WEEK15B_READING,
                ("Extra Credit", "/assignments/extra-credit/"),
                ("Practice Set 3", "/assignments/practice-set-03/"),
                ("Video · Shipped Without an Edit", "/videos/week15-ship/"),
                ("Video · From Keypress to Exit", "/videos/week15-long/"),
                ("Video · Headers Say Where", "/videos/week15-elf/"),
                ("Video · The Timer Takes It Back", "/videos/week15-preempt/")))

    add(16, 'tuesday', 'Dec 8', 'exam',
        'FINAL EXAM — a third each: Midterm 1, Midterm 2, and 49k–52k',
        links=L(("Final Exam", "/assignments/final/"),
                ("Exam Prep", "/guides/exam-prep/"),
                ("Practice Set 3", "/assignments/practice-set-03/")))
    return S


def session_label(s):
    """"Thu Oct 1" — the form the exercises table uses."""
    return f"{DAY_ABBR[s['day']]} {s['date']}"


def q(text):
    return '"' + str(text).replace('\\', '\\\\').replace('"', '\\"') + '"'


def main():
    S = sessions()
    # An EXPLAINERS line whose date matches no teaching row would never reach
    # schedule.yml, and check_links.py only checks what does. Refuse it instead.
    meets = {s["date"] for s in S if s["type"] != "holiday"}
    unknown = sorted({d for d, _, _ in EXPLAINERS} - meets)
    if unknown:
        raise SystemExit(f"EXPLAINERS dates with no teaching session: {', '.join(unknown)}")
    out = ['# CS 326 Fall 2026 Schedule Data',
           '# Generated by utils/gen_schedule.py — edit sessions() there, not this file.',
           '# The table in docs/index.md renders these rows.',
           'semester: "Fall 2026"',
           'course: "CS 326 Operating Systems"',
           '',
           '# Weekly schedule data',
           '',
           'weeks:', '']
    weeks = {}
    for s in S:
        weeks.setdefault(s['week'], []).append(s)
    attached = set()  # lecture page stems that made it onto a row

    for w in sorted(weeks):
        out.append(f'# === WEEK {w} ===')
        out.append(f'  - week: {w}')
        for s in weeks[w]:
            # Auto-discovered links first: Prep, then the lecture page and its
            # deck, then the manual links, then the row's EXPLAINERS. Each
            # lecture page is dated the Tuesday it is presented, so it attaches
            # to that row as the "Lecture". An exam row's page (the Dec 8 final
            # review) is revision nobody lectures, so it is labeled "Optional
            # reading".
            # Exercise and holiday rows get no page by date; the sessions a
            # lecture is given away from (Oct 22/23, Dec 1) link it by hand, and
            # Dec 3/4 link the Dec 1 page as "Reading". A short talk deck dated
            # the row's day comes after the lecture links.
            auto = prep_links(s["date"])
            label = {"lecture": "Lecture",
                     "exam": "Optional reading"}.get(s["type"])
            if label:
                page = lecture_links(s["date"], label)
                auto += page
                attached.update(u.split("/")[1] for t, u in page if t == label)
            auto += talk_links(s["date"])
            attached.update(l["url"].strip("/").split("/")[1] for l in s["links"]
                            if l["url"].startswith("/lectures/") and l["url"].endswith("/"))
            # Internal links are written relative to the site root (no leading
            # slash): docs/index.md sits at the root, so they resolve whether
            # the site is served at a domain root or under a repo subpath.
            links = [{"text": t, "url": rel(u)} for t, u in auto] + \
                    [{"text": l["text"], "url": rel(l["url"])} for l in s["links"]]
            links += [{"text": f"Explainer · {t}", "url": ART + i}
                      for d, t, i in EXPLAINERS if d == s["date"]]
            out.append(f'    {s["day"]}:')
            out.append(f'      date: {q(s["date"])}')
            out.append(f'      type: {q(s["type"])}')
            out.append(f'      topic: {q(s["topic"])}')
            if s['exercises']:
                out.append(f'      exercises: [{", ".join(s["exercises"])}]')
            if s['extra']:
                out.append(f'      extra: [{", ".join(s["extra"])}]')
            if s['due']:
                out.append(f'      due: {q(s["due"])}')
            for sec, res in section_resources(s["date"]).items():
                out.append(f'      section_{sec}:')
                for key in ("recording", "recordings", "notes", "summary"):
                    if key == "recordings" and key in res:
                        out.append('        recordings:')
                        out += [f'          - {q(url)}' for url in res[key]]
                    elif key in res:
                        out.append(f'        {key}: {q(res[key])}')
            if links:
                out.append('      links:')
                for l in links:
                    out.append(f'        - text: {q(l["text"])}')
                    out.append(f'          url: {q(l["url"])}')
            out.append('')
        out.append('')

    (ROOT / 'docs/schedule.yml').write_text('\n'.join(out))

    teaching = [s for s in S if s['type'] != 'holiday']
    print(f"sessions written: {len(S)}  (teaching: {len(teaching)}, holidays: {len(S)-len(teaching)})")
    print("by type:", dict(Counter(s['type'] for s in teaching)))
    print("weeks:", len(weeks))
    resources = [section_resources(s['date']) for s in S]
    have = lambda key: sum(1 for r in resources for res in r.values() if key in res)
    pages = sorted(md.stem for md in LECTURES.glob("*.md"))
    stray = [p for p in pages if p not in attached]
    print(f"lecture pages attached: {len(attached)} of {len(pages)}")
    for p in stray:
        print(f"  ! {p}.md is not dated to a lecture or exam row, and no row links it")
    print(f"section resources: {have('recording') + have('recordings')} recordings, "
          f"{have('notes')} note sets, {have('summary')} summaries")
    print(f"explainers: {len(EXPLAINERS)}")
    n_ex = sum(len(s['exercises']) for s in S)
    n_ec = sum(len(s['extra']) for s in S)
    print(f"exercises scheduled: {n_ex} core + {n_ec} extra credit")
    missing_prep = [s for s in S if s['type'] == 'exercise' and not prep_links(s['date'])]
    if PREP.is_dir() and any(PREP.glob('*.md')):
        print(f"exercise rows without a Prep page: {len(missing_prep)}")
    else:
        print("no docs/prep/ pages yet — Prep links will attach as they are written")


if __name__ == "__main__":
    main()
