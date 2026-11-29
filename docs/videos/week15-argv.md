---
hide:
  - toc
---

# Strings Above, Pointers Below

**Exercise:** `49k_exec` · **Thu Dec 3** · **Length:** 6:18 · **Lecture:** [Week 15 · argc and argv, on the new stack](../lectures/15-cs326-2026-11-24-exec-and-file-descriptors.md#49k-argv) · **Explainer:** [Strings Above, Pointers Below](https://claude.ai/artifact/9wu81QpguTtcoYAA5GuACC)

A narrated walk through the explainer, for after the Nov 24 lecture and before
Thursday's session (Dec 3): `exec` copies the command line onto the new
program's stack from the top down, each string below the last, then an array
of pointers to them, and the program finds its arguments through that array.
The video reads the two kinds of data that end up on the stack page, then
steps through the given `push_argv` on an example command typed under
`cargo run`, one string at a time and then the array, with the stack page as
the lab read it back, byte for byte. One entry follows, with the two addresses
of the string it leads to, and the given code's limits. The video ends on what
you write and what the test checks. It shows no solution code: `push_argv` is
given, and the video shows only the stack page's bytes and the array's entries
at each step, with example words, or the test's own.

<video controls preload="metadata" playsinline width="1920" height="1080" style="width:100%;height:auto">
  <source src="https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-argv.mp4" type="video/mp4">
  <track kind="captions" src="../week15-argv.vtt" srclang="en" label="English" default>
</video>

[Download the video](https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-argv.mp4){ download="week15-argv.mp4" } (MP4, 8 MB) · [Captions](week15-argv.vtt) (WebVTT) · [All eleven Week 15 videos](week15.md)
