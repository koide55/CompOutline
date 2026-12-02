# Lecture 13 — Machine Learning and Deep Learning

> **Question for today** — What kind of computation is it when a machine "learns"? And how does that connect to the Turing machine of Lecture 1?

*Figure labels are in Japanese; the captions here translate them.*

## Learning goals

- Explain how machine learning differs from conventional programming
- Explain that "learning" is the minimisation of a loss function, and compute one step of gradient descent by hand
- Distinguish generalisation from overfitting, and explain why the training data must not be used for evaluation
- Explain the idea of neural networks and backpropagation
- Explain that the computation of deep learning is matrix multiplication, and estimate the order of magnitude of the computation training requires
- Explain the computers that support deep learning (GPUs, dedicated circuits, low-precision arithmetic, distributed training), connecting them to earlier sessions

## Time allocation

| Minutes | Content |
| --- | --- |
| 0–5 | Review of last time, and a map of the next three sessions |
| 5–17 | 13.1 What machine learning is |
| 17–40 | 13.2 Learning in practice: loss, gradients, generalisation |
| 40–60 | 13.3 Neural networks and deep learning |
| 60–83 | 13.4 Deep learning as seen from the computer |
| 83–90 | Exercises, summary and a look ahead |

### The next three sessions

Lectures 13 to 15 take us from machine learning to generative AI and agents.

| № | Title | The computation at its centre |
| ---: | --- | --- |
| 13 | Machine learning and deep learning | Move numbers a little at a time in the direction that reduces the error |
| 14 | Large language models | Compute the probabilities of the next token, and choose one |
| 15 | Agentic AI and the frontier of AI | Call that repeatedly, and act on the outside world |

Lecture 16 is given over to a summary of the whole course and to answering the
questions you have written in your portfolios.

---

## 13.1 What machine learning is

### The difference from programming

Up to Lecture 4 we have been **writing procedures**. A human describes explicitly
"when this comes, do that".

But there are problems that cannot be written.

> Decide whether the photograph shows a cat.

Try to write down "a cat has triangular ears and whiskers and …" and the
combinations of angle, lighting, breed and occlusion are infinite. **A human can
recognise a cat but cannot put the procedure into words.**

**Machine learning** reverses the idea.

| | Conventional programming | Machine learning |
| --- | --- | --- |
| What the human supplies | **Rules** | **Data (examples)** |
| What the computer produces | Answers | **Rules** |

> **[Figure 13-1] The difference between programming and machine learning**
> Above: the conventional picture — put "rules" and "input data" into the box from
> the left and "answers" come out. Below: the machine learning picture — put "input
> data" and "answers (correct labels)" in from the left and "rules (a model)" come
> out. Laid out so the reversal of the arrows is obvious at a glance. To the right
> of the lower row, a small addition: "new input → (the learned rules) → prediction".

![Figure 13-1 The difference between programming and machine learning](../figures/fig-13-01.svg)

### Kinds of learning

| Kind | What is supplied | Examples |
| --- | --- | --- |
| **Supervised learning** | Pairs of input and correct answer | Image classification, price prediction, spam detection |
| **Unsupervised learning** | Input only | Clustering, dimensionality reduction, anomaly detection |
| **Reinforcement learning** | A reward for an action | Games, robot control, recommendation |
| **Self-supervised learning** | Problems made from the data itself | **Pre-training of LLMs** (Lecture 14) |

**Self-supervised learning is the key to LLMs.** In the problem "guess the next
word", the correct answer is obtained automatically wherever there is text (the
word that comes next *is* the answer). No human labelling is needed, so **the whole
internet can serve as teaching material**. This is the subject of next time.

### What "learning" really is, is optimisation

We call it learning, but mathematically what is being done is **optimisation**.

1. Prepare a function with a great many parameters (numbers) (the **model**)
2. Define a function that measures the gap between prediction and correct answer
   as a single number (the **loss function**)
3. Move the parameters a little in the direction that reduces the loss
4. Repeat

