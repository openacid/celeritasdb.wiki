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
