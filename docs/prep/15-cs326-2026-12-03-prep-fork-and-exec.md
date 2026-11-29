# Prep: fork, wait, and exec — 51k · 52k

**Session:** Thu Dec 3, 1h45 · **Exercises:** `51k_fork_wait` · `52k_userland` · **Prep time:** ~40 min · **Lecture:** [Week 15 · fork, wait, and the User Shell](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md)

**A reading, not a lecture.** This session's lecture page was written for a Tue Dec 1 lecture, and Dec 1 became an exercise day: read [Week 15 · Essentials](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#essentials) before class. The session opens with a 15-minute talk.

## What you will build

First the kernel runs a *tree* of processes: `fork` copies the caller, `exit` parks the child as a zombie holding its status, and `wait` reaps it. Then `exec` becomes a system call and the shell leaves the kernel: `run sh` at the `rv6$` prompt drops you into `$ `, an unprivileged program that reaches the kernel only through `ecall`.

## Concepts you need

- **`fork` returns twice; what the child gets** — [Week 15 · One call, two returns](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#51k-fork), [What the child gets](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#51k-child)
- **Zombies and reaping** — [Week 15 · `exit`, the zombie, and `wait`](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#51k-zombie)
- **The scheduler finally has two processes** — [Week 15 · The scheduler finally has work](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#51k-scheduler)
- **`exec` swaps the address space; only a failure returns** — [Week 15 · Replace the program, keep the process](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#52k-exec), [`exec` does not return on success](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#52k-no-return)
- **The shell is just a program** — [Week 15 · The shell leaves the kernel](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#52k-shell) · [rv6 Architecture: Two shells](../guides/rv6-architecture.md#two-shells)
- **The process tree, and rv6's stand-in for `init`** — [Week 15 · For the exam: The process tree and `init`](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#exam-init)
- **Why fork/exec and not `spawn`** — [Week 15 · For the exam: Why `fork` and `exec` are two calls](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#exam-two-calls)

## Read before class

| What | Time |
|---|---|
| Watch the videos [One Fork, Two Paths](../videos/week15-fork.md) (6:33), then [Exit, Then Wait](../videos/week15-wait.md) (6:31) and [New Program, Same Process](../videos/week15-exec.md) (6:51). Each video's page links the explainer page it walks through | 20 min |
| [Week 15 · This week](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#this-week), then [Thursday · `51k` `fork`, `exit`, and `wait`](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#fri-51k) through [What the child gets](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#51k-child) | 5 min |
| [Week 15 · `exit`, the zombie, and `wait`](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#51k-zombie) and [The scheduler finally has work](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#51k-scheduler) | 3 min |
| [Week 15 · Thursday · `52k` `exec` as a system call](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#fri-52k), all three sections | 4 min |
| [Week 15 · For the exam](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#exam). Not needed today; on the Final | 3 min |
| [rv6 Architecture: Two shells](../guides/rv6-architecture.md#two-shells) | 1 min |

## Mental model

Redirection, `ls > out.txt`, is not a feature of `exec`; it is two ordinary calls in the window between `fork` and `exec`:

```text
pid = fork()             slot 1: sh, Running   slot 2: copy of sh, a0 = 0
child:  close(1)         fd 1 free in slot 2 only
        open("out.txt", O_CREATE|O_WRONLY|O_TRUNC)   lowest free fd -> 1
        exec("ls", argv) same pid and fds; new page table, epc, sp
        ...ls writes fd 1, never knowing; exit(0) -> Zombie
parent: wait(&status)    yields until slot 2 is a Zombie, then reaps it
```

`fork` copies the descriptor table and `exec` never touches it; that is the case against a single `spawn`.

## Check yourself

1. Two processes return from the same `fork` with identical memory. How does each know which it is? <details><summary>Answer</summary>Only the return register differs: the child's saved `a0` is 0, the parent's is the child's pid, and zero is never a valid pid.</details>

## What "done" looks like

`oslings run` is green, then `oslings submit` before you leave. Not green? Submit anyway — the tests that pass earn their share — then finish it at a make-up session (office hours, on the class network) for three quarters, or anywhere else for half, and submit again.

## If you finish early

Work [Week 15 · Problem 1: Predict the output](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#problem-1), [Problem 2: A child it never forked](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#problem-2) and [Problem 3: Redirect in the window](../lectures/15-cs326-2026-12-01-fork-wait-and-the-user-shell.md#problem-3) on paper, then read xv6 book chapter 1 and the `sleep`/`wakeup` section of chapter 7, which rv6's polling `wait` omits. Then start Friday's prep page, [Prep: Ship Your Commands](15-cs326-2026-12-04-prep-fork-userland-and-ship.md).