In the framework of the Turing machine of Lecture 1, this is **computable
processing**. It is not magic. It is nothing more than addition, multiplication and
comparison, repeated an enormous number of times. But with billions to hundreds of
billions of parameters and trillions of words of data, the **scale** produces a
qualitative difference (Lecture 3's "a factor of a thousand is a qualitative
change").

---

## 13.2 Learning in practice: loss, gradients, generalisation

### The smallest possible example

Let us run learning by hand on a model with only one parameter.

> Consider a model `ŷ = w × x` that predicts an output y from an input x. There is
> only one training example: when x = 2, the correct answer is y = 6.

The right answer is w = 3, but the computer does not know that. We start from
w = 1 and have it find w from the data.

For the **loss function** we use the squared error.

```
L(w) = (ŷ − y)² = (w × x − y)²
```

With w = 1, ŷ = 2, the gap is −4 and the loss is 16.

### Gradient descent

To reduce the loss, which way should w be moved? **The derivative of the loss with
respect to w (the gradient)** holds the answer.

```
dL/dw = 2 × (w × x − y) × x
```

If the gradient is negative, increasing w reduces the loss; if positive, decreasing
it does. So we move **against the gradient**.

```
w ← w − η × dL/dw
```

η (eta) is called the **learning rate**: the size of the move made at one time.

Let us run it with η = 0.1.

| | w | ŷ = 2w | Loss L | Gradient dL/dw | Next w |
| --- | ---: | ---: | ---: | ---: | ---: |
| Step 0 | 1 | 2 | 16 | 2 × (2 − 6) × 2 = −16 | 1 − 0.1 × (−16) = **2.6** |
| Step 1 | 2.6 | 5.2 | 0.64 | 2 × (5.2 − 6) × 2 = −3.2 | 2.6 + 0.32 = **2.92** |
| Step 2 | 2.92 | 5.84 | 0.0256 | … | … |

**In two steps the loss fell from 16 to 0.0256.** It is approaching the correct
w = 3.

By analogy, it is like descending a mountain in fog. You cannot see the whole, but
you can tell the slope under your feet. Go down a little at a time in the steep
direction and you eventually reach a low place.

> **[Figure 13-3] Gradient descent and the learning rate**
> The parabola of the loss L(w) = (2w − 6)², with w (0 to 6) on the horizontal axis
> and the loss on the vertical. The trajectory for learning rate η = 0.1 is drawn as
> points on the parabola joined by arrows, w = 1 → 2.6 → 2.92, approaching the
> bottom of the valley (w = 3). Alongside it, the trajectory for η = 0.3 is drawn
> dashed, w = 1 → 5.8 → −0.92, leaping over the valley to a higher point on the
> opposite slope. Below: "too small is slow / too large overshoots and diverges".

![Figure 13-3 Gradient descent and the learning rate](../figures/fig-13-03.svg)

**Choosing the learning rate is a major practical problem.** Too large and it
leaps over the valley and oscillates, and in bad cases diverges (Exercise 13-3).
Too small and it never arrives. In real training, measures such as reducing the
learning rate as training proceeds are used.

### With billions of parameters, the work is the same

Real models have not one parameter but billions. But the procedure does not change.

- Differentiate the loss with respect to **each and every parameter** (the gradient
  becomes an enormous vector)
- Move every parameter a little against its own gradient

Nor is there one example but millions, so rather than measuring the loss over all
the data, we **take out a small amount at a time (a mini-batch)** and proceed while
approximating the gradient. This is **stochastic gradient descent** (SGD). We
settle for an approximation because looking at all the data before taking a single
step would be far too slow. Lecture 2's trade between exactness and speed appears
here too.

**There is not necessarily only one valley.** The landscape of the loss is uneven,
and where gradient descent arrives is **not necessarily the best valley floor**.
Even so, it is known empirically that solutions good enough for practical purposes
are found. Why it works so well has not yet been fully explained in theory.

### Generalisation and overfitting

The purpose of machine learning is not to memorise the training data. It is
**behaving correctly on data never seen** (generalisation).

**Overfitting** is the state of having fitted the training data so closely that new
data can no longer be handled. It is like memorising the answers to past exam papers
and then being unable to solve a slightly altered question.

> **[Figure 13-4] Learning curves showing overfitting**
> The progress of training (epochs) on the horizontal axis and error on the
> vertical. The curve for "error on the training data" keeps falling monotonically.
> The curve for "error on the validation data" falls with it up to a point and then
> begins to rise. A vertical dashed line is drawn where it begins to rise, annotated
> "stop here (early stopping)". The region to the right of the dashed line is lightly
> shaded and labelled "overfitting".

![Figure 13-4 Learning curves showing overfitting](../figures/fig-13-04.svg)

Countermeasures:

- More data
- A simpler model
- **Regularisation** (penalising parameters that take extreme values)
- Stopping once the error on the validation data begins to rise (**early stopping**)

### The iron rule of evaluation: split the data three ways

| Data | Use |
| --- | --- |
| **Training data** | Used to move the parameters |
| **Validation data** | Used to decide the settings a human chooses, such as the learning rate and the size of the model |
| **Test data** | Used **only once, at the end**, to report performance |

**Evaluation must always use data not used in training.** Reporting an accuracy
measured on the training data is like showing the exam questions in advance and then
holding the exam.

This rule is broken more often than you might think. If something resembling the
test data slips into the training data (**data leakage**), performance is
overestimated. For LLMs, which use the whole internet for training, **the evaluation
questions themselves being in the training data** has become a real problem (we
return to this in Lecture 15).

---

## 13.3 Neural networks and deep learning

### The model of a neuron

A **neural network** is a computational model that greatly simplifies the working
of the brain's nerve cells. (It is not a reproduction of the brain. It is a
mathematical model that took its inspiration from one.)

