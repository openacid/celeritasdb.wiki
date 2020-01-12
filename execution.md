# Execution


We assign execution-seq to every instance to determine execution order:

For an instance `a`,
`afterset = {x | a ▷ x}`
`eqset = {x | a ~ x}`

```
if afterset is not empty:
    a.eseq = max([x.eseq | x in afterset]) + 1
elseif eqset is not empty:
    a.eseq = max([x.eseq | x in eqset])
else:
    a.eseq = 0
```

After assigned a `eseq` to every instance,
we sort instances by `(x.eseq, x.leader)` and then execute them.
