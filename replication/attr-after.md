## Definition: attr-after

An instance has an attribute `after`: `a.aft`.

`a.aft = {x | a > x}`.

On a replica,
define the set of all instances a is after and belongs to `Ri`:
`a.aft[Ri] = {x | x.replicaID == Ri and a > x}`.



Thus `a.aft` is a tuple of `n` elements.
where `n` is number of replicas.





###  Properties of attribute after

By [[prop-after-transitive]],
on a replica:

- `a > b` then `a.aft ⊃ b.aft`

- thus `a.aft ⊂ b.aft` then `a < b` does not hold.

