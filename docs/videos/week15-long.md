---
hide:
  - toc
---

# From Keypress to Exit

**Exercise:** `53k_ship_your_commands` (one command, end to end) · **Fri Dec 4** · **Length:** 6:45 · **Lecture:** [Week 15 · Friday · `53k` Ship your commands](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#fri-53k) · **Explainer:** [From Keypress to Exit](https://claude.ai/artifact/4UU9Q2pVQT7CVysiv3Bzre)

A narrated walk through the explainer, for before Friday's session (Dec 4),
to go with the Week 15 reading
[fork, wait, and the User Shell](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md):
the Enter key that ends a command at `$` reaches the
kernel as an interrupt from a device, and from there the CPU moves between the
kernel and two user programs many times before the next prompt; at each
crossing a register, a CSR or a table decides where it goes next. The video
reads the three lanes the page draws, the devices, the kernel in supervisor
mode and the programs in user mode, then steps through one command typed at
`sh`'s `$` prompt in a recorded `cargo run` session on `53k`'s reference
kernel, crossing by crossing, from its Enter key to the next prompt. The same
command typed at `rv6$`, the kernel's own prompt, follows, then the two
consoles side by side. The video ends on the line the `53k` test prints for
that command in its own world: there is nothing new to write. It shows no
solution code: only the mode, the registers, the tables and each call's
answer at each crossing, with an example file, or the test's own.

<video controls preload="metadata" playsinline width="1920" height="1080" style="width:100%;height:auto">
  <source src="https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-long.mp4" type="video/mp4">
  <track kind="captions" src="../week15-long.vtt" srclang="en" label="English" default>
</video>

[Download the video](https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-long.mp4){ download="week15-long.mp4" } (MP4, 10 MB) · [Captions](week15-long.vtt) (WebVTT) · [All eleven Week 15 videos](week15.md)
