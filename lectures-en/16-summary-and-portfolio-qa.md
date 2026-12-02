# Lecture 16 — Summary of the Course: Answering the Questions from Your Portfolios

> **Question for today** — How did what we learned in sixteen sessions join up into a single thread? And how should we face what we still do not understand?

*Figure labels are in Japanese; the captions here translate them.*

## Learning goals

- Explain the sixteen "questions for today" and their answers as a single thread running from the definition of computation to AI
- Name the ideas that recurred throughout the course, and draw examples of each from several sessions
- Answer, with what you now know, the "things I did not understand" you wrote in your portfolio
- When meeting a new technology, ask which layer it is on, which problem it addresses, and how it works around it

## Time allocation

| Minutes | Content |
| --- | --- |
| 0–5 | How this session runs |
| 5–20 | 16.1 Drawing the single thread again |
| 20–35 | 16.2 The ideas that kept recurring |
| 35–75 | **16.3 Answering the questions from your portfolios** (40 minutes) |
| 75–85 | 16.4 When you meet a new technology |
| 85–90 | The last exercises and portfolio |

### How this session runs

In every portfolio you were asked to write two things (Lecture 1).

1. Answer today's question in your own words
2. **What you did not understand**

The first half of this session deals with 1, the second half with 2. In 16.3 we
answer questions selected from the "things I did not understand" written in the
portfolios for Lectures 1 to 15. **Nearly half the time of the final session is
given over to this.**

---

## 16.1 Drawing the single thread again

### Sixteen questions, and their answers

| № | Question for today | The answer in a sentence |
| ---: | --- | --- |
| 1 | What does it mean to say something "can be computed"? | That it can be written as a procedure for a Turing machine. There are problems that cannot be written (the halting problem) |
| 2 | What do we gain by representing information in binary? What does "fast" mean? | Two states are physically easy to make and hard to corrupt. Speed is measured by how the work grows as the input grows (big-O) |
| 3 | How do we build a mathematical model out of electricity? | Make logic gates from switches (transistors), and combine them to make arithmetic and memory |
| 4 | Why does a string of characters become the action of a machine? | Translation (compilers) and interpretation (interpreters) take us down the staircase of abstraction |
| 5 | Why is speed decided by "waiting for memory"? | Arithmetic got faster but memory did not keep up. Locality and caches close the gap |
| 6 | How is data that does not vanish actually laid down? | On top of slow devices that fail, mappings and redundancy create the appearance of something fast that does not fail |
| 7 | Why can dozens of programs use one computer? | The OS shares out time and memory, and shows each program the illusion of "a computer of its own" |
| 8 | How do we come to terms with devices a million times slower? | Interrupts and DMA mean we do not wait. Beyond that, the computer itself is virtualised |
| 9 | Why do computers all over the world form a single net? | Packet switching and layering. IP, a common layer, binds different networks together |
| 10 | How do we exchange anything reliably and safely with a party of whom we know only the name? | DNS looks up the name, TCP builds reliability at the endpoints, TLS guarantees the party and the content |
| 11 | How do we accumulate data without breaking it and without contradiction? | Normalisation cuts off the sources of contradiction; transactions leave no half-finished state |
| 12 | How do we trust a party whose face we cannot see? | Mathematics (cryptography and signatures), the chain of trust (certificates), and the distinction between authentication and authorisation |
| 13 | What kind of computation is "learning"? | Optimisation that moves the parameters in the direction that reduces the loss. The content of the computation is matrix multiplication |
| 14 | Why can a computation that "guesses the next token" handle language? | Pushed to extreme scale, it acquires context and structure in order to predict. But it does not guarantee correctness |
| 15 | What changes when AI "acts"? | A checkpoint (the host) for calling tools appears. Errors accumulate, and the danger arises of data turning into instructions |
| 16 | How did the sixteen sessions join up? | **Answered in this session** |

**The "answers in a sentence" given here are the lecturer's answers.** Compare them
with the answers you wrote in your own portfolio. They may differ. Think about which
explains better.

### A map of the whole

