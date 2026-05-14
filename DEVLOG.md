# Development Log – The Torchbearer

**Student Name:** Luke Files
**Student ID:** 130150641

> Instructions: Write at least four dated entries. Required entry types are marked below.
> Two to five sentences per entry is sufficient. Write entries as you go, not all in one
> sitting. Graders check that entries reflect genuine work across multiple sessions.
> Delete all blockquotes before submitting.

---

## Entry 1 – [05/07/2026]: Initial Plan

> Required. Write this before writing any code. Describe your plan: what you will
> implement first, what parts you expect to be difficult, and how you plan to test.

NOTE: the commit dates and DEVLOG dates do not line up. I currently use a VPN for my
job that has heavy DNS filtering, including blocking github. I regularly switch between
workflows of work and school, so resulted to storing the files locally. I wanted to note
this and make it clear so that it does not look like I am lying about the dates or miss points
for a personal error that I had, rather than appearing to be deceitful in the pushes.

Looking over torchbearer.py and the instructions for this project, I plant to
incrememntally add specific functions, as well as add consistent logs to know that
each helper function works efficiently it's individual goal. The first step I will
take is refreshing myself on how to best utilize the different data types in Python,
and then using those to build an accurate structure and outline for each.

---

## Entry 2 – [05/10/2026]: Incorrect source selection

> Required. At least one entry must describe a bug, wrong assumption, or design change
> you encountered. Describe what went wrong and how you resolved it.

Upon adding some test print lines, I realized that my initial logic for select_sources was
inaccurate. I found that I added all relic nodes, but omitted the spawn node. The search algorithm
will need to know the first location and the cost from the spawn to the frst relic node. With
Dijkstra never running from the spawn, an entry would be missing from my nested hash map that
would cause the torchbearer to never take a step. The resolution was to add this node to the list.

---

## Entry 3 – [05/11/2026]: Filled out README, did some time complexity research

I worked this evening to fill out the README for parts 2 and 3. Part of this process involved
revisiting lecture notes to find the outline of computing the time complexity for this task.

---

## Entry 4 – [05/14/2026]: Post-Implementation Reflection

> Required. Written after your implementation is complete. Describe what you would
> change or improve given more time.

_Given more time, I would work to implement dynamic programming principles and have the search re-explore states multiple times via different paths. I could aso improve the pruning tactic. Rather than just doing a "best so far" check, I could improve the lower bound estimation through a minimum spanning tree._

---

## Final Entry – [05/14/2026]: Time Estimate

> Required. Estimate minutes spent per part. Honesty is expected; accuracy is not graded.

| Part | Estimated Hours |
|---|---|
| Part 1: Problem Analysis | 20 |
| Part 2: Precomputation Design | 90 |
| Part 3: Algorithm Correctness | 30 |
| Part 4: Search Design | 20 |
| Part 5: State and Search Space | 60 |
| Part 6: Pruning | 45 |
| Part 7: Implementation | 30 |
| README and DEVLOG writing | 60 |
| **Total** | 355 mins, ~6 hours|
