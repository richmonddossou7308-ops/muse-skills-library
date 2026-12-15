# Technique recognition guide

For the tutor's own recall while working stage 2 (which technique fits). Use it to
ask the *right leading question* and, when the learner is genuinely blank, to name
the technique worth trying — never to dump this list on them. The transferable
skill is the learner recognizing the cue themselves, so lead with the cue.

## Quick recognition table

| Cue in the problem | Reach for | Why |
|---|---|---|
| Pair/triple summing to a target in a **sorted** array | two pointers | move ends inward, prune by comparison |
| Reverse / partition / compare from both ends, in place | two pointers | O(1) space, one pass |
| Longest/shortest **contiguous** subarray/substring under a running condition | sliding window | grow/shrink a window instead of re-scanning |
| "At most K distinct", "no repeats", "sum ≤ target" over a window | sliding window | maintain the invariant as the window moves |
| Kth largest/smallest, or repeatedly need the current min/max | heap | O(log n) push/pop of the extreme |
| Merge K sorted lists/streams | heap | keep the K fronts, pop smallest |
| Matching/nesting, undo, "most recent unmatched" | stack | LIFO mirrors nesting |
| Next greater/smaller element to the left/right | monotonic stack | pop while the invariant breaks |
| O(1) membership, seen-before, counts, complement lookup | hash set/map | trade space for constant-time lookup |
| Shortest path / min steps in an **unweighted** grid or graph | BFS | first time you reach a node is via a shortest path |
| Explore all paths, connectivity, flood fill, permutations/subsets | DFS / backtracking | dive, then undo the choice |
| Search a **sorted** array, or the smallest value satisfying a monotonic predicate | binary search (incl. "on the answer") | halve the search space each step |
| Count ways / optimize over choices with **overlapping subproblems** | DP | solve each subproblem once, reuse |
| Locally optimal choice is provably globally optimal (intervals, scheduling) | greedy | sort, then take/skip by a rule |
| Dynamic connectivity, grouping, cycle in an **undirected** graph | union-find (DSU) | near-O(1) union/find with path compression |
| Many range-sum / range-count queries | prefix sums | precompute once, answer in O(1) |
| Ordering under prerequisites, a DAG | topological sort | Kahn's (in-degrees) or DFS post-order |

## Per-technique notes

Each entry: *fits when · key idea · typical cost · common trap · a leading question.*

### Two pointers
Fits a sorted array where a pair/window relationship prunes work. Key idea: two
indices moving toward or with each other, deciding which to advance from a
comparison. O(n) time, O(1) space. Trap: proving *why* advancing one pointer never
skips the answer. Ask: "Given the ends you're looking at, which pointer can you
move while being certain you haven't skipped a better pair?"

### Sliding window
Fits contiguous subarray/substring problems with a monotone-ish condition as the
window grows/shrinks. Key idea: expand the right edge; when the invariant breaks,
pull the left edge until it holds; track the best. O(n). Trap: the shrink
condition, and how you check membership fast (usually a hash map of counts). Ask:
"When the next character would break your window's condition, what's the move?"

### Heap (priority queue)
Fits "top/kth" and repeated-extreme-of-a-changing-set. Key idea: a binary heap
gives O(log n) push and pop-extreme. O(n log k) for kth-largest with a size-k heap.
Trap: min- vs max-heap direction; forgetting you only need size k. Ask: "What do
you need *fast* here — the current smallest? how often, and does the set change?"

### Stack
Fits nesting/matching/most-recent. Key idea: push open/candidates, pop on match.
O(n). Monotonic variant: keep the stack increasing/decreasing, pop while the new
element violates it — solves next-greater/smaller in O(n). Trap: what exactly you
store (index vs value). Ask: "When you hit this element, which earlier one does it
resolve — and is it always the most recent?"

### Hash set / map
Fits membership, dedup, counting, complement lookup. Key idea: O(1) average
lookup, trading space. Trap: worst-case O(n) on collisions; unhashable/mutable
keys; the amortized caveat. Ask: "What are you re-scanning to check, and could you
remember it so the check is instant?"

### BFS
Fits shortest path / fewest steps in an unweighted graph or grid. Key idea: a
queue expands nodes in distance order, so the first arrival at a node is a shortest
path. O(V + E). Trap: mark visited *on enqueue*, not dequeue, or you revisit. Ask:
"If you expanded every cell 1 step away before any cell 2 steps away, what would
the first arrival at the exit tell you?"

### DFS / backtracking
Fits enumerating paths/subsets/permutations, connectivity, flood fill. Key idea:
choose → recurse → undo (backtrack). O(branching^depth) for search; O(V+E) for
graph traversal. Trap: forgetting to undo state; missing the base case; visited
set for graphs. Ask: "What's one choice at this step, and what state do you have
to restore after trying it?"

### Binary search
Fits a sorted array, or *any* monotonic predicate — "smallest x that works"
(binary search on the answer). Key idea: halve the range while the invariant holds.
O(log n). Trap: loop-termination and the mid±1 updates (the half-open convention
keeps this consistent); off-by-one. Ask: "Is there a value where everything below
fails and everything above works? Can you test the midpoint?"

### Dynamic programming
Fits counting/optimizing with **overlapping subproblems + optimal substructure**.
Key idea: define the subproblem, write the recurrence, memoize (top-down) or
tabulate (bottom-up). Cost = (#states) × (work per state). Trap: an unclear state
definition; missing base cases; no overlap (then it's plain divide-and-conquer,
DP buys nothing). Ask: "What's the smallest piece of this you'd solve, and does the
same piece show up more than once?"

### Greedy
Fits when a local rule is provably globally optimal — interval scheduling, Huffman,
some coin systems. Key idea: sort by the right key, then take/skip greedily. Often
O(n log n) for the sort. Trap: assuming greedy works without an exchange argument;
many problems that *look* greedy need DP. Ask: "Can you argue that taking this one
now never blocks a better overall answer?"

### Union-find (DSU)
Fits dynamic connectivity, grouping, cycle detection in undirected graphs. Key
idea: union by rank + path compression → near-O(1) amortized. Trap: forgetting path
compression (then it degrades). Ask: "Do you just need to know *whether* two things
are connected, and to keep merging groups?"

### Prefix sums / difference arrays
Fits many range-sum or range-update queries. Key idea: precompute cumulative sums
once (O(n)); each range query is O(1). Trap: off-by-one on the inclusive/exclusive
bounds. Ask: "You're re-summing overlapping ranges — could you precompute totals up
to each index?"

### Topological sort
Fits ordering under prerequisites over a DAG. Key idea: Kahn's algorithm (repeatedly
remove a zero in-degree node) or DFS post-order reversed. O(V + E). Trap: a cycle
means no valid order — detect it (in Kahn's, not all nodes get emitted). Ask: "What
can you do *first* — something with no unmet prerequisite?"
