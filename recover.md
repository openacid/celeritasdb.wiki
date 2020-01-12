# recover

##  Recover relations

After Prepare on a quorum:

Assumes the instance to recover is `a`.

The recovery process `P` recovers relations one by one.

For every value of `a`, extract every relations and check them:

For example, `P` saw `a'` depends on `b`, then it tries to decide what
relations may be committed:

There are cases that does not need to recover:

-   If `P` saw the leader of `b`, exit and wait for the leader to commit `b`.

-   If `P` saw a committed value of `a`: broadcast and quit.

-   If `P` saw a Accepted(`ballot=1`) value of `a`: run classic paxos with this
    value.

Thus what does need to recover is that `a` and `b` are both in PreAccept phase.
`P` would see `a₀` or `a₀ and a'`.

To recover relation of `a` and `b`:

The goal is to determine the only possible relation between:
E.g.:

```
a₀ and b₀
a' and b₀
a₀ and b'
a' and b'
```

-   `a₀` and `b₀`:

    -   If `a₀ → b₀` has been seen,
        there wont be a `b₀ → a₀` being seen by `P`.
        Because `a₀ → b₀` can only be built by leader of `a`.

        `a₀ → b₀` is safe to commit.

    -   If no **depends on** relation has been seen,
        the value apears more than Q/2 times is safe to commit.

        Commit the other value as NOOP.

-   `a'` and `b₀`:

    -   The only possible relation is `a' → b₀`, `a' → b₀` is safe to commit
        if it has been seen more than Q/2-1 times.


-   `a'` and `b'`: has no relations, do not need to deal with.

From above, the only conflicting relation is `a' → b₀` and `b₀ → a₀`:

- `a' → b₀` is compatible with leader `a` and leader `b`.

- `b₀ → a₀` is only compatible with leader `a`.

```
a'                   |
↓                    |
b₀      a₀      a₀   |  a₀      b₀
---     ---     ---  |  ---     ---
R0      R1      R2   |  R3      R4
                     |  La      Lb
                     |  down    down
```

Both of them could have been committed.
To solve this, 
we need additional constrains to eliminate one of them:

-   fast-commit only initial value(`a₀`): Thus `a'` is unacceptable.

-   fast-path sends to fast-quorum only: Thus any conflicting values impedes
    fast-commit. None of them could have been committed.

-   fast-commit only when deps are committed. `b₀` is not safe to commit, thus
    `a'` is unacceptable.

## Recover instance

A value of instance `a` is safe to commit only if all deps of this value are safe to commit.

And from the above we see that `a` will never have two value that are both safe
to commit.

If no value of `a` is safe to commit, use NOOP.

Then run classic paxos to recover the value and finally commit it.
