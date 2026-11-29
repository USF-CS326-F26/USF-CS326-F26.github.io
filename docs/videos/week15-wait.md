---
hide:
  - toc
---

# Exit, Then Wait

**Exercise:** `51k_fork_wait` · **Thu Dec 3** · **Length:** 6:31 · **Lecture:** [Week 15 · `exit`, the zombie, and `wait`](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#51k-zombie) · **Explainer:** [Exit, Then Wait](https://claude.ai/artifact/27hUGfhqXxLzZNR4e4eBV4)

A narrated walk through the explainer, for before Thursday's session (Dec 3),
to go with the Week 15 reading
[fork, wait, and the User Shell](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md):
`exit` makes a process a Zombie, which never runs
again, and its slot keeps its pid, its status and its pages until its parent's
`wait` collects them. The video reads a slot's four states and what moves a
slot from one to the next, then steps through the example program from One
Fork, Two Paths, one call at a time, a parent that waits twice and a child
that exits, with the process table, both status words and every answer at
each step. The three outcomes of `wait` follow, with the given code that made
them; then kernel A, a broken kernel whose child names no parent, with
its states and the line the test prints for it. The video ends on what you
write, the test's own programs, and how to read a failure. It shows no
solution code: only the process table's slots, the status words and each
call's answer at each step, with an example program, or the test's own.

<video controls preload="metadata" playsinline width="1920" height="1080" style="width:100%;height:auto">
  <source src="https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-wait.mp4" type="video/mp4">
  <track kind="captions" src="../week15-wait.vtt" srclang="en" label="English" default>
</video>

[Download the video](https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-wait.mp4){ download="week15-wait.mp4" } (MP4, 8 MB) · [Captions](week15-wait.vtt) (WebVTT) · [All eleven Week 15 videos](week15.md)
