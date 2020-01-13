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
