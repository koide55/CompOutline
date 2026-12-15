# Lecture 14 — Large Language Models

> **Question for today** — Why does a computation that only "guesses the next token" appear able to handle language? And where does it go wrong?

*Figure labels are in Japanese; the captions here translate them.*

## Learning goals

- Explain how, through tokens and embeddings, language is handled as sequences of numbers
- Explain what the self-attention of a transformer computes, and estimate its cost as a function of context length
- Explain the training process of an LLM in stages, and state what a reasoning model learns
- Explain how text is generated one token at a time, and why the same question can receive different answers
- Explain that the speed of generation is decided by memory bandwidth, and estimate the upper limit on tokens per second
- Explain from first principles why hallucination occurs, and state what RAG compensates for

## Time allocation

| Minutes | Content |
| --- | --- |
| 0–5 | Review of last time |
| 5–17 | 14.1 Turning words into numbers |
| 17–37 | 14.2 The transformer |
| 37–53 | 14.3 Training an LLM |
| 53–72 | 14.4 How generation works, and the computers that run it |
| 72–85 | 14.5 What an LLM does, and what it does not |
| 85–90 | Exercises, summary and a look ahead |

---

## 14.1 Turning words into numbers

### Tokens

As we saw in Lecture 13, all a neural network can handle is numbers. First, text
must be turned into a sequence of numbers.

An LLM divides text not into characters or words but into units called **tokens**.
Common words are one token; rare words are split into several. The way of dividing
is itself decided automatically from the statistics of a large body of text (pairs
of characters that frequently occur side by side are merged, one after another, into
single units).

- In English, roughly 1 token ≈ 0.75 words
- In Japanese one character often becomes one or two tokens, so the same content
  tends to take more tokens than in English

It is the modern version of the problem seen in Lecture 2, that "character count and
byte count do not agree". API charges and the upper limit on how much can be read in
at once (the **context length**) alike are counted in tokens.

