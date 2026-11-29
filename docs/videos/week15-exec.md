---
hide:
  - toc
---

# New Program, Same Process

**Exercise:** `52k_userland` · **Thu Dec 3** · **Length:** 6:51 · **Lecture:** [Week 15 · Replace the program, keep the process](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#52k-exec) · **Explainer:** [New Program, Same Process](https://claude.ai/artifact/Ag7YkojbjxoChZo8SP5QiX)

A narrated walk through the explainer, for before Thursday's session (Dec 3),
to go with the Week 15 reading
[fork, wait, and the User Shell](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md):
`exec` keeps the process and gives it a new program,
and `sh` runs every command by forking, letting the child `exec`, and waiting.
The video reads one process part by part, its slot and the pages it points at,
then steps through one line the lab typed at `sh`'s `$` prompt under
`cargo run`: `sh`'s `fork`, the child's `exec` call and the new program's
first instruction, with every part of the child drawn at the call and after
it. A mistyped name follows, with what the child does once its `exec` comes
back, in `sh`'s given code and in the typed session. Then kernel A, a broken
kernel, by its recorded consoles and the line the test prints for it. The
video ends on what you write and the test's checks. It shows no solution
code: only the process's parts, its registers and each call's answer at each
step, with example words and pages, or the test's own.

<video controls preload="metadata" playsinline width="1920" height="1080" style="width:100%;height:auto">
  <source src="https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-exec.mp4" type="video/mp4">
  <track kind="captions" src="../week15-exec.vtt" srclang="en" label="English" default>
</video>

[Download the video](https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-exec.mp4){ download="week15-exec.mp4" } (MP4, 9 MB) · [Captions](week15-exec.vtt) (WebVTT) · [All eleven Week 15 videos](week15.md)
