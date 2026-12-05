---
hide:
  - toc
---

# OSlings Practice 49k-50k, Problem 1: exec

**OSlings Practice 49k-50k**, problem 1 of 2 · **Length:** 8:35 · **Exercise:** `49k_exec` (Week 15) · **Problems:** [49k-50k](../assignments/oslings-49k-50k.pdf) (PDF) · **Code packet:** [Code 1 and Code 1(a)](../assignments/oslings-49k-50k-code.pdf) (PDF) · **Answer key:** [Solutions](../assignments/oslings-49k-50k-solutions.pdf) (PDF)

Two parts, worked on the set's pages 1 and 2 with the code packet's Code 1 and Code 1(a): (a) for `exec("echo", &["hi", "x"])`, where `push_argv` places each string and then the `argv` array on the new stack, and the trapframe's `epc`, `sp`, `a0` and `a1` when the program starts; (b) what has not happened yet when `push_argv` runs before `map_user_stack`, and whether `echo` runs. The answer key's handwriting is written onto the page as each step is worked, beside the code it uses.

<video controls preload="metadata" playsinline width="1920" height="1080" style="width:100%;height:auto">
  <source src="https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/oslings-49k-50k-problem-1.mp4" type="video/mp4">
  <track kind="captions" src="../oslings-49k-50k-problem-1.vtt" srclang="en" label="English" default>
</video>

[Download the video](https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/oslings-49k-50k-problem-1.mp4){ download="oslings-49k-50k-problem-1.mp4" } (MP4, 17 MB) · [Captions](oslings-49k-50k-problem-1.vtt) (WebVTT) · [Both problems](../assignments/oslings-practice.md#49k-50k)