(Because text is split into tokens, an LLM **does not see the characters
directly**. This is why it easily gets questions such as "how many r's are in this
word?" wrong.)

### Embeddings: representing meaning by position

Each token is assigned a number, but the size of that number means nothing. So each
token is replaced by a **vector of hundreds to thousands of dimensions**. This is
called an **embedding**. It is the same idea as was used for the vector search of
Lecture 11.

The embedding vectors, too, are determined by training. As training proceeds, it
has been observed that

- words close in meaning gather at nearby positions (in nearby directions)
- **relations of meaning sometimes appear as directions**, as in
  "king − man + woman ≈ queen"

No human defined "meaning". It is the result of statistically picking up, from a
large body of text, the property that **words appearing in similar contexts have
similar meanings**.

From here on, what is handled inside the LLM is a sequence of these vectors.

---

## 14.2 The transformer

### The difficulty of language

Language has relations between distant words.

> "I **returned** the book I bought yesterday, together with the materials I
> borrowed from the library"

Understanding what "returned" refers to requires looking at distant parts of the
sentence.

Conventional recurrent neural networks (RNNs) processed words one at a time in
order. As a result,

- Information from distant words fades (the long-dependency problem)
- **They cannot be processed in parallel** (you cannot proceed until the previous
  word is done)

The latter hurt particularly. As we saw in Lecture 5, the performance of modern
computers comes from parallelism. A model that can only be processed in order
cannot exploit a GPU's capability.

### Self-attention

The **transformer**, published in 2017, solved this problem. The paper is titled
"Attention Is All You Need".

The core is **self-attention**.

> **Each word computes the strength of its relation to every word in the sentence,
> and takes in the information of strongly related words with those weights.**

When processing "returned", a weight for "how much attention to pay" is computed
against every word in the sentence. If "book" and "materials" receive high weights,
their information is mixed into the representation of "returned".

> **[Figure 14-1] Self-attention weights**
> The sentence "yesterday / bought / book / (obj) / library / at / borrowed /
> materials / with / together / returned" laid out horizontally, with arrows from
> "returned" to every other word. The thickness of the arrow expresses the attention
> weight, thick to "book" and "materials", thin to "yesterday" and "at". That "the
> relations of all words are computed at once" is added small at the right as a grid
> over all pairs of words (the attention matrix).

![Figure 14-1 Self-attention weights](../figures/fig-14-01.svg)

Opening it up a little further: from each word's vector, three kinds of vector are
made.

| Name | Metaphor | Role |
| --- | --- | --- |
| **Query** | What I am looking for | For "returned", "what?" |
| **Key** | My heading | For "book", "something that can be returned" |
| **Value** | My content | The information that is taken in |

The attention weights are decided by the inner product (closeness of direction) of
the query with each key, and the values are mixed with those weights. **It can be
seen as every word in the sentence performing the vector search of Lecture 11 at
once.** The computation is all matrix multiplication and, as we saw in Lecture 13,
can be computed all at once on a GPU.

(Self-attention alone cannot tell the order of the words, so information expressing
each word's position is added separately. This is **positional encoding**.)

This pairing of "self-attention + a fully connected layer", **stacked some tens of
times**, is the body of an LLM.

### The decisive advantage, and its price

**Advantage**: the relations of all words can be computed at once. There is no need
to process in order, so **it parallelises completely on a GPU**. This made it
possible to grow the scale of model and data by orders of magnitude.

**Price**: with n tokens there are n × n pairs of relations. **The cost of
self-attention is O(n²) in the context length n** (Lecture 2).

| Context length n | Attention pairs n² | Relative to 1,000 tokens |
| ---: | ---: | ---: |
| 1,000 | 10⁶ | 1× |
| 10,000 | 10⁸ | 100× |
| 100,000 | 10¹⁰ | 10,000× |

Make the context ten times longer and the self-attention computation becomes a
hundred times larger. **This is why having a long document read in at once is
expensive**, and measures for extending the context length (skipping parts of the
computation, better use of memory) remain a focus of research and development.

---

## 14.3 Training an LLM

### Three stages

A **large language model (LLM)** is a language model built on the transformer and
trained on enormous quantities of text.

> **[Figure 14-2] The stages of LLM training**
> Four boxes joined by arrows from left to right. (1) "Pre-training" — below it
> "guess the next token / large quantities of text / most of the computation".
> (2) "Instruction tuning" — below it "imitate examples of instruction and response".
> (3) "Preference tuning" — below it "choose the responses humans prefer".
> (4) "Reinforcement learning for reasoning" — below it "train the way of thinking on
> problems whose answers can be checked". Box (1) is drawn largest, annotated "most of
> the computation is here". Boxes (2) to (4) are bracketed together and labelled
> "post-training".

![Figure 14-2 The stages of LLM training](../figures/fig-14-02.svg)

| Stage | Content | Data used |
| --- | --- | --- |
| **1. Pre-training** | Endlessly repeat "guess the next token" | Large quantities of text (self-supervised) |
| **2. Instruction tuning** | Learn the form of answering by following instructions | Human-written examples of instruction and response |
| **3. Preference tuning** | Adjust towards the responses humans prefer | Human comparative evaluation of responses |
| **4. Reinforcement learning for reasoning** | Train the ability to think at length before answering | Problems whose answers can be checked (mathematics, programs) |

**What is happening during pre-training.** It is thought that pushing the seemingly
simple task "guess the next word" to the limit forces the model to acquire
internally the structures of grammar, fact, context and logic, because performing it
to high accuracy requires them.

A model that has only finished pre-training is a machine that "continues text", not
one that answers questions. Following "What is the capital of Japan?" it may write
"What is the capital of America?". Stages 2 and 3 adjust it to **behave as a partner
in conversation**.

### Reasoning models: learning to take time to think

From around 2024, models appeared that **generate a long process of thought before
answering** (they are called reasoning models).

The key is stage 4. For mathematics problems and programming tasks, **whether the
answer is correct can be checked mechanically** (does the number match, do the
tests pass). So the model is allowed to think freely, and the ways of thinking that
reached the correct answer are strengthened by reinforcement learning. No human
needs to write out "good ways of thinking" as examples.

**The testing of Lecture 4 has become the reward here.** The more a field allows
"do the tests pass?" to be judged mechanically, the better this method works.
Conversely, it cannot be used as it stands in fields where correctness cannot be
judged mechanically (the quality of writing, judgements of value).

### Scaling laws

It is known empirically that increasing model size, data volume and computation
improves performance in a predictable way (**scaling laws**). The same structure as
Moore's law in Lecture 3 — an empirical rule guiding investment decisions — is here
too.

The arrival of reasoning models has added another axis.

| Axis | What is increased | When it is paid for |
| --- | --- | --- |
| Training-time computation | Number of parameters, volume of data | Once, when the model is built |
| **Inference-time computation** | How long it thinks before answering, how many attempts it makes | **Every time a question is asked** |

**"It gets cleverer if it thinks longer" means trading computing resources for
performance.** In the language of complexity from Lecture 2, more steps are being
spent on the same problem. Correspondingly, the cost and waiting time for a single
answer increase.

**Emergence**: it is sometimes reported that beyond some threshold of scale,
abilities not seen in smaller models appear suddenly. It has been pointed out,
however, that they may only look sudden because of how they are measured (scoring
as a binary of right or wrong, for instance), while in reality they grow
continuously. **The shape of a graph depends on what was measured, and how.**

---

## 14.4 How generation works, and the computers that run it

### Generating one token at a time

**What an LLM produces in one computation is a probability distribution over the
next token.**

> **[Figure 14-3] Generating one token at a time**
> On the left the input token sequence "Japan / 's / capital / is", fed into a box
> for the LLM. To the right of the box, the candidates for the next token as a bar
> chart ("Tokyo" 0.92, "where" 0.03, "Kyoto" 0.02, "," 0.01, …). "Tokyo" is chosen,
> and a large arrow adds it to the end of the input and returns it to the LLM.
> Below: "add the chosen token to the end and predict the next again; repeat until
> the end symbol".

![Figure 14-3 Generating one token at a time](../figures/fig-14-03.svg)

1. From the input token sequence, compute the probability distribution of the next
   token
2. Choose one from that distribution
3. Add the chosen token to the end, and return to 1

**It is not thinking out the whole text at once and writing it.** This is called
**autoregressive generation**.

**Chance is put into the choice.** Always choosing the most probable token tends to
produce monotonous, repetitive text. So a lot is drawn according to the
probabilities. The value that adjusts how the lot is weighted is called the
**temperature** (the lower it is, the more strongly the draw favours the probable
tokens). **This is why the same question gets a different answer each time.**

### The reading stage and the writing stage

| Stage | What it does | Nature of the computation |
| --- | --- | --- |
| **Prefill** | Read the whole input at once | All tokens can be processed in parallel. **Bound by arithmetic** |
| **Decode** | Write one token at a time | Sequential, token by token. **Bound by memory bandwidth** |

**Why is decode bound by memory bandwidth?** Every time one token is produced,
**all the parameters must be carried from memory to the arithmetic units**. The
computation for one token itself, on the other hand, is light by a GPU's standards.
The arithmetic units are waiting for the parameters to arrive. **Lecture 5's "the
speed of a computer is decided by waiting for memory" appears exactly as it was.**

**Estimate**: take 70 billion (7 × 10¹⁰) parameters at 16 bits (2 bytes) each.

```
Size of the parameters:     7×10¹⁰ × 2 bytes = 140 GB
GPU memory bandwidth:       3 TB/s (a representative order as of 2026)
Minimum time for one token: 140 GB ÷ 3 TB/s ≈ 0.047 s
→ an upper limit of roughly 21 tokens per second for one conversation
```

Real services process the requests of many users **together (in batches)**.
Parameters carried once can be reused for dozens of people's computations, so overall
efficiency rises. It is the same idea as "use what has been carried many times",
seen with caches in Lecture 5.

### Measures to make it faster and cheaper

| Measure | What it does | Related sessions |
| --- | --- | --- |
| **KV cache** | Store the keys and values of past tokens instead of recomputing them every time | Lecture 5 (caches, the trade between time and memory) |
| **Quantisation** | Shrink the parameters to 8 or 4 bits. Less to carry | Lecture 2 (number of bits and number of representable values) |
| **MoE** (mixture of experts) | Of many sub-networks, use only some for each token | Lecture 5 (run only the parts that are needed) |
| **Distillation** | Train a small model using a large model's output as its examples | Lecture 13 (learning) |

The KV cache reduces computation but in exchange **consumes more memory the longer
the context**. This is why conversations with long contexts put pressure on memory.

Combine quantisation with the estimate from memory bandwidth and you can estimate
**how fast an LLM will run on a PC or smartphone at hand** (**Exercise 14-6**).

---

## 14.5 What an LLM does, and what it does not

### It is choosing the next token probabilistically

To sum up what we have seen: **an LLM repeats the computation of choosing the next
token probabilistically**.

Important consequences follow from this fact.

**(1) Hallucination (plausible errors)**

An LLM does not "look up a fact and answer"; it generates "a plausible
continuation". **Plausibility and correctness are different things**, so it can
generate nonexistent papers, nonexistent statutes and wrong numbers, confidently.

This is not a bug but **a consequence of the mechanism**. The computation of
predicting the next token contains, in itself, no procedure for checking "is this
content a fact?". Post-training can teach it to "say it does not know when it does
not know", but not perfectly.

Further, **the way it is evaluated can encourage guessing**. Train it with scoring
in which "no answer scores zero, and even a wild guess scores if it hits", and
answering something even when it does not know becomes the better strategy — just
like an examinee who never leaves a blank on a multiple-choice paper.

**(2) Bias in the training data appears in the output**

The prejudices and imbalances contained in the training data appear in the model's
output. "The whole internet" is not neutral.

**(3) It knows nothing after its training cut-off**

Pre-training data has a deadline. It does not know events after that.

**(4) It is poor at calculation and at manipulating characters**

Because it handles formulae as sequences of tokens, it is poor at calculations with
many digits. As seen in 14.1, it does not see characters directly. (This is made up
for by mechanisms that call an external calculator — covered in Lecture 15.)

### Mechanisms that compensate for the weaknesses

| Approach | What it solves |
| --- | --- |
| **RAG** (retrieval-augmented generation) | Retrieve related documents into the context and have the answer based on them. Up-to-date information and a stated basis |
| **Tool use** | Delegate calculation, search, code execution and API calls to the outside (Lecture 15) |
| **Fine-tuning** | Adapt to a particular field or style |
| **Inference-time techniques** | Make it reason step by step; generate several times and take a majority |

> **[Figure 14-4] The flow of RAG (retrieval-augmented generation)**
> The upper row shows "a collection of documents" at the top left passing through
> "embedding" to be stored in a "vector DB" (annotated: done once, in advance). The
> lower row shows the flow "question" → "embedding" → "search the vector DB for
> nearby items (Lecture 11)" → "question + the documents found" → "LLM" → "an answer
> with its basis". The box "question + the documents found" is emphasised, with the
> note "only here is it passed to the LLM".

![Figure 14-4 The flow of RAG](../figures/fig-14-04.svg)

**RAG matters in practice.** Without retraining the model itself, answers can be
based on internal documents and the latest data. It stands directly on the vector
search of Lecture 11.

But RAG has limits too. **If the search picks up a wrong or outdated document, the
model will be confidently wrong on the basis of it.** The LLM may also misread what
the document says. RAG reduces errors, but **it does not remove the need for
verification**.

### Beyond language

The same mechanism is not limited to language. Divide an image into small patches
and treat them as tokens, and the image too becomes "a sequence of tokens". The same
goes for audio. **Models that handle images, audio and text together as a single
sequence of tokens** (multimodal models) are the mainstream as of 2026. Here too,
the content of the computation is the matrix multiplication of Lecture 13 and the
self-attention of 14.2.

### Does it "understand"?

Whether an LLM "understands" language is a question that comes up often in
portfolios. The position of this course is as follows.

- **The content of the computation is known.** Matrix multiplication and selection
  from a probability distribution. It lies inside the framework of Lecture 1 and
  goes beyond nothing
- **But what is represented inside is not well understood even by the people who
  built it.** Research into what is written where among billions of parameters
  (interpretability research) is still in progress
- **The answer changes with the definition of the word "understand".** So it is
  more fruitful to ask not "does it understand?" but **in what situations, and how
  far, it may be trusted**

In the words of Lecture 1: **that a machine can produce an answer, and that you may
trust that answer, are two different things**. We touch on this question again in
Lecture 16.

---

## Exercises

> **Submission**: through Moodle. For **essay questions**, write out your reasoning
> and working. For **numerical and cloze questions**, enter only the answer (no
> working needed).

**14-1.** Give two phenomena that arise from an LLM dividing text into "tokens", and
explain the reason for each (the difference between Japanese and English, miscounting
characters, and so on).

**14-2.** Explain what an embedding is. Also state how embeddings are used in the
vector search of Lecture 11 and in the self-attention of 14.2, respectively.

**14-3.** Explain why the transformer suits scaling up better than an RNN, with
reference to the parallelism of Lecture 5.

**14-4.** Take the cost of self-attention to be O(n²) in the context length n.
(a) If the context length goes from 4,000 tokens to 32,000 tokens, by what factor
does the number of attention pairs increase? (b) If the context length is doubled,
by what factor does the self-attention computation increase?

**14-5.** List the stages of LLM training and explain what is learned in each. Also
explain why reinforcement learning for reasoning models tends to be particularly
effective in mathematics and programming, with reference to the testing of Lecture 4.

**14-6.** An LLM with 8 billion (8 × 10⁹) parameters is run on a laptop with a memory
bandwidth of 100 GB/s. (a) If each parameter is held in 16 bits, how many GB are the
parameters in total? (b) How many GB if quantised to 4 bits? (c) At 4 bits, what is
the upper limit on tokens per second during decode (assume all the parameters are
read once per token)?

**14-7.** Asking an LLM the same question twice can return different answers.
Explain why, based on the mechanism of generation in 14.4.

**14-8.** Explain why an LLM's hallucination is "a consequence of the mechanism, not
a bug", based on what an LLM is actually computing.

**14-9.** Explain why RAG can mitigate hallucination. Also give one example of an
error RAG cannot prevent.

---

## Summary

- An LLM divides text into tokens and handles each token as an embedding vector.
  Closeness of meaning appears as closeness of vectors
- In self-attention each token computes its relation to every token and takes in
  their information. That it parallelises is what made scaling up possible, but it
  needs O(n²) computation in the context length
- Training consists of pre-training (predicting the next token) and post-training
  (instructions, preferences and reinforcement learning for reasoning)
- Reasoning models learn "time to think" through reinforcement learning on problems
  whose answers can be checked. They trade inference-time computation for
  performance
- Generation proceeds one token at a time. Because the choice follows the
  probabilities, the same question can receive different answers
- Decode is bound by memory bandwidth, because every token requires carrying all the
  parameters. Quantisation, the KV cache and batching are all applications of the
  ideas of Lecture 5
- An LLM is choosing the next token probabilistically. Hallucination is a consequence
  of that, and RAG reduces errors but does not remove the need for verification

**Next time**: the LLM, which until now only answered, uses tools, decides its own
steps and "acts". Into agentic AI and the frontier of AI.
