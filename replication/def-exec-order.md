## Definition: exec order

## committed order acyclic

Committed relations may have circle.
Thus we do not use relation to determine execution order.
Instead we use vector `a.aft`


TODO

## Guarantees:

- Execution consistency:
   on every replica.

- Execution linearizability:
    If two instance




## Interfering command:
- `a.aft ⊃ b.aft` : `a → b`
- `a.aft ⊅ b.aft` and `a.aft ⊄ b.aft` : `a ~ b`
- there is no `a` and `b`: `a.aft == b.aft`.
    Because there is at least one replica `a` and `b`

## Non-interfering command:
- `a.aft ⊃ b.aft` : `a → b`
- `a.aft == b.aft`: `a == b`
- `a.aft ⊅ b.aft` and `a.aft ⊄ b.aft` : `a ~ b`

Within the committed graph:

TODO 

-   If `Va > Vb`,
    then `a < b` or `a ~ b`.

    executing `a` aft `b`
    will never break order expectation.


If `Va ~ Vb`,
then `a ~ b`.

executing `a` and `b` in an consistent order
will never break order expectation.

