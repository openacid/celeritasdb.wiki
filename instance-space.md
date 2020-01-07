# Instance space

The entire instance space is a 4d array:

```
R[i][j][idx][ballot]

```

Fields above are defined as follow:

- i: replicaID.
- j: replicaID.
- idx: index of a instance.
- ballot: ballot number.

Explanation:

- `R[i]`: all data on replica `i`
- `R[i][j]`: instances initialized by replica `j` those are stored on replica `i`.
- `R[i][j][idx]`: `idx-th` instance by replica `j`.
- `R[i][j][idx][ballot]`: state of `idx-th` instance when its ballot is `ballot`.


# Definition: instanceID

Here we defines instanceID to be `(j, idx, ballot)`.
Which means, instance `a` of `ballot=0` and instance `a` of `ballot=1`
are two different instances.

We write `(jₐ, idxₐ, 0), (jₐ, idxₐ, 1)` as `a₀, a₁` for short.

This significantly reduces the complexity:

-   No more circular dependency(SCC).

    -   Two interfering instances: `a=(j₁, idx₁, ballot₁)` and `b=(j₂, idx₂, ballot₂)`
        have only one simple relationship: **a after b**, or `a ->  b`.

    -   Naturally a₂ -> a₁ -> a₀

    -   And `a ->  b` is transitive:
        `a -> b and b ->  c` implies `a ->  c`.

-   No more `seq`.

-   No more livelock.

-   Recovery is quite simple then.

-   Proof is quite clean and clear.

# An example of system state

```
          1₃C                   1₃C                   1₃C
     2₁C  1₂               2₁C  1₂               2₁C  1₂
     2₀   1₁               2₀   1₁               2₀   1₁
0₁C  1₀C  1₀          0₁C  1₀C  1₀          0₁C  1₀C  1₀
0₀   0₀C  0₀C         0₀   0₀C  0₀C         0₀   0₀C  0₀C
-------------         -------------         -------------
[0]  [1]  [2]         [0]  [1]  [2]         [0]  [1]  [2]
=============         =============         =============
R[0]                  R[1]                  R[2]
```

-   Instance `R[0][0][0]` has two ballots(0, 1) through its life time,
    and is finally committed at `ballot=1`.

-   Instance `R[0][1][0]` has only 1 ballot(0)
    and is committed at `ballot=0`(fast-commit).

-   Instance `R[0][2][1]` has 4 ballot(`0~3`),
    and is committed at `ballot=3`, which means it is committed by a recovery
    process.

# Garbage

-   After an instance is committed(e.g. `a=(jₐ, idxₐ, ballotₐ)`),
    any instance`(jₐ, idxₐ, b'): b' < ballotₐ` is a garbage and will never be
    used.