> **[Figure 16-1] A map of all sixteen sessions**
> A diagram of layers stacked vertically. From the bottom: "principles of computation
> (1, 2)", "circuits and the processor (3)", "programs and their implementations (4)",
> "memory and storage (5, 6)", "OS, I/O, virtualisation (7, 8)", "networking (9, 10)",
> "data and security (11, 12)", "machine learning, LLMs, agents (13–15)". From the
> topmost AI layer, thin arrows run down to the layers below, showing the parts AI
> depends on, such as "GPUs (5)", "low-precision arithmetic (2)", "data centres (8)",
> "vector search (11)", "prompt injection (12)". At the left edge, a tall vertical band
> labelled "the bounds of computability (Lecture 1)" shows that every layer lies inside
> it.

![Figure 16-1 A map of all sixteen sessions](../figures/fig-16-01.svg)

**AI sits on the very top.** As we saw in Lectures 13 to 15, the computation of AI
lies inside the bounds of the Turing machine, and runs on top of semiconductors
(Lecture 3), parallelism and memory (Lecture 5), storage (Lecture 6), the cloud
(Lecture 8), networking (Lectures 9 and 10) and databases (Lecture 11). And its
weaknesses inherit the problem of "the boundary between data and code" seen in
Lecture 12.

**The newer the technology, the more it depends on every layer below.** Look only at
the upper layers without knowing the lower ones, and you cannot tell why something is
slow, why it is expensive, or why it is dangerous.

---

## 16.2 The ideas that kept recurring

Over these sixteen sessions, the same ideas appeared again and again in different
guises. We gather them into seven.

> **[Figure 16-2] A table of ideas against sessions**
> A grid with the seven ideas down the side and Lectures 1 to 15 across the top. The
> cells for the sessions where each idea appeared centrally are shaded dark, and those
> for related sessions light. For example: "the boundary between data and code" is
> dark for Lectures 3, 4, 12 and 15 and light for Lecture 14; "locality and caching"
> is dark for Lecture 5 and light for Lectures 6, 10, 11 and 14. At the right end, the
> number of shaded cells in each row is written small.

![Figure 16-2 A table of ideas against sessions](../figures/fig-16-02.svg)

**(1) Abstraction and layering**

Gates → CPU, machine code → high-level language, physical layer → application layer,
blocks → files, matrix multiplication → LLM → agent. **Each layer can do its work
without knowing the details of the one below.** This is what makes computers
manageable by human beings.

**(2) Interpose a mapping and show an illusion**

Virtual memory, an SSD's logical-to-physical translation, file systems, DNS, NAT,
virtualisation. **Merely by interposing one table, a world convenient to the layer
above can be created.**

**(3) Locality and hierarchical caching**

The CPU cache, paging, DNS caching, CDNs, a database's buffers, and an LLM's KV
cache. **Put what is used often close by** — the same solution, used at every scale.

**(4) Put the cleverness at the endpoints, and stop things at checkpoints**

TCP's reliability and congestion control were built at the endpoints. Keep the net
simple and the cleverness at the edge. The OS checks permissions at the checkpoint
of the system call, and an agent's host obtains approval at the checkpoint of the
tool call. **Deciding where to judge and where to stop is what design is.**

**(5) The boundary between data and code**

The power and the peril that the von Neumann architecture brought. It is at once the
implemented form of the universal Turing machine and the root of buffer overflow,
SQL injection, XSS — and prompt injection.

**(6) Know the limits and work around them**

The halting problem, NP-completeness, Amdahl's law, the CAP theorem, hallucination.
**Knowing a limit in principle is not the same as giving up.** Approximate, narrow the
target, put a human in — you learn the limits in order to choose the right way
around them.

**(7) Scale changes quality**

The factor of a thousand from Moore's law, the internet as "a network of networks",
the 6ND of training compute, scaling laws, the doubling of the length of work that
can be delegated. **When quantities change by orders of magnitude, the kinds of thing
that can be done change.** At the same time there are **problems that appear because
of scale**, such as the accumulation of errors, electricity, and the O(n²) wall. That
is why the ability to estimate orders of magnitude is needed — and why every session
has included "a problem where you work out a number by hand".

---

## 16.3 Answering the questions from your portfolios

### How the questions were chosen

The lecturer read all the "things I did not understand" in the portfolios for
Lectures 1 to 15 and chose by the following procedure.

