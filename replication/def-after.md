## Definition: after

**With two instances `a` and `b`:
`a` after `b`(or `a > b`):
if `a` is after `b` in time**.

From definition, we infer that:

-   On a replica,
    any two instances `a` and `b` must have an `after` relation: `a > b` or `b > a`.

-   When a leader initiates an instance `a`, `a` is after all existent instances.
    Because none of existent instances have an `after` relation with `a`.

    ```
    for x in instance_on_this_repilca:
        update a with `a > x`
    ```

-   When a replica receives PreAccept of `a`,
    it updates `a` to be after
    all those do not have a relation `after` with `a`

    ```
    for x in instance_on_this_repilca:
        if not x > a:
            update a with `a > x`
    ```
