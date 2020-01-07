# Execution

> We write `(jₐ, idxₐ, 0), (jₐ, idxₐ, 1)` as `a₀, a₁` for short.

Example:

```
|   d   |
b   |   e
|   c   |
a   |   |
|   |   f
----------
R1  R2  R3
```

1. Find all oldest committed instances `O = (a, c, f)`.

1. Remove instances those depends on some **committed** and **non-garbage**
   instance.

   The set `O₁` left has no `depends on` relationship.

1. Find a sub set `O₂` so that every instance in `O₂` interferes with each
   other.

   Execute the one in `O₂` with the smallest `replicaID`.

   Repeat this step util all sub set are scaned.

1. Repeat from step 1.
