---
hide:
  - toc
---

# A Slot in Your Table

**Exercise:** `50k_file_descriptors` · **Thu Dec 3** · **Length:** 6:25 · **Lecture:** [Week 15 · The per-process file table](../lectures/15-cs326-2026-11-24-exec-and-file-descriptors.md#50k-table) · **Explainer:** [A Slot in Your Table](https://claude.ai/artifact/3Qswjn3NsUhD2T1hhGnMhP)

A narrated walk through the explainer, for after the Nov 24 lecture and before
Thursday's session (Dec 3): a descriptor is an index into this process's file
table; `open` fills a slot with what it opened and hands back the slot's
number, and `close` empties it. The video reads the table as a process starts
and the five fields of one entry, then steps through an example program's
opens and closes on the reference kernel, one call at a time: the call's
number and arguments, the entry the given `sys_open` builds, the answer, and
what each slot holds after it. The flags follow, each word taken apart into
its bits. Two broken cases follow, the skeleton and kernel A, which fail
differently and make the test print the same lines; then kernel B, which the
test passes though it is wrong. The video ends on what you write, the test's
three steps, and how to read a failure. It shows no solution code: only the
table's slots, each call's answer and the flags' bits at each step, with
example names, or the test's own.

<video controls preload="metadata" playsinline width="1920" height="1080" style="width:100%;height:auto">
  <source src="https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-fds.mp4" type="video/mp4">
  <track kind="captions" src="../week15-fds.vtt" srclang="en" label="English" default>
</video>

[Download the video](https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/week15-fds.mp4){ download="week15-fds.mp4" } (MP4, 10 MB) · [Captions](week15-fds.vtt) (WebVTT) · [All eleven Week 15 videos](week15.md)
