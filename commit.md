# Commit

> We write `(jₐ, idxₐ, 0), (jₐ, idxₐ, 1)` as `a₀, a₁` for short.

This page contains algorithm from the client initated a request
till the an instance is committed.

Notion: `a depends on b`: `a → b`.

As [instance-space] described,
refined instance is a 3-elts tuple:

```
struct InstanceID {
    replicaID: i64;
    idx: i64;
    ballot: i64;
}

struct Instance {
    ballot: Ballot;
    instID: InstanceID;
    cmds: Vector<Command>;

    // map of replicaID to latest instanceID on it.
    deps: HashMap<i64, InstanceID>;
}

// Requests:

type Accept {
    inst: Instance;
}
```

## Fast-path

When replica `R` received a request, which contains an instance `a`:

Update `a.deps` if `R` has some instance `a` does not know about:

```
a.deps = { max(initDep,
               R.instSpace[replicaID].latest_instance)
           for replicaID, initDep in a.deps
         }

```

Record updated `a` in `R.instSpace` and respond it.

If Leader of a `La` received enough positive replies, go to fast-commit.

Otherwise, go to Accept-1 phase.

### Fast-commit

If all positive replies contains the same `deps` as the initial `a.deps`,
Commit `a` with `ballot=0`.

If there are enough replies with the same `deps` but different from the initial
`a.deps`:

Increment `a.ballot` to 1 in order not break the rule "instance can not be changed".
The commit `a` with `ballot=1`.
Then broadcast commit message to all replicas.

### Accept-1 phase

build an Accept-1 request and send it:

```
for replicaID in a.deps:
    for rep in positiveReplies:
        a.deps[replicaID] = max(a.deps[replicaID], rep[replicaID])
```

When receives enough positive replies,
commit `a` with `ballot=1`, and broadcast.

# Draft Proof

## No circle

If a₀ → b₀ and b₀ → a₀ (e.g. a sees b in Accept-0(PreAccept in epaxos) phase, b.ballot=0; b sees a with ballot=0 too).
and both a₀ b₀ are committed,
there must be another round(e.g. Accept-1(or Accept in epaxos) phase) for at least one of `a` or `b`,
to increase ballot.

Assume b₀ enters Accept-1, leader of `b₀` creates another instance `b₁` and now
`b₀` is abosolutely a garbage.
Then the relationship becomes: b₁ -> a₀(a₀ -> b₀ is discarded).

If both a₀ and b₀ enter Accept-1 phase, the final relationship would be:
b₁ -> a₀ and a₁ -> b₀.
Both of these two are dicarded because a₀ and b₀ are garbage.
In this case, there is no order constrain between `a` and `b`.



[instance-space]: instance-space            "Instance space"
