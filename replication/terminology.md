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
