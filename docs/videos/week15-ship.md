---
hide:
  - toc
---

# Shipped Without an Edit

**Exercise:** `53k_ship_your_commands` · **Fri Dec 4** · **Length:** 6:54 · **Reading:** [Week 15 · What `oslings ship` does](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#53k-ship) · **Explainer:** [Shipped Without an Edit](https://claude.ai/artifact/CDEnn8ordtoJd4wwSwY2yn)

A narrated walk through the explainer, for before Friday's session (Dec 4),
to go with the Week 15 reading
[fork, wait, and the User Shell](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md):
a September command compiles twice from one unedited
source, once for your laptop and once for rv6, and `oslings ship` turns the
rv6 build into a flat image inside the kernel, which `exec` finds by name. The
video reads the course's own `wc`, built for the lab's laptop and for rv6,
then steps through what becomes of the rv6 build: its ELF file, its flat
image, its entry in the shipped table, and `run mywc pantry`, typed at `rv6$`
under `cargo run` on the reference kernel, from the lookup of its name to its
pages, its system calls and what it printed. The skeleton follows, with the
same keys typed and what it printed, and the line the test prints for it. The
video ends on what you write, the test's own commands, and what holds once it
passes. It shows no solution code: only the builds, the image, the table's
entries, the user pages and each call's answer at each step, with an example
file, or the test's own.

<video controls preload="metadata" playsinline width="1920" height="1080" style="width:100%;height:auto">
  <source src="https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-ship.mp4" type="video/mp4">
  <track kind="captions" src="../week15-ship.vtt" srclang="en" label="English" default>
</video>

[Download the video](https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-ship.mp4){ download="week15-ship.mp4" } (MP4, 9 MB) · [Captions](week15-ship.vtt) (WebVTT) · [All eleven Week 15 videos](week15.md)
