---
hide:
  - toc
---

# OSlings Practice 51k-52k, Problem 1: fork, exit and wait

**OSlings Practice 51k-52k**, problem 1 of 2 · **Length:** 7:41 · **Exercise:** `51k_fork_wait` (Week 15) · **Problems:** [51k-52k](../assignments/oslings-51k-52k.pdf) (PDF) · **Code packet:** [Code 1 and Code 1(b)](../assignments/oslings-51k-52k-code.pdf) (PDF) · **Answer key:** [Solutions](../assignments/oslings-51k-52k-solutions.pdf) (PDF)

Two parts, worked on the set's pages 1 and 2 with the code packet's Code 1 and Code 1(b): (a) what `fork` returns in the parent and in the child, which line makes them differ, and why the child continues right after `fork`; (b) the events from the parent's `wait` until it returns, why "parent" prints first, and what `wait` does when the line `(*child).parent = parent;` is missing. The answer key's handwriting is written onto the page as each step is worked, beside the code it uses.

<video controls preload="metadata" playsinline width="1920" height="1080" style="width:100%;height:auto">
  <source src="https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/oslings-51k-52k-problem-1.mp4" type="video/mp4">
  <track kind="captions" src="../oslings-51k-52k-problem-1.vtt" srclang="en" label="English" default>
</video>

[Download the video](https://cs326-f26.cs.usfca.edu/USF-CS326-F26-media/videos/oslings-51k-52k-problem-1.mp4){ download="oslings-51k-52k-problem-1.mp4" } (MP4, 14 MB) · [Captions](oslings-51k-52k-problem-1.vtt) (WebVTT) · [Both problems](../assignments/oslings-practice.md#51k-52k)
