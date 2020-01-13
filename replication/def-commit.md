## Definition: commit

The action commit is to broadcast to all replica about what value is **safe**.

### Commit an instance

In this algorithm we need to ensure two things to be **safe**,
before commit it:

-   What to execute: `a.cmds`.

    To commit `a.cmds`, it is need to populate to `q=F+1`
    replicas,
    because `a.cmds` never changes.

-   and when to execute: `a.aft`.

    `a.aft` have different values on different replicas.
    Thus it requires `Q` replicas to have the identical value to be safe.

    `Q` is fast-quorum.

    TODO need proof of `Q`.

### Commit "a.aft"

Since `a.aft` has `n` indepedent fields:

```
a.aft = {
    0: x,
    1: y,
    ...
}
```

-   If for all `Ri`, `a.aft[Ri]` is safe, `a` is safe.
    Run fast-commit.

-   Otherwise run another round of Accept to 
    make it safe.

### explain: why this reduce conflict. TODO


### safe 

`a` is safe if every `a.aft[Ri]` is safe.

```
       a₁¹    a₁²    a₁³
       |      |      ↓
       |      |      c₁³
       ↓      ↓      ↓
a₀     b₀     c₀     b₀
---    ---    ---    ---    ---
R0     R1     R2     R3     R4
```

```
a₁¹.aft = {b}
a₁².aft = {c}
a₁³.aft = {b, c}
```

Thus `a₁ = {b₀, c₀}` can be committed