1. **Anonymise.** Remove names and any wording that identifies an individual
2. **Bundle similar questions.** Questions with the same root are merged into one,
   even if phrased differently
3. **Select.** Priority goes to questions many people wrote, questions that bear on
   the course as a whole, and questions whose answers deepen the understanding of
   other sessions
4. **Return them to their sessions.** Each is tagged with the session and topic it
   concerns, and the answer goes back there

Questions not selected are answered individually through Moodle. (The details of the
procedure and the preparation up to the day are in
[docs/portfolio-qa.md](../docs/portfolio-qa.md) (in Japanese).)

### This year's questions

> **[Insert on the day]** Put here the questions selected from this year's
> portfolios. Three to five minutes per question. Use the same format as the
> "frequently asked questions" below.
>
> - **Q.** A summary of the question (keeping the student's own words as far as
>   possible)
> - **Related session**: Lecture N, N.N
> - **A.** The answer. Always show which of the course's ideas (the seven of 16.2)
>   explains it

### Frequently asked questions, and their answers

The following are questions likely to appear in portfolios given the content of this
course, prepared in advance. Those that overlap with this year's questions are dealt
with together with them.

#### Principles (Lectures 1–4)

**Q. Once quantum computers are built, will today's computers no longer be needed?**
(Lecture 1, 1.3; Lecture 2, 2.4; Lecture 12, 12.2)

**A.** No. There are two reasons. First, quantum computers **do not change the range
of problems that can be computed** (Lecture 1). The halting problem cannot be solved.
Second, quantum computers are faster only for **particular kinds of problem**
(factorisation, simulating quantum systems and so on), and are not thought able to
solve NP-complete problems in polynomial time (BQP in Lecture 2). For most work —
writing mail, browsing the web, using a spreadsheet — today's computers are better
suited. The realistic picture is that, like the GPU, they will be combined with
today's computers as **dedicated devices to which particular computations are
entrusted**. The effect on public-key cryptography, however, is real, and that is why
migration has begun (Lecture 12).
→ Idea (6), know the limits and work around them

**Q. If the halting problem cannot be solved, why do programs mostly work properly?**
(Lecture 1, 1.3; Lecture 4, 4.5)

**A.** What the halting problem says is that "there is no method of deciding that
**works for every program**", not that "it cannot be known whether **an individual**
program halts". Many programs have simple forms for which a human can show that they
halt. On top of that, three ways around the problem — testing (approximate), types
(narrow the target) and review (put a human in) — are layered to bring "mostly works"
closer to "can be trusted enough" (Lecture 4).
→ Idea (6)

**Q. Why is it still binary? Decimal is easier for humans to understand.**
(Lecture 2, 2.1; Lecture 3, 3.1)

**A.** What is easy for a computer is **distinguishing electrical states without
error**. With two states (high/low), slight fluctuations of voltage from noise are
unlikely to cause one to be mistaken for the other, and a single switch can make them
(Lecture 3). A circuit distinguishing ten levels of voltage is hard both to build and
to maintain. It only needs converting to decimal when shown to a human — this too is
(1), abstraction and layering. (Note that an SSD gains capacity by writing several
levels of voltage into one cell. In exchange, read errors increase and error
correction is needed. Lecture 6.)

#### Hardware (Lectures 3, 5, 6)

**Q. Why has CPU clock frequency stopped at around 5 GHz?**
(Lecture 3, 3.4; Lecture 5, 5.4)

**A.** Because raising the frequency sharply increases power consumption and heat.
In the past, making transistors smaller allowed them to be made faster while keeping
power density constant (Dennard scaling), but that stopped holding in the mid-2000s.
Since then, performance has been gained **not by frequency but by parallelism**
(multicore, SIMD, GPUs) and **dedicated circuits** (Lecture 5). The computers for
deep learning seen in Lecture 13 are where this trend has led.
→ Idea (7), scale changes quality

**Q. I heard SSDs have a limited lifespan. Will HDDs disappear?**
(Lecture 6, 6.2)

**A.** Flash memory cells deteriorate a little with every rewrite. That is why wear
levelling spreads the writes and a mapping (logical → physical) hides it. HDDs have
almost vanished from personal computers, but they are still cheaper **per unit of
capacity**, and remain in the high-capacity tiers of data centres (as of 2026). They
are the bottom rung of the idea, from the memory hierarchy (Lecture 5), of combining
"fast and expensive" with "slow and cheap".
→ Ideas (2) and (3)

