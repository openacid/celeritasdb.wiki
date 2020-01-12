# Definition: instance

Instance: an internal representation of a client request.

# Definition: instance id

Instance id: `(j, idx)`.

During the life time of an instance, it could have different values(deps).
Values are assigned to different version number.

# Definition instance value id

Define instance value id as `(j, idx, ver)`.

- `j` is the leader replica id that initiates this instance.
- `idx` is the `idx`-th xxx
- `ver` is the instance version number.


Example: value of instance `a` at `ver=0` that depends on `b` and `c`: `a₀ = {→b, →c}`,

> We write instance `(jₐ, idxₐ)` as `a` for short
> and `(jₐ, idxₐ, 1)` as `a₁` for short.


- Only instance leader or recovery process is able to create a new version value.

- When an instance is initiated by its leader, the version is `0`: `a₀`.

- When the leader broadcasts PreAccept request to other replicas, 
    a replica should save the `a₀`.

    If on the replica there are instances `a₀` does not know,
    it creates a temporary value `a'` to save the updated deps.

-   The value chosen for Accept phase has version `1`.

    There are no other versions.
