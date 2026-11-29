---
hide:
  - toc
---

# Four Registers Start It

**Exercise:** `49k_exec` · **Thu Dec 3** · **Length:** 7:00 · **Lecture:** [Week 15 · Starting it, and failing cleanly](../lectures/15-cs326-2026-11-24-exec-and-file-descriptors.md#49k-start) · **Explainer:** [Four Registers Start It](https://claude.ai/artifact/GxrSkCV5ddu56RuJchdfwC)

A narrated walk through the explainer, for after the Nov 24 lecture and before
Thursday's session (Dec 3): a new program has nothing to resume, so it starts
from its trapframe; `exec` leaves values there, and the given return path loads
every register from it and drops into user mode. The video reads an example
program's address space, top to bottom, then steps through one command that
the lab typed and traced on the real kernel, from the moment `exec` claims a
process to the program's first instruction, watching the page tables, the
trapframe's slots, the control registers and the mode at each step. Two broken
cases follow, the skeleton as you receive it and kernel A, each with what was
typed into `cargo run` and what it printed; then four kernels given one more
typed line, and two of them that pass the test and are wrong. The video ends
on what you write and the test's checks, with the lines it printed in real
runs. It shows no solution code: only the address space, the trapframe's slots
and the registers at each step, with example addresses.

<video controls preload="metadata" playsinline width="1920" height="1080" style="width:100%;height:auto">
  <source src="https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-start.mp4" type="video/mp4">
  <track kind="captions" src="../week15-start.vtt" srclang="en" label="English" default>
</video>

[Download the video](https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-start.mp4){ download="week15-start.mp4" } (MP4, 9 MB) · [Captions](week15-start.vtt) (WebVTT) · [All eleven Week 15 videos](week15.md)
