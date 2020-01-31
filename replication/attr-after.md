## Definition: attr-after

An instance has an attribute `after`: `a.aft`.

On a replica:
`a.aft` is all instances that `a` is after:
`a.aft = {x | a > x}`.

And `a.aft` is split into `n` subset, 
where `n` is number of replicas.
Every subset contains only instances from `Ri`:
`a.aft[Ri] = {x | x.replicaID == Ri and a > x}`.

###  Properties of attribute after

By [[prop-after-transitive]],
on a replica:

- `a > b` then `a.aft ⊃ b.aft`

- thus `a.aft ⊂ b.aft` then `a < b` does not hold.


### Implementation

`a.aft[i]` stores only the max instance id in it,
because an instance is **after** all preceding instances.
