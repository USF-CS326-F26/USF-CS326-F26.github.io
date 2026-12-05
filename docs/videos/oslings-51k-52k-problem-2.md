---
hide:
  - toc
---

# OSlings Practice 51k-52k, Problem 2: exec and a Shell in User Mode

**OSlings Practice 51k-52k**, problem 2 of 2 · **Length:** 7:53 · **Exercise:** `52k_userland` (Week 15) · **Problems:** [51k-52k](../assignments/oslings-51k-52k.pdf) (PDF) · **Code packet:** [Code 2 and Code 2(b)](../assignments/oslings-51k-52k-code.pdf) (PDF) · **Answer key:** [Solutions](../assignments/oslings-51k-52k-solutions.pdf) (PDF)

Two parts, worked on the set's pages 3 and 4 with the code packet's Code 2 and Code 2(b): (a) what `exec_into` replaces and what stays the same, and why a successful `exec` never returns; (b) why the shell forks first and calls `exec` in the child, and what the user sees after typing `nosuchprog`. The answer key's handwriting is written onto the page as each step is worked, beside the code it uses.

<video controls preload="metadata" playsinline width="1920" height="1080" style="width:100%;height:auto">
  <source src="https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/oslings-51k-52k-problem-2.mp4" type="video/mp4">
  <track kind="captions" src="../oslings-51k-52k-problem-2.vtt" srclang="en" label="English" default>
</video>

[Download the video](https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/oslings-51k-52k-problem-2.mp4){ download="oslings-51k-52k-problem-2.mp4" } (MP4, 15 MB) · [Captions](oslings-51k-52k-problem-2.vtt) (WebVTT) · [Both problems](../assignments/oslings-practice.md#51k-52k)