What one unit does:

```
output = activation function( Σ(inputᵢ × weightᵢ) + bias )
```

- Multiply several inputs by their **weights** and add
- Pass through an **activation function** (introducing non-linearity)

The `ŷ = w × x` of 13.2 was, in these terms, a single unit with one input and no
activation function.

**Why an activation function is needed**: however many linear transformations you
stack, the whole is still just one linear transformation. Only by interposing a
non-linear function does stacking layers acquire any meaning. The commonly used
**ReLU** is the function "zero if negative, unchanged if positive", computable with a
single comparison.

### Stacking layers

> **[Figure 13-2] The structure of a neural network**
> From the left, an input layer (four circles), hidden layers (six circles each, two
> layers) and an output layer (three circles), with fully connected lines between
> layers. One line is labelled "weight w", and a callout enlarging one unit shows
> its inside: "weighted sum of inputs → activation function → output".

![Figure 13-2 The structure of a neural network](../figures/fig-13-02.svg)

| Layer | Role |
| --- | --- |
| Input layer | Receives the data (pixel values, representations of words) |
| Hidden layers | Extract features in stages |
| Output layer | Produces the result (class probabilities, a predicted value) |

**Deep learning** is the approach of using neural networks with many hidden layers
stacked.

**What happens as layers are stacked**: in image recognition it has been observed
that shallow layers come to capture simple features such as edges and corners,
middle layers parts such as eyes and wheels, and deep layers wholes such as faces
and cars.

**That this hierarchy of features is not designed by a human** is decisive. In
earlier approaches, humans designed "which features to attend to". In deep
learning that itself is learned. One could say the computer is building for itself
the staircase of abstraction we saw in Lecture 4.

### Building knowledge into the structure

Connecting every input to every unit (full connection) gives too many parameters.
So **the pattern of connections is restricted** to suit the nature of the data.

| Structure | Property assumed | Main uses |
| --- | --- | --- |
| **Convolution** (CNN) | Nearby pixels are more closely related. The same pattern means the same wherever it appears | Images |
| **Recurrence** (RNN) | Read in order from the front | Language and speech, formerly |
| **Self-attention** (transformer) | Which positions relate to which is decided from the data | Language, images, speech (Lecture 14) |

Convolution **reuses** a small window of weights across the whole image. It can be
seen as Lecture 5's "locality" built into the structure of the model.

### Backpropagation

How are the gradients of billions of parameters obtained? To "move each one a little
and measure the change in loss" one at a time would mean running the model as many
times as there are parameters — hopelessly slow.

**Backpropagation** solves this.

1. Feed in data and obtain an output (**forward propagation**). Remember the
   intermediate values
2. Compute the loss against the correct answer
3. **Trace the loss back from the output side to the input side**, using the chain
   rule of differentiation to obtain the gradients of all parameters together
   (**backward propagation**)
4. Move the parameters a little against the gradient (the gradient descent of 13.2)
5. Repeat 1–4 over a great deal of data

**The backward pass costs only about twice the forward pass.** However many
parameters there are, all the gradients come out of a single backward computation.
This is what makes deep learning a realistic computation.

