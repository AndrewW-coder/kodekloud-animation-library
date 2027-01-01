# Algorithms and data structures: the step-by-step method

This applies the core method in `teaching.md` (*Making the unfamiliar familiar*) to one kind
of topic. Read that first. Use this as well when the topic is **a procedure on a small piece of data**:
sorting, searching, graph traversal, shortest paths, trees, heaps, hash tables. System
design asks "why does this component exist?". An algorithm video asks "**could you run this
by hand?**" That is the finish line for everything below.

Source, paraphrased: captions of 22 videos from Michael Sambol's YouTube channel (quick,
merge, heap, insertion, selection and bubble sort; BFS, DFS, Dijkstra, Bellman-Ford,
Kruskal, Ford-Fulkerson; binary search, heaps, hash tables, B-trees, red-black trees,
Big-O), plus frames from the quick sort, BFS, Bellman-Ford and binary search videos.

## The shape

| Beat | What happens | Share of the video |
|---|---|---|
| 1. Anchor | One sentence on what it does, then **one word to hang it on** | about 10% |
| 2. The rule | The loop in plain words, as 2–3 numbered lines | about 10% |
| 3. Trace | One tiny input, every step narrated until the loop has gone round once or twice | about 35% |
| 4. Silent replay | The remaining steps play **with no voice** | 15–25% |
| 5. Check | Hold the finished state against the rule from beat 2 | about 5% |
| 6. Code | Shown only now; an arrow walks down it | about 15% |
| 7. Cost | Derived from the picture or the loops just seen | about 10% |

Most of his videos reach the example within 30 seconds. Put the time into the trace.

## What to copy

**1. Give it one word.** Quick sort is "pivot". Merge sort is "divide and conquer". BFS is
"broad" plus "queue"; DFS is "stack". Show it as an equation (`quick sort = pivot`) before
any detail. A viewer who forgets everything else can rebuild the algorithm from the word.

**2. State the rule as a checklist, then prove it.** Quick sort opens with what must be true
once a pivot is placed: it is in its final position, everything left is smaller, everything
right is larger. After the trace he returns to the same list and ticks it off. Say what will
be true *before* the steps, so each step has a visible purpose.

**3. Keep the rule on screen while it runs.** The numbered lines stay above the array during
the trace. Shorten them to labels the narration can reuse ("item from left").

**4. Show the bookkeeping.** The array or graph is half the picture. The queue, stack,
distance table, pointers or sorted region is the other half. It sits in a fixed place and
changes in the same beat as the step that changed it. Include a small legend when colour
carries state (black = visited, grey = waiting). One colour means one state throughout.

**5. Say the same sentence each time round.** Repeat the loop in the same words and order
("smallest unvisited… look at its edges… update the table"). Repetition is how the viewer
hears that it *is* a loop. Change only the values.

