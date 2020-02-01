# Terminology

- `R0`, `R1` ... or `R[0]`, `R[1]`... : replica.
- `a`, `b` ... : instance.
- `La`, `Lb`: is the leader replica of an instance `a`.

- `F`: number of max allowed failed replica that.
- `n`: number of replicas, `n=2F+1`.
- `q`: classic quorum: `q=F+1`.
- `Q`: fast quorum: `Q=F+⌊q/2⌋`.

- `a₀`: initial value of instance `a`.
- `a₁ⁱ`: updated instance `a` by `R[i]` when it is replicated to replica `R[i]`.
- `a₂`: value of instance `a` some relica believes to be safe.

- `>`: after: `a > b` means `a` is after `b₀`.


# Definition: instance

Instance: an internal representation of a client request.

When discussing instances within a replica,
- `a`, `b` ... : instance.

```
type InstanceID(ReplicaID, i64)

type Instance {

    aft:  Vec<InstanceID>;

    cmds: Vec<Commands>;
    ballot: BallotNum; // ballot number.
}
```

## aft

For instance `a`,
`a.aft` is a set of **instance-ids** that should be executed before `a`.


# Definition instance space

The entire instance space is a 3d array:

```
R[i][j][idx]

```

Fields:

- i: replicaID.
- j: replicaID.
- idx: index of a instance.

Explain:

- `R[i]`: all data on replica `i`
- `R[i][j]`: instances initiated by replica `j` those are stored on replica `i`.
- `R[i][j][idx]`: `idx`-th instance initiated by replica `j`.

## instance space layout


```
|                                                                        |
|                                                                        |
|                                                                        |
|                    c     f             c     f              c    f     |
|              a     b     e       a ¹   b     e ¹      a     b    e     |
|              ----------------    ----------------    ----------------  |
| leader:      [0]   [1]   [2]     [0]   [1]   [2]     [0]   [1]   [2]   |
|              ================    ================    ================  |
| replica:     R[0]                R[1]                R[2]              |
```

We may write `R[0]` as `R0` for short.



# Definition: after

**With two instances `a` and `b`:
`a` after `b`(or `a > b`):
if `a` is after `b` in time**.

`a ≯ b` means `a` is not after `b` in time.

From definition, we infer that:

-   On a replica,
    any two instances `a` and `b` must have an `after` relation: `a > b` or `b > a`.

-   When a leader initiates an instance `a`, `a` is after all existent instances.
    Because none of existent instances have an `after` relation with `a`.

    ```
    for x in instance_on_this_repilca:
        update a with `a > x`
    ```

-   When a replica receives PreAccept of `a`,
    it updates `a` to be after
    all those do not have a relation `after` with `a`

    ```
    for x in instance_on_this_repilca:
        if not x > a:
            update a with `a > x`
    ```



## Examples of relation after

-   Initially, there are 3 instances `x, y, z`.

    When `a` is initiated on `R0`, `R0` believes it is after all others:
    `a₀ > {x, y, z}`.

    When `b` is initiated on `R1`, `R1` believes it is after all others:
    `b₀ > {x, y, z}`.

    When `c` is initiated on `R2`, `R2` believes it is after all others:
    `c₀ > {x, y, z}`.

    When `d` is initiated on `R0`, `R0` believes it is after all others:
    `d₀ > {a, x, y, z}`.

    ```
    d
    ↓
    a            b            c
    x y z      x y z      x y z
    -----      -----      -----
    R0         R1         R2
    ```

-   When `d` is replicated to `R1`,
    `R1` believes that `d₁¹ > {a, b, x, y, z}`.

    `d₁¹` got a new relation `d₁¹ > b`:

    ```
    d          d
    ↓           ↘
    a            b            c
    x y z      x y z      x y z
    -----      -----      -----
    R0         R1         R2
    ```

-   Then `c` is replicated to `R1`,
    `R1` believes that `c₁¹ > {d, a, b, x, y, z}`.

    `c₁¹` got three new relations `c₁¹ > {b, d, a}`(
    because `R1` believes `d > a` thus `c₁¹ > a`):

    ```
                  .c
                ↙  |
    d          d   |
    ↓           ↘ ↙
    a            b            c
    x y z      x y z      x y z
    -----      -----      -----
    R0         R1         R2
    ```

-   Then `a` is replicated to `R1`,
    `R1` believes that `a₁¹ > {b, x, y, z}`.

    `a₁¹` got only one new relation `a₁¹ > b`:
    `R1` already believes `d₀ > a` because it had received `d₀` from `R0`.
    `c₁¹ > d` thus `c₁¹ > a`.

    ```
                  .c
                ↙  |
    d          d   |
    ↓          ↓↘ ↙
    a          a→b            c
    x y z      x y z      x y z
    -----      -----      -----
    R0         R1         R2
    ```

-   Then `a` is replicated to `R2`,
    `R2` believes that `a₁² > {c, x, y, z}`.

    `a₁²` got one new relation `a₁² > c`

    ```
                  .c
                ↙  |
    d          d   |
    ↓          ↓↘ ↙
    a          a→b        a--→c
    x y z      x y z      x y z
    -----      -----      -----
    R0         R1         R2
    ```

We see that different replicas have their own view of instance relations.

## Property: antisymmetric

From the [[def-after]]:

- On a replica,
    If `a > b` has been seen, then `b > a` does not hold.

- On a replica,
    `a > a` never holds.


## Property: transitivity

From [[def-after]]:
on a replica, 
`a > b` and `b > c` implies `a > c`.


# Definition: attr-after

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


# Definition: safe

Some value(e.g. an instance or a relation or something else)
is **safe** if:
it has been populated to enough replicas
so that no process(command leader or recovery process) would never choose other
value for it to commit.


# Definition: commit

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

## Proof: all replica have the same view of committed instance


There is only one value could be chosen as safe.

∴ finally an instance is committed the same value on all replias.

∴ All replicas have the same set of instances.

## Procedure: commit

### Fast path

Leader: 

1. Initiate instance `a`

    build `a.aft`.

    ```
    for x in instance_on_this_repilca:
        Lx = leaderOf(x)
        a.aft[Lx] = max(x, a.aft[Lx])
    ```

2. PreAccept `a` to replicas

3. Handle PreAcceptReply

    If all 


Non-leader replicas:

1. Handle-PreAccept

    update `a.aft'`

    ```
    for x in instance_on_this_repilca:
        Lx = leaderOf(x)
        if not x.aft[Lx] > a:
            a.aft[Lx] = max(x, a.aft[Lx])
    TODO must be committed
    ```

2. Response PreAcceptReply


### Slow path

Leader: 

1. Choose `a.aft`

2. Send Accept to replicas

3. Handle AcceptReply


Non-leader replicas:

1. Handle Accept


### Commit



# Definition: exec order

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


# Execution

Guarantees:

- Consistency: execution order must be the same on all replicas.

- Every instance must be executed in finite time.

- If there is `x: a > x` then `x` must be executed before `a`


```
        a      b
          ↘ ↙   ~
     c  ~  d  ~  e
      ↘   ↙ ↘
        f    g
```



Find the largest set of instances in which there is not an instance **after**
an unexecuted one.

```
fn exec(insts):
    if exists(x, a | a ∈ insts
                  && not x ∈ insts
                  && a ▷ x):
        exec([x])

    if exists(x, a | a ∈ insts
                  && not x ∈ insts
                  && a ~ x):
        exec(insts + [x])
        return

    sort(insts)
    for x in insts:
        do_exec(x)

```

Pick up an instance `x` and run `exec([x])`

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
