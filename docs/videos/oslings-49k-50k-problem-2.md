---
hide:
  - toc
---

# OSlings Practice 49k-50k, Problem 2: File Descriptors

**OSlings Practice 49k-50k**, problem 2 of 2 · **Length:** 9:02 · **Exercise:** `50k_file_descriptors` (Week 15) · **Problems:** [49k-50k](../assignments/oslings-49k-50k.pdf) (PDF) · **Code packet:** [Code 2 and Code 2(b)](../assignments/oslings-49k-50k-code.pdf) (PDF) · **Answer key:** [Solutions](../assignments/oslings-49k-50k-solutions.pdf) (PDF)

Two parts, worked on the set's pages 3 and 4 with the code packet's Code 2 and Code 2(b): (a) what six `open` and `close` calls return, and where `write(1, "hi\n", 3)` then goes; (b) a `sys_read` that advances a copy of the offset instead of the stored one: what the first three reads return with the correct code and with this version, and what `cat` prints. The answer key's handwriting is written onto the page as each step is worked, beside the code it uses.

<video controls preload="metadata" playsinline width="1920" height="1080" style="width:100%;height:auto">
  <source src="https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/oslings-49k-50k-problem-2.mp4" type="video/mp4">
  <track kind="captions" src="../oslings-49k-50k-problem-2.vtt" srclang="en" label="English" default>
</video>

[Download the video](https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/oslings-49k-50k-problem-2.mp4){ download="oslings-49k-50k-problem-2.mp4" } (MP4, 15 MB) · [Captions](oslings-49k-50k-problem-2.vtt) (WebVTT) · [Both problems](../assignments/oslings-practice.md#49k-50k)