**6. Then stop talking.** Once the loop has gone round, say so ("you've seen the pattern;
here's the rest") and let it finish in silence. In the sorting, BFS, DFS and Bellman-Ford
videos this runs about 25–55 seconds. It makes the viewer run the algorithm in their head. Keep ours to
10–25 seconds, slow enough to predict each step, with the bookkeeping still updating.

**7. Choose input that hits the interesting cases.** He picks a flow path *because* it uses a
backward edge, and a red-black insert that triggers three fixes in a row. List the branches
of the algorithm first, then build the smallest input that visits each one.

**8. Narrate the steps where nothing happens.** "No improvement, so the table stays." "That
edge would join two nodes already connected, so we skip it." Skips are where beginners'
hand-runs go wrong.

**9. Name your arbitrary choices.** Rounding the midpoint down, pushing the right child
first, breaking a tie: say it was a choice, and that another choice still ends correctly.
Otherwise viewers think they made a mistake when their run differs.

**10. Say when the picture differs from the code.** Merge sort is drawn level by level even
though recursion runs depth first, and he says so. Draw the clearer order and flag it.

**11. Code comes after the trace, and the arrow moves.** His newer videos point at each line
while saying what it did in the example. The code then reads as a transcript of something
already watched. Keep it under about 14 lines. Don't just flash it up.

**12. Get the cost from something visible.** Binary search: redraw the array as a tree; each
check goes down one level, so the height is the cost. BFS: every node once, every edge once.
Bubble sort: two nested loops. Point at the thing being counted.

**13. Split by question, not by length.** Big topics become separate videos: red-black trees
are rules, rotations, insert strategy, insert examples; Bellman-Ford is theory and a worked
example. Each opens with a one-line recap and ends by naming the next. One question per video.

**14. Connect to the neighbour.** "Same code as BFS, with a stack instead of a queue."
"Dijkstra closes a node for good, so a negative edge breaks it; Bellman-Ford rechecks every
edge." Teach the second algorithm as a change to the first.

**15. Park side topics out loud.** "There's theory about minimum cuts; you don't need it to
follow this." One sentence, then back to the example.

## What to add from `teaching.md`

His videos are compact reference lessons for viewers who already want the algorithm. For a
beginner, keep these from our own method:

- **A reason first.** He often starts with the array. Spend 10–20 seconds on the slow way and
  count its steps, so the algorithm has something to beat.
- **Why the rule works.** Tracing shows *that* it works. Add one sentence on why.
- **One `predict()`** on a step where the plausible answer is wrong.
- **A boundary case.** Run an input that makes it slow or wrong (sorted input for last-item
  quick sort, a negative edge for Dijkstra).
- **Count, don't only assert.** Several videos state the Big-O in a sentence. Show the number
  for this input, then the general rule, then one large input.
- **Define Big-O in words** the first time: "double the cards, four times the work."

Title cards, colours and icons still follow `style-guide.md`. Take the teaching structure
from this channel, and never its name, footage, wording or examples.

## Pacing

- He averages about 105–160 words a minute **including** the silent stretches. Leave space.
- 2–4 minutes is normal for a full trace. This overrides the 45–120 s guide.
- Input size: 7–10 items for an array, 5–9 nodes for a graph. Enough for two rounds of the
  loop plus a silent finish.
- Generate every step from a real run of the algorithm and `assert` the result. Never type
  the intermediate states by hand.

## Which bookkeeping to draw

| Topic | One word | Draw beside it | Cases the input must hit | Cost comes from |
|---|---|---|---|---|
| Quick sort | pivot | the "smaller" region, comparison count | an item that stays, one that swaps; then sorted input | rows of comparisons: few when splits are even |
| Merge sort | halves | one pointer on each half, the output row | one half running out first | items per level × number of levels |
| Heap sort | max on top | array **and** tree, kept in sync | a value sinking more than one level | n removals × tree height |
| Insertion sort | slide left | sorted region | one item already in place, one going far | reverse-sorted input |
| Binary search | halve | `lo`, `mid`, `hi` under the array | going right, then left; a missing target | height of the tree of midpoints |
| BFS | queue | the queue, a visited legend | a node reachable two ways | each node once + each edge once |
| DFS | stack | the stack | a dead end that forces a step back | same as BFS |
| Dijkstra | nearest first | distance table, closed nodes | a distance that improves later | picks from the queue + edges looked at |
| Bellman-Ford | every edge, again | table, round number | a negative edge; a round with no change | rounds × edges |
| Kruskal | cheapest safe edge | sorted edge list | an edge rejected for making a cycle | sorting the edges |
| Hash table | key → slot | the hash arithmetic, the buckets | a collision | how full the buckets are |
| Heap | parent wins | array indices, `2i` and `2i+1` | a parent lookup that rounds down | tree height |
| Balanced trees | keep it short | the rule being broken, highlighted | each fix once, and one that moves the problem up | tree height |

## Worked pattern (binary search)

Real steps, pointers under the array, one narrated round, a silent finish, then a moving
arrow on the code. This scene renders as written.

```python
from manim import *
from sdanim import *

A, TARGET = [3, 8, 12, 19, 24, 31, 37, 45, 52, 60, 71], 45

def search_steps(a, target):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        yield lo, mid, hi
        if a[mid] == target:
            return
        if a[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1

CODE = [(0, "while lo <= hi:"), (1, "mid = (lo + hi) // 2"),
        (1, "if a[mid] == target: return mid"),
        (1, "if a[mid] < target: lo = mid + 1"), (1, "else: hi = mid - 1")]

class BinarySearch(NarratedScene):
    def construct(self):
        steps = list(search_steps(A, TARGET))
        assert A[steps[-1][1]] == TARGET and len(steps) == 4
        self.show_title("Binary search = halve")
        cells = VGroup(*[VGroup(Square(0.9).set_stroke(CYAN, 2.5), mono(str(v), size=24))
                         for v in A]).arrange(RIGHT, buff=0.1).shift(UP * 1.2)
        self.play(FadeIn(cells))

        def pointers(lo, mid, hi):
            at = lambda i, name, c, row: mono(name, c, 20).next_to(cells[i], DOWN, buff=.2 + .35 * row)
            return VGroup(at(lo, "lo", TEAL, 0), at(mid, "mid", AMBER, 1), at(hi, "hi", PINK, 2))

        marks = pointers(*steps[0])
        def show(k, rt):
            lo, mid, hi = steps[k]
            gone = [c for i, c in enumerate(cells) if not lo <= i <= hi]
            new = pointers(lo, mid, hi)
            move = [Transform(m, n) for m, n in zip(marks, new)] if k else [FadeIn(marks)]
            self.play(*move, *[c.animate.set_stroke(opacity=.25).set_fill(opacity=0) if i == 0
                               else c.animate.set_opacity(.25)
                               for g in gone for i, c in enumerate(g)], run_time=rt)

        with self.say("We want forty-five. Check the middle card, thirty-one."):
            show(0, 1)
        with self.say("Too small, so everything to its left is out. Move low past the middle."):
            show(1, 1)
        with self.say("You've seen the loop. Watch it finish."):
            pass
        for k in range(2, len(steps)):        # silent replay: no say()
            show(k, 1)
            self.wait(1.2)
        self.play(cells[steps[-1][1]][0].animate.set_stroke(GREEN, 5))

        code = VGroup(*[mono(t, size=22) for _, t in CODE]).arrange(DOWN, buff=.2, aligned_edge=LEFT)
        for (indent, _), line in zip(CODE, code):
            line.shift(RIGHT * .6 * indent)
        code.move_to(DOWN * 2.1)
        arrow = Arrow(LEFT * .8, ORIGIN, color=RED, buff=0, stroke_width=4)
        arrow.next_to(code, LEFT, buff=.3).match_y(code[0])
        with self.say("Here is the code for what you just watched."):
            self.play(FadeIn(code), FadeIn(arrow))
        with self.say("Find the middle. <bookmark mark='low'/>Too small? Move low. "
                      "<bookmark mark='high'/>Otherwise, move high."):
            self.play(arrow.animate.match_y(code[1]), run_time=.4)
            self.wait_until_bookmark("low")
            self.play(arrow.animate.match_y(code[3]), run_time=.4)
            self.wait_until_bookmark("high")
            self.play(arrow.animate.match_y(code[4]), run_time=.4)
        self.wait(1)
```

## Check before rendering

1. Can you say the algorithm's one word, and does the video say it in the first 20 seconds?
2. Could a viewer run a **different** input by hand afterwards?
3. Does every change to the data have a matching change in the bookkeeping, in the same beat?
4. Is there a silent stretch, and has the full loop been narrated at least once before it?
5. Does the input reach every branch, including a step where nothing changes?
6. Does the code appear after the trace, with something pointing at the current line?
7. Is the cost tied to something the viewer watched being counted?
8. Is there a reason to want this algorithm, and an input that beats it?
