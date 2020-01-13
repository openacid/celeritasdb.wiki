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
