# The Torchbearer

**Student Name:** Luke Files
**Student ID:** 130150641
**Course:** CS 460 – Algorithms | Spring 2026

> This README is your project documentation. Write it the way a developer would document
> their design decisions , bullet points, brief justifications, and concrete examples where
> required. You are not writing an essay. You are explaining what you built and why you built
> it that way. Delete all blockquotes like this one before submitting.

---

## Part 1: Problem Analysis

> Document why this problem is not just a shortest-path problem. Three bullet points, one
> per question. Each bullet should be 1-2 sentences max.

- **Why a single shortest-path run from S is not enough:**
  _We must visit all relics in M._

- **What decision remains after all inter-location costs are known:**
  _We must choose the shortest path from S to T that visits the nodes in M._

- **Why this requires a search over orders (one sentence):**
  _Since we want to find the path to the next node that uses the shortest distance, we want to search through each distance in ascending order._

---

## Part 2: Precomputation Design

### Part 2a: Source Selection

> List the source node types as a bullet list. For each, one-line reason.

| Source Node Type | Why it is a source |
|---|---|
| spawn | _We start here, therefore need the cost to reach the first relic_ |
| relic | _We must pick up all relics before we can exit, and can travel from each relic_ |

### Part 2b: Distance Storage

> Fill in the table. No prose required.

| Property | Your answer |
|---|---|
| Data structure name | _Nested Hash Map_ |
| What the keys represent | _Source nodes and destinations_ |
| What the values represent | _The minimum path cost from a source to a destination_ |
| Lookup time complexity | _O(1)_ |
| Why O(1) lookup is possible | _Hashing has a constant access time regardless of the nodes_ |

### Part 2c: Precomputation Complexity

> State the total complexity and show the arithmetic. Two to three lines max.

- **Number of Dijkstra runs:** $k + 1$
- **Cost per run:** $O((|E| + |V|) \log |V|)$
- **Total complexity:** $O(k \cdot (|E| + |V|) \log |V|)$
- **Justification (one line):** _Dijkstra executes once at the spawn and once at each relic to populate the nested distances._

---

## Part 3: Algorithm Correctness

> Document your understanding of why Dijkstra produces correct distances.
> Bullet points and short sentences throughout. No paragraphs.

### Part 3a: What the Invariant Means

> Two bullets: one for finalized nodes, one for non-finalized nodes.
> Do not copy the invariant text from the spec.

- **For nodes already finalized (in S):**
  _The distance stored in these nodes is guaranteed to be the absolute minimum cost possible from the starting point with no shorter path available._

- **For nodes not yet finalized (not in S):**
  _The current distance represents the best path found so far that only uses finalized nodes as intermediates._

### Part 3b: Why Each Phase Holds

> One to two bullets per phase. Maintenance must mention nonnegative edge weights.

- **Initialization : why the invariant holds before iteration 1:**
  _Only the source nodes is at distance 0 with all others set to infinity, which is true because no other paths have been explored._

- **Maintenance : why finalizing the min-dist node is always correct:**
  _All edge weights are nonnegative integersm any other path to this node with an unfinished vertex would be longer than the current._

- **Termination : what the invariant guarantees when the algorithm ends:**
  _All reachable nodes have been moved into the finalized set, meaning every distance that we store is the true shortest._

### Part 3c: Why This Matters for the Route Planner

> One sentence connecting correct distances to correct routing decisions.

_If the distances in the table are incorrect, the search engine makes sub-optimal routing decisions along the way or might choose a path that causes the torchbearer to run out of fuel._

---

## Part 4: Search Design

### Why Greedy Fails

> State the failure mode. Then give a concrete counter-example using specific node names
> or costs (you may use the illustration example from the spec). Three to five bullets.

- **The failure mode:** _The greedy makes optimal choices that lead to sub-optimal results without backtracking._
- **Counter-example setup:** _A graph where the distance from S to R1 is 5, S to R2 is 10, but R1 to R2 costs 100 and R2 to R1 costs 2._
- **What greedy picks:** _Greedy sees R1 as 5 and picks that, then choosing R2 next because R1 is already discovered for a total cost of 105._
- **What optimal picks:** _The optimal route considers all options and chooses to vistit R2 first at 10, then travels to R1 for a total cost of 12._
- **Why greedy loses:** _Greedy has to choose the 100-cost edge in order to finish the collection of visiting all relics._

### What the Algorithm Must Explore

> One bullet. Must use the word "order."

- _The algorithm must explore every possible order of relic collections to find the path with the minimum fuel cost._

---

## Part 5: State and Search Space

### Part 5a: State Representation

> Document the three components of your search state as a table.
> Variable names here must match exactly what you use in torchbearer.py.

| Component | Variable name in code | Data type | Description |
|---|---|---|---|
| Current location | current_loc | node | the specific node torchbearer is currently at|
| Relics already collected | relics_remanig | set | a set containing the relics yet to be seen |
| Fuel cost so far | cost_so_far | float | the cumulative fuel spent from the spawn to current_loc |

### Part 5b: Data Structure for Visited Relics

> Fill in the table.

| Property | Your answer |
|---|---|
| Data structure chosen | Python Set |
| Operation: check if relic already collected | Time complexity: O(1) |
| Operation: mark a relic as collected | Time complexity: O(1) |
| Operation: unmark a relic (backtrack) | Time complexity: O(1) |
| Why this structure fits | The Python set allows us to efficiently track which relics are left and perform backtracking |

### Part 5c: Worst-Case Search Space

> Two bullets.

- **Worst-case number of orders considered:** _O(k!)._
- **Why:** _With k relics, there are k! possible orders we can look through, assuming we must check every possible._

---

## Part 6: Pruning

### Part 6a: Best-So-Far Tracking

> Three bullets.

- **What is tracked:** _The best variable stores a list where best[0] stores the minimum cost._
- **When it is used:** _At the start of every \_explore call and updated when a cheaper option is found._
- **What it allows the algorithm to skip:** _It skips any path hose cost is greater than the best completed._

### Part 6b: Lower Bound Estimation

> Three bullets.

- **What information is available at the current state:** _The current state has cost\_so\_far and dist\_table for the remaining relics._
- **What the lower bound accounts for:** _The minimum cost to reach the next relic._
- **Why it never overestimates:** _With nonnegative edge weights, the total fuel cost can never be less than the current minimum._

### Part 6c: Pruning Correctness

> One to two bullets. Explain why pruning is safe.

- _As the torchbearer continues, the cost will only increase. If we know that our current cost\_so\_far exceeds best[0], visiting remaining relics cannot result in a lower cost._

---

## References

> Bullet list. If none beyond lecture notes, write that.

- _Lecture Notes_