(The intermediate values are remembered during the forward pass because the
backward pass uses them. This is why **training consumes far more memory than
inference**. Lecture 5's trade between time and memory appears here too.)

### Why it became practical only in the 2010s

The basic idea of neural networks dates from the 1950s and 60s, and
backpropagation was established in the 1980s. There are three reasons practical use
came in the 2010s.

| Factor | Content |
| --- | --- |
| **Computing power** | The arrival of GPUs. The extreme form of SIMD seen in Lecture 5 suited matrix arithmetic |
| **Data** | The internet made large volumes of data available (Lecture 11) |
| **Improved methods** | Advances in activation functions, initialisation, regularisation and optimisation |

**Every session of this course converges here.** The semiconductor technology of
Lecture 3, the parallelism of Lecture 5, the cloud of Lecture 8, the data
accumulation of Lecture 11 — only with all of these in place did deep learning work.
The next section looks at the computer side in detail.

---

## 13.4 Deep learning as seen from the computer

### The computation of one layer is matrix multiplication

Write the unit computation of 13.3, "multiply the inputs by weights and add", for
all the units of a layer at once, and it becomes **multiplication of a matrix by a
vector**.

> **[Figure 13-5] The computation of one layer is matrix multiplication**
> On the left the input vector x (four elements, vertical), in the centre the weight
> matrix W (a grid of 3 rows × 4 columns), on the right the output vector y (three
> elements, vertical), with "y = W x" written. The first row of W and x are
> highlighted in the same colour, and a callout shows
> "y₁ = w₁₁x₁ + w₁₂x₂ + w₁₃x₃ + w₁₄x₄ (multiply and add × 4)". Below:
> "3 outputs × 4 inputs = 12 multiply-adds" and "for a layer with n inputs and n
> outputs, n²; batch n items of data together and it is n³".

![Figure 13-5 The computation of one layer is matrix multiplication](../figures/fig-13-05.svg)

- A layer with n inputs and n outputs needs **n² multiply-adds** per item of data
- Feed n items of data through together and it becomes matrix × matrix, **n³**
  (O(n³) in the big-O notation of Lecture 2)

**The computation of deep learning is almost entirely matrix multiplication.**
Moreover, the computation of each element is independent of the others and **can be
done all at once**. That was exactly the GPU's speciality, as seen in Lecture 5.

### How much computation training needs

For a rough estimate there is a commonly used empirical formula.

```
Training compute ≈ 6 × N × D  (number of floating-point operations, FLOP)
     N: number of parameters,  D: number of tokens used for training
```

(The forward pass for one token is about one multiply-add, or about 2 operations,
per parameter. The backward pass is about twice that, about 4 operations. Together,
about 6 operations — that is the reckoning.)

**Example**: train a model with 7 billion (7 × 10⁹) parameters on 2 trillion
(2 × 10¹²) tokens.

```
6 × 7×10⁹ × 2×10¹² = 8.4 × 10²²  FLOP
```

Take one GPU for training to deliver 10¹⁵ FLOP/s in low-precision arithmetic (a
representative order of magnitude as of 2026). In practice there is communication
and waiting for memory, so suppose only about 40% of that performance is achieved:

```
8.4×10²² ÷ (0.4 × 10¹⁵) = 2.1 × 10⁸ s  ≈ 6.7 years  (1 GPU)
                        → about 2.4 days  (1,000 GPUs)
```

**A computation that would take years on one machine is cut to days by lining up
GPUs by the thousand.** Frontier models are said to be several orders of magnitude
larger than this, running tens of thousands of GPUs for months. Try the same
estimate in **Exercise 13-5**.

### The computers that support deep learning

To run at this scale, everything learned in earlier sessions is mobilised.

| What the problem is | How it is solved | Related sessions |
| --- | --- | --- |
| The multiply-adds are enormous in number | GPUs, and beyond them circuits dedicated to matrix arithmetic (TPUs, NPUs and so on) | Lecture 3 (dedicated circuits), Lecture 5 (SIMD/GPUs) |
| Precision is not needed, but quantity is | Compute with 16-bit and 8-bit floating-point numbers, shorter than 32-bit | Lecture 2 (IEEE 754, significand and exponent) |
| The arithmetic units wait for memory | Place high-bandwidth memory (HBM), stacked right beside the GPU | Lecture 5 (memory hierarchy, the memory wall) |
| It does not fit on one machine | Divide the data or the model across many GPUs (distributed training) | Lecture 5 (parallelism, Amdahl's law) |
| Dividing it requires communication | Join GPUs and machines with dedicated high-speed networks | Lectures 9 and 10 (networking) |
| Tens of thousands of machines to manage | Data centres, the cloud, containers | Lecture 8 (virtualisation, the cloud) |
| Things break partway through | Save the state of training periodically and resume from it | Lecture 6 (storage), Lecture 11 (durability) |
| Power and cooling | A single data centre uses power approaching that of a large power station | Lecture 3 (the end of Dennard scaling) |

**A little more on low precision.** As seen in Lecture 2, a floating-point number
represents "the range of magnitudes with the exponent and the precision with the
significand". Neural networks are not very sensitive to the fine precision of
individual numbers, but if the range of magnitudes is narrow, values overflow or are
crushed to zero. So **16-bit formats with a wide exponent and a short significand**
(bfloat16) and the like were created for deep learning. With half the bits, twice
as many numbers can be carried over the same memory bandwidth, and twice as many
arithmetic units can be laid out in the same area.

**In distributed training, communication tends to be the bottleneck.** The gradients
each GPU computes must be summed and shared among all of them at every step. As
Amdahl's law of Lecture 5 says, if the communication time does not shrink, adding
more GPUs does not make things faster. This is why computers for training compete as
much on **network bandwidth** as on GPU performance.

### Training and inference

| | Training | Inference |
| --- | --- | --- |
| What it does | Determines the parameters | Predicts with fixed parameters |
| Computation | Forward and backward passes, repeated many times | Forward pass only |
| Frequency | (Roughly) once per model | Every time it is used |
| Main location | Large data centres | Data centres, and PCs and smartphones at hand |

The computation per run is much lighter for inference. But inference is **repeated
as many times as there are users**. For widely used models, it is not unusual for
the total computation of inference to exceed that of training. Dedicated inference
circuits (NPUs) have begun to appear in smartphones and PCs in order to do this
computation locally, with little power.

---

## Exercises

> **Submission**: through Moodle. For **essay questions**, write out your reasoning
> and working. For **numerical and cloze questions**, enter only the answer (no
> working needed).

**13-1.** Explain the difference between conventional programming and machine
learning from the viewpoints of "what the human supplies" and "what the computer
produces". Also give one example of a problem suited to machine learning, and state
why it is hard to write by the conventional method.

**13-2.** With the same model `ŷ = w × x` and loss `L = (w × x − y)²` as in 13.2,
take the training data to be x = 3, y = 6 (the correct answer is w = 2). Start from
w = 0 and run gradient descent with learning rate η = 0.05. Find (a) the gradient
dL/dw at w = 0, (b) w after one step, and (c) w after two steps.

**13-3.** In the example of 13.2 (x = 2, y = 6, starting from w = 1), what are w
after one step and after two steps if the learning rate is η = 0.3? From the result,
explain what happens when the learning rate is too large.

**13-4.** Explain the difference between generalisation and overfitting. Also
explain why an accuracy measured on the training data must not be reported as
performance, with reference to the roles of the three kinds of data: training,
validation and test.

**13-5.** A model with 1 billion (10⁹) parameters is trained on 300 billion
(3 × 10¹¹) tokens. Estimate the training compute with 6ND, and find how many hours
it takes on 100 GPUs each with an effective performance of 4 × 10¹⁴ FLOP/s.

**13-6.** Explain why an activation function is needed in a neural network. Without
one, however many layers are stacked, what is the whole equivalent to?

**13-7.** Explain why backpropagation is overwhelmingly faster than moving the
parameters one at a time and measuring the change in loss. Also state why training
needs more memory than inference.

**13-8.** Give three reasons deep learning became practical in the 2010s, and
indicate which session of this course each relates to.

**13-9.** Explain why 16-bit and 8-bit floating-point numbers, rather than 32-bit,
are used in deep learning, with reference to both Lecture 2 (floating-point numbers)
and Lecture 5 (memory bandwidth).

---

## Summary

- Machine learning has rules made from data instead of having rules written
- What learning really is, is the minimisation of a loss function: move a little at a
  time against the gradient. It is computable processing, inside the framework of
  Lecture 1
- If the learning rate is too large training diverges; if too small it makes no
  progress
- The aim is generalisation, not memorisation. Evaluation must always use data not
  used in training
- Deep learning learns the hierarchy of features itself. Backpropagation obtains the
  gradients of an enormous number of parameters together, at a few times the cost of
  the forward pass
- The computation of deep learning is almost entirely matrix multiplication, done all
  at once by GPUs and dedicated circuits
- Training compute can be estimated with 6ND. Thousands of GPUs, low-precision
  arithmetic, high-bandwidth memory, high-speed networks, data centres — the
  technology of every session of this course is mobilised

**Next time**: why does a computation that only "guesses the next word" appear able
to handle language? We go inside the large language model.
