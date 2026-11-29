---
hide:
  - toc
---

# The Offset Remembers

**Exercise:** `50k_file_descriptors` · **Thu Dec 3** · **Length:** 6:38 · **Lecture:** [Week 15 · The offset makes a descriptor stateful](../lectures/15-cs326-2026-11-24-exec-and-file-descriptors.md#50k-offset) · **Explainer:** [The Offset Remembers](https://claude.ai/artifact/EFC9tRmj3c5EazoUMoQN8z)

A narrated walk through the explainer, for after the Nov 24 lecture and before
Thursday's session (Dec 3): the place a descriptor has reached in its file is
kept in its entry in the process's file table, and each `read` starts there.
The video reads where that place is kept, then steps through the given `cat`
reading an example file under `cargo run`, one system call at a time, watching
each call's answer, the entry's offset and `cat`'s buffer. Two opens of the
same file follow, read in turn. A broken case follows, a kernel whose `read`
answers the wrong count, with what was typed into `cargo run` and what it
printed. The video ends on what you write, the test's own programs, and how a
failure reads. It shows no solution code: only the table entry, each call's
answer, the offset and the buffer at each step, with an example file, or the
test's own.

<video controls preload="metadata" playsinline width="1920" height="1080" style="width:100%;height:auto">
  <source src="https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-offset.mp4" type="video/mp4">
  <track kind="captions" src="../week15-offset.vtt" srclang="en" label="English" default>
</video>

[Download the video](https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-offset.mp4){ download="week15-offset.mp4" } (MP4, 8 MB) · [Captions](week15-offset.vtt) (WebVTT) · [All eleven Week 15 videos](week15.md)
