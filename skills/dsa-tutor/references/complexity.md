# Complexity reference

For the tutor while drilling Big-O (stage 4 and the complexity-analysis mode). Use
it to keep derivations honest — push the learner to *derive*, and check their claim
against this rather than reciting it at them.

## The ladder

O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(n³) < O(2ⁿ) < O(n!)

Rough anchors (n up to ~10⁸ ops/sec as a mental budget):
- n ≤ ~10⁶ → O(n) or O(n log n) is fine
- n ≤ ~10⁴–10⁵ → O(n²) may be OK
- n ≤ ~20 → O(2ⁿ) / subset enumeration is fine
- n ≤ ~11 → O(n!) permutations is fine

If a brute force TLEs, the constraint size is the hint for the target class.

## Data-structure operation costs

| Structure | Access | Search | Insert | Delete | Notes |
|---|---|---|---|---|---|
| Array / dynamic array | O(1) | O(n) | O(1) amortized (end) / O(n) (middle) | O(n) | push amortized O(1) via doubling |
| Linked list | O(n) | O(n) | O(1) at a known node | O(1) at a known node | no random access |
| Hash map / set | — | O(1) avg, O(n) worst | O(1) avg | O(1) avg | amortized; collisions/rehash |
| Balanced BST (map/set) | O(log n) | O(log n) | O(log n) | O(log n) | ordered iteration |
| Binary heap | O(1) peek | O(n) | O(log n) | O(log n) pop-extreme | not searchable |
| Stack / queue / deque | O(1) ends | O(n) | O(1) | O(1) | |

## Deriving time

- **Sequential blocks add**: O(a) then O(b) → O(a + b) → dominated by the larger.
- **Nested loops multiply**: outer n × inner m → O(n·m). Watch inner loops that run
  fewer than n times (e.g. only log n, or amortized total n across all iterations —
  two-pointer/sliding-window loops are O(n) *total*, not O(n²)).
- **Recursion → recurrence**, then solve by unrolling or the Master theorem.

### Master theorem
For `T(n) = a·T(n/b) + f(n)` with `f(n) = Θ(n^d)`:
- `d < log_b a` → `T(n) = Θ(n^{log_b a})`   (leaves dominate; e.g. Karatsuba)
- `d = log_b a` → `T(n) = Θ(n^d log n)`      (balanced; e.g. merge sort: a=2,b=2,d=1)
- `d > log_b a` → `T(n) = Θ(n^d)`            (root dominates)

Sanity checks: merge sort `T(n)=2T(n/2)+O(n)` → O(n log n). Binary search
`T(n)=T(n/2)+O(1)` → O(log n). Full binary recursion `T(n)=2T(n-1)+O(1)` → O(2ⁿ)
(naive Fibonacci) — Master theorem doesn't apply here (subtractive, not divide),
unroll it.

### Amortized
Averaged cost per op over a worst-case sequence — not the same as average-case.
- Dynamic array push: O(1) amortized (doubling; occasional O(n) copy spread out).
- Union-find with path compression + union by rank: ~O(α(n)) ≈ O(1) amortized.
- Sliding window / two pointers: each element enters/leaves once → O(n) total even
  though a single step may do variable work.

## Deriving space

Count *everything that grows with input*:
- **Recursion stack** — depth of the call tree. A "no extra space" recursive
  solution is usually O(depth), not O(1). Balanced recursion → O(log n); linear
  recursion → O(n).
- **Output** — if you build and return an array of size n, that's O(n) even if the
  "work" space is O(1). State whether you're counting output.
- **Auxiliary** — the extra memory (hash maps, the merge buffer in merge sort =
  O(n), the recursion stack in quicksort = O(log n) average).

## Common hidden-cost traps

- `x in some_list` is **O(n)**; `x in some_set/dict` is O(1) avg. A loop with a list
  membership check is silently O(n²).
- Building a string with `+=` in a loop can be O(n²) (each concat copies); use a
  list + join.
- Slicing `a[i:j]` copies — O(j−i), not free. Same for many "make a smaller copy
  and recurse" patterns.
- `list.insert(0, x)` / `pop(0)` are O(n); use a deque for O(1) ends.
- Sorting is O(n log n) — if you sort inside a loop, that's a factor you owe.
- Passing large structures by value / re-hashing / re-sorting "just to be safe"
  quietly multiplies the cost.

## Quick reference — canonical solutions

| Problem shape | Optimal | Notes |
|---|---|---|
| Comparison sort | O(n log n) | proven lower bound |
| Search in sorted array | O(log n) | binary search |
| Kth largest | O(n) avg (quickselect) or O(n log k) (heap) | |
| Shortest path, unweighted | O(V + E) | BFS |
| Shortest path, weighted non-negative | O((V+E) log V) | Dijkstra + heap |
| Shortest path, negative edges | O(V·E) | Bellman-Ford |
| MST | O(E log V) | Kruskal / Prim |
| Substring/subarray with a window condition | O(n) | sliding window |
