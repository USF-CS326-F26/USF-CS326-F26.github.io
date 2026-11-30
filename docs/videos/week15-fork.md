---
hide:
  - toc
---

# One Fork, Two Paths

**Exercise:** `51k_fork_wait` · **Thu Dec 3** · **Length:** 6:36 · **Lecture:** [Week 15 · One call, two returns](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#51k-fork) · **Explainer:** [One Fork, Two Paths](https://claude.ai/artifact/6ECwpF44qgTXfQfxUwvxP4)

A narrated walk through the explainer, for before Thursday's session (Dec 3),
to go with the Week 15 reading
[fork, wait, and the User Shell](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md):
`fork` makes a second process running the caller's
program from the same place, and a `fork` that makes no child answers the
caller alone. The video reads an example program that writes a line, calls
`fork` once and then branches, then steps through its `fork` on the reference
kernel, watching the CPU, two slots of the process table and each call's
answer as the processes resume. The skeleton follows, whose `fork` makes no
second process, with what the program prints; then the reference's whole run,
turn by turn. Then the skeleton and two other broken kernels, A and B, for
which the test prints the same first line, and kernel C, for which it prints
less. The video ends on what you write, the test's own programs, and how to
read a failure. It shows no solution code: only the process table's
slots, the registers and each call's answer at each step, with an example
program, or the test's own.

<video controls preload="metadata" playsinline width="1920" height="1080" style="width:100%;height:auto">
  <source src="https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-fork.mp4" type="video/mp4">
  <track kind="captions" src="../week15-fork.vtt" srclang="en" label="English" default>
</video>

[Download the video](https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-fork.mp4){ download="week15-fork.mp4" } (MP4, 8 MB) · [Captions](week15-fork.vtt) (WebVTT) · [All eleven Week 15 videos](week15.md)