#### Software and the OS (Lectures 4, 7, 8)

**Q. Why does an OS update need a restart?**
(Lecture 7, 7.1)

**A.** Because the running kernel, and libraries loaded and in use by many processes,
are **hard to swap out while they are running**. Rewriting code in use could leave
work in progress in an inconsistent state (the same problem as the "half-finished
state" seen with transactions in Lecture 11). A restart brings everything up again
from the beginning with the new version. There are techniques for swapping without
a restart, but the range where they can be applied is limited.

**Q. Virtual machines or containers — which should I use, in the end?**
(Lecture 8, 8.3)

**A.** It depends on what may be shared. A virtual machine **emulates the hardware
and separates whole OSes**. Its isolation is strong, but it is heavy. A container
**shares the kernel and separates only how processes see things**. It is light, but a
kernel vulnerability reaches every container. In real clouds, **containers are often
run inside virtual machines**: a strong boundary (between you and other users) and a
light one (between your own applications) are layered. The sandboxes for agents in
Lecture 15 face the same choice.
→ Idea (2), interpose a mapping and show an illusion

#### Networking, data and security (Lectures 9–12)

**Q. Why is the migration to IPv6 so slow?**
(Lecture 9, 9.5)

**A.** Because **NAT eased the pain of address exhaustion**. People who are not in
difficulty do not pay the cost of migration. Moreover, IPv6 is not compatible with
IPv4, so both must keep running until everyone has moved. It is not a question of
technical merit but of **who pays the cost of migration**. Even so, use of IPv6 has
advanced a great deal in mobile networks and large services (as of 2026). Migration
to post-quantum cryptography (Lecture 12) will proceed in the same pattern.

**Q. If the browser shows a padlock, is the site safe?**
(Lecture 10, 10.3; Lecture 12, 12.3)

**A.** All the padlock guarantees is that **the party you are communicating with is
the holder of that domain name** and that **the communication is not being
eavesdropped on or altered**. It **does not guarantee whether the holder of the
domain is honest**. A phishing site can correctly obtain a certificate for its own
domain. So look not at "is there a padlock?" but at "**is this really the domain I
meant to visit?**". Passkeys (Lecture 12) are a mechanism that entrusts this check to
the device rather than the human.
→ Idea (4)

**Q. Will passwords eventually disappear?**
(Lecture 12, 12.4)

**A.** They will decline, but not disappear soon. By "not sending the secret" and
"being bound to the domain", passkeys solve in principle the two great weaknesses of
passwords (reuse and phishing). As of 2026, the major services and OSes support them.
But there are still many situations where passwords remain: recovery when a device is
lost, old systems, shared devices. As with IPv6, migration takes time.

#### AI (Lectures 13–15)

**Q. Does an LLM "understand" language?**
(Lecture 14, 14.5)

**A.** As stated in Lecture 14, **the content of the computation is known** (matrix
multiplication and selection from a probability distribution). It lies inside the
bounds of Lecture 1. On the other hand, **what is represented inside** is not well
understood even by the people who built it. Since the answer changes with the
definition of "understand", this course recommended replacing the question: **in what
situations, and how far, may it be trusted?** That can be verified.
→ Idea (6)

**Q. If AI writes code for us, is there any point in learning programming or the
principles of computers?**
(Lecture 1, 1.0; Lecture 4, 4.5; Lecture 15, 15.3)

**A.** There is. If anything, there is more. There are three reasons.

1. **It is a human who judges whether AI output may be trusted.** As the halting
   problem says, there is no method of deciding correctness that works for every
   program (Lecture 1). Code written by AI must also be checked by testing, types and
   review (Lecture 4)
2. **It is a human who designs what to ask of AI and where to stop it.**
   Permissions, checkpoints for approval, sandboxes — the countermeasures of Lecture
   15 cannot be designed without knowledge of OSes, virtualisation and security
3. **The causes of slow, expensive and dangerous lie in the lower layers.** When code
   written by AI is slow, it is a human who knows the principles who can tell whether
   the cause is waiting for memory (Lecture 5), communication (Lecture 10) or
   computational complexity (Lecture 2)

In Lecture 1 we said this course chases "the part that does not change". AI tools
turn over in a few months, but **the principles for evaluating the tools do not turn
over**.

**Q. Why does AI use so much electricity?**
(Lecture 13, 13.4; Lecture 14, 14.4)

**A.** Because the amount of computation is orders of magnitude larger. In the 6ND
estimate of Lecture 13, training a 7-billion-parameter model took several days on
1,000 GPUs. Frontier models are several orders of magnitude above that, and inference
is repeated every time, as many times as there are users. Since Dennard scaling has
ended (Lecture 3), increasing computation increases power directly. Low-precision
arithmetic, quantisation and dedicated circuits are all measures to **reduce the
power per computation**.
→ Idea (7)

---

## 16.4 When you meet a new technology

### Four questions

New technologies will keep appearing after this course ends. When you meet a
technology whose name and figures you do not know, ask the following four questions.

| Question | Example: applied to MCP (Lecture 15) |
| --- | --- |
| **1. Which layer is it about?** | Between AI applications and tools. The same position as the driver between the OS and devices |
| **2. What problem does it work around, and how?** | It turns the effort of N × M connections into N + M with a common interface |
| **3. What does it trust, and where does it stop things?** | It trusts the servers. What stops things is the host's approval |
| **4. What happens when the scale changes?** | Anyone can build a server → untrusted servers creep in (supply chain) |

**If you can answer these four, you can "read" an explanation of that technology.**
If you cannot, you know where to look.

### What changes, and what does not

CPU model numbers, the figures attached to communication standards and the names of
AI models all turn over in a few years. Much of what is written in Lectures 13 to 15
will be out of date next year.

But Turing's definition of 1936 has not changed. Neither has the thinking behind the
memory hierarchy, nor the philosophy of layering, nor the peril of the boundary
between data and code, nor the stance of knowing a limit in principle and working
around it.

**When you meet a new technology, being able to see through to which layer it is on,
which problem it addresses, and by what way around it solves it.** That is what I
hope you take from these sixteen sessions.

---

## Exercises

> **Submission**: through Moodle. For **essay questions**, write out your reasoning
> and working. For **numerical and cloze questions**, enter only the answer (no
> working needed).

**16-1.** (Summative) Of the topics covered in this course, choose two from different
sessions and discuss one idea they use in common. You may choose from the seven of
16.2, or give it a name of your own.

**16-2.** Consider a CPU with a clock frequency of 3 GHz. (a) How many nanoseconds is
one clock? (b) If one access to DRAM takes 100 nanoseconds, how many clocks is that?
(c) How many clocks is one round trip of communication with an overseas server that
takes 100 milliseconds?

**16-3.** Using the results of 16-2, explain the problem common to Lecture 5 (waiting
for memory), Lecture 8 (waiting for I/O) and Lecture 14 (decode is bound by memory
bandwidth). Also state how each session worked around that problem.

**16-4.** Choose one technology not covered in this course that you have recently seen
or heard of in the news or outside class. Explain that technology by answering the
four questions of 16.4. If there is a question you cannot answer, write what you
would need to look up to answer it.

**16-5.** (Reflection) Choose one of the "things I did not understand" that you wrote
in your portfolios for Lectures 1 to 15, and answer it with what you now know. If you
cannot answer it fully, write how far you understand and what remains.

---

## Summary

- Line up the sixteen "questions for today" and a single thread runs from the
  definition of computation to AI. AI sits on the very top, and depends on every layer
  below
- Seven ideas recurred: abstraction and layering; mappings; locality and caching;
  endpoints and checkpoints; the boundary between data and code; knowing the limits
  and working around them; scale changes quality
- Most of the "things I did not understand" in the portfolios can be explained by one
  of these seven
- Of a new technology, ask four questions: which layer is it on, what does it work
  around and how, what does it trust and where does it stop things, and what changes
  with scale
- Tools turn over, but the principles for evaluating tools do not

**The last portfolio**: in addition to the usual two points (your answer to today's
question, and what you did not understand), **answer once more, in your own words as
you are now, the question of Lecture 1: "What does it mean to say something 'can be
computed'?"** Set it beside the answer you wrote in Lecture 1, and see what has
changed.
