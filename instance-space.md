
# Definition: instanceID

Here we defines instanceID as `(j, idx, ballot)`.
Which means, instance `a` with `ballot=0` and instance `a` with `ballot=1`
are two different instances.

We write `(jₐ, idxₐ, 0), (jₐ, idxₐ, 1)` as `a₀, a₁` for short.

This significantly reduces the complexity:

-   No more circular dependency(SCC).

    -   Two interfering instances: `a=(j₁, idx₁, ballot₁)` and `b=(j₂, idx₂, ballot₂)`
        have only one simple relationship: **a after b**, or `a → b`.

-   Naturally `a₂ -> a₁ -> a₀`

-   Caution: instance-index order by a same leader do not implies `→`
    replationship anymore.

    E.g. `a₀` is initiated, `b₀` is initiated, then `a` enters Accept-1
    phase(Accept in epaxos) and increment its ballot: `a₁`.
    -   


    In this case, `b₀ → a₀`, `a₁ → a₀`, but **not** `b₀ → a₁`, but `a₁ → b₀`,
    for the fact that `a₁` comes after `b₀` in time.

    ```
           b₀     b₀
    a₀     a₀     a₁
    ----   ----   ----
    t0     t1     t2
    ```

    Their actual order is like this:

    ```
    a₁ ----.
    ↓      |
    b₀     |
    ↓      |
    a₀ ←---'
    ----
    ```

    The rule is simple: no instance(`(replicaID, idx, ballot)`) is allowed to change.
    Any **change** is done by introcuding another instance with higher `ballot`.
    The relationship `a → b` means `a` saw `b` when `a` is created.
    Because every instance is initialized just once.
    Thus `a → b` implies `b` could not have seen `a`.

    Introduce this into distributed enviroment:
    On a replica `a → b` conflict with `b → a`:
    If `a` has seen `b` in a quorum,
    then `b` could not have seen `a` in any quorum.

    Thus there is no circle of `→`.


-   And `a -> b` is transitive:
    `a -> b and b -> c` implies `a -> c`.

-   No more `seq`.

-   No more livelock.



# Garbage

-   After an instance is committed(e.g. `a=(jₐ, idxₐ, ballotₐ)`),
    any instance`(jₐ, idxₐ, b'): b' < ballotₐ` is a garbage and will never be
    used.
