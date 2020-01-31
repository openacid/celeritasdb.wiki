# recover

Assumes:

- The instance to recover is `a`.
- The leader of `a` `La` is `R0`
- The recovery process is `P`(`P != R0`).

## Cases not need to recover:

After Preparing on a quorum(`F+1`):

-   If `P` saw `R0`, exit and wait for `R0` to commit `a`.

-   If `P` saw a committed `a`: broadcast and quit.

-   If `P` saw `a` with `ballot>0`: run classic paxos with this
    value and quit.

[rec](#recover)

∴ `P` only need to recover if it saw only PreAccept phase `a`.

What `P` need to do is
to choose value of `a.aft` that could have been committed on fast-path.
`P` tries to choose a value for `a.aft[0]`, `a.aft[1]` ... one by one.

Assumes we start to recover `a.aft[1]`.

> `a.aft[0]` is will never change thus do not need to recover it.

## Fast-commit requires all seen deps are committed.

**Assumes fast-commit is allowed only when all deps are safe**.
Not necessary to be **committed**.

## Recover one relation

After Prepare, 
`P` could see different values of `a.aft[1]` from different replicas:
`x`, `y` ...

Assumes that `x > y` and leader of `x`, `y` is `R1`.

- Define `Nx` to be the the number of PrepareReply with `a.aft[1] == x`.
- Define `Ny` to be the the number of PrepareReply with `a.aft[1] == y`.
- ...

```
       x     ...    a.aft[1]=x    a.aft[1]=y
       y
a      z
---    ---   ...    ---           ---
R0     R1    ...    R2
```

### Case-1: `R1` is unreachable, two possibly committed value of `a.aft[1]`.

E.g.:

```
        x | a→x   a     a 
        ↓ |   ↓   |     |
a       y |   y   '→y   '→y
---   --- | ---   ---   ---
R0    R1  | R2    R3    R4
La    Lb
down  down
```

With this situation, there are at most two values that could have been committed
on fast-path.

Lemma:

-   `R1` must not have `x > a`
    Because `a.aft[1] = x` has been seen, which means initially, `x > a` is not on `R1`.
    But it could have `a > x`.

-   `R0` must not have `a > x`.
    Because `a.aft[1] = y` has been seen.
    But `R0` could have `a > y`.


There are `F + Nx` replicas
accepted or could have accepted `a.aft[1] = x`.
`F` unreached replicas plus `Nx`.

There are `F -1 + Ny` replicas
accepted or could have accepted `a.aft[1] = y`.
`F` unreached replicas except `R1` plus `Ny`.

If both of these values archieves fast-quorum(`F + ⌊(F+1)/2⌋)`), it requires:

- `Nx >= ⌊(F+1)/2⌋`
- `Ny >= ⌊(F+1)/2⌋ + 1`
- `Nx + Ny <= F + 1`

Thus if `F=2k` there could be two value possibly committed on fast-path.

E.g.:

- `R0, R1, R2` could have formed a fast-quorum for `a.aft[1] = x`. 
- `R0, R3, R4` could have formed a fast-quorum for `a.aft[1] = y`.

#### But `x` could not have been committed with `x ≯ a`(`x ≯ a` means `a` is not included in `x.aft`):

There are `F - 1 + Nx` replicas accepts `x ≯ a`:
`F` unreached replicas except `R0`, plus `Nx`.

∴ If `x` is committed, it must be committed with `x > a`.
   But on all of the `Nx` replicas, `a` is not in `x.aft`.

∴ `a` did not see a committed value of `x`.

∴ `a.aft[1] == x` can not be committed on fast-path.


### Case-2: `R1` is unreachable, only one possibly committed value of `a.aft[1]`.

Choose the only value to commit `a.aft[1]`.


### Case-3: `R1` is reached.

E.g.:

```
     |   x  a→x   a   |   
     |   ↓    ↓   |   |   
a    |   y    y   '→y |   
---  | ---  ---   --- |  ---
R0   | R1   R2    R3  |  R4
La     Lb
down                     down
```

If `x` is committed, 

- If `x ≯ a`, then only `a.aft[1] == x` can be committed.
    Because if `a.aft[1] == y` is committed, `a` and `x` has no relation, which is
    impossible.

- If `x > a`, then `a.aft[1] == x` can not be committed.
    Because on `R2` `x` does not have `x > a`, this is not a committed value of
    `x`.

If `x` is not committed, wait until it is committed.

Continue repeat these step on `a.aft[1] == y` to choose a value.



## Summary of recovery algorithm

- To choose `a.aft[i]`:

    - If `R[i]` is unreached by `P`, choose the value with the most count.

    - if `R[i]` is reached by `P`, wait for all instance `a.aft[i]` to be committed.
        Then choose the max instance `x` that has a relation `x < a`.

- Repeat until all `a.aft[i]` is determined.

    If a `a.aft[i]` has not value that could have been commmitted.
    Choosing any reasonable value for it is OK.

    Run class paxos to commit `a`.
