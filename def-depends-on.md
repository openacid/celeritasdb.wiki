# Definition: depends on

**depends on** is a relation between instance values, not instances.

When instance value `a₀` is created by a leader replica,
it depends on **all instance values** on this replica:
`a₀ = {→bᵦ₁, →cᵦ₂ ...}`
includes **non-intefering** instances too.


When instance value `a₀` is broadcasted to other replicas,
other replicas just accept `a₀`.

If on a replica there is some instance value `vₓ` not in `a₀`, 
build a new instance value for `a`: `a' = a₀ ∪ {→vₓ₁, →vₓ₂ ...}`.

Because an instance value `aᵦ` establishes its dependencies when it is created
and never changes,
`aᵦ₁ → bᵦ₂` implies `aᵦ₁` is definitely after `bᵦ₂` in time.



## One-way-dep

- Any set of initial values `a₀, b₀, c₀...` does not form a circle.

- No committed instance values forms a circle either.
  It is correct. but I do not have time to write it down. TODO here by xp.

<!-- On a replica, if all present instance values do not have a `→` circle( -->
<!-- e.g. `aᵦ₁ → bᵦ₂ ... → cᵦ₃ → aᵦ₁`), -->
<!-- a new create instance value `vₓ`does form a circle, -->
<!-- because no instance value depends on `vₓ`. -->

<!-- Thus on any replica at any time, `→` relation is always antisymmetric: -->
<!-- `aᵦ₁ → bᵦ₂` implies that `bᵦ₂ → aᵦ₁` does not hold. -->

<!-- QED. -->


## Commit

For an instance `a`,
when one of its value(`aᵦ`) becomes safe:
populates to enough replicas thus forms a quorum(fast or classic),
it commits this value.

Because a safe value can always be finally committed,
all replicas have the same view of committed values.

QED.


<!-- ## One-way-dep -->

<!-- A replica `R` accepts either `a → b` or `b → a`, but not both. -->
<!-- Assumes `R` accepts `a → b`: -->

<!-- - `R` accepts `a → b` from leader of `a`: `a` is initiated on its leader `La` -->
<!-- when `b` already exists on `La`. -->
<!-- When `La` broadcast `a` with the information that **`a` is after `b`** and every -->
<!-- replica receives it also accept that **`a` is after `b`**. -->

<!-- - `R` accepts `b` without `b → a`, then accepts `a` with or without `a → b`. -->
<!--     It receives `b` first thus it accepts the fact that **`a` is after `b`**. -->

<!-- - `R` accepts `b` with `b → a`, then it wont receive `a` with `a → b`, because of [One-way-initial-dep]. -->

<!-- QED. -->



<!-- If `a → b` is written to a quorum then `a ▷ b` -->

<!-- Because of [One-way-dep],  -->
<!-- `a → b` and `b → a` can not both form a quorum. -->

<!-- QED. -->

<!-- `aᵦ₁, bᵦ₂, cᵦ₃... ` does not form a circle on their leader. -->

<!-- `aᵦ₁, bᵦ₂, cᵦ₃... ` there must be one instance increment its ballot and makes a -->
<!-- new instance. -->
<!-- Thus there is no circle. -->



<!-- For two intefering **PreAccept** phase instances `a ~ b`,  -->
<!-- `a depends on b` or `a → b` if one of them is satisfied: -->

<!-- - `a` is seen by a replica `R` after `b` has been seen by `R`. -->

<!-- - A replica is informed that `a → b`(by receiving a PreAccept request). -->


<!-- On a replica two **PreAccept** phase instance has only one `→` relation: -->
<!-- `a → b` or `b → a`, -->
<!-- but not `a ↔ b`. -->




<!-- - When the leader of `a` initiates `a`, -->
<!--     `b` already exists on it. -->

<!--     ``` -->
<!--     t0:  -->

<!--     |  |  b -->
<!--     ------- -->
<!--     Leader of a  -->

<!--     t1:  -->

<!--     a ----. -->
<!--     |     ↓ -->
<!--     |  |  b -->
<!--     ------- -->
<!--     Leader of a  -->
<!--     ``` -->


<!-- - A replica is  PreAccept request that contains `a → b`. -->

<!-- - A replica receives `b` without `a` in `b.deps`, and `a` does not exist on this -->
<!--     replica. -->


<!-- For an instance `a'` not in **PreAccept** phase( **Accepted** or **Committed** ),  -->
<!-- `a' → b` if `a` -->

<!-- [One-way-initial-dep]: #One-way-initial-dep -->
<!-- [One-way-dep]:          #One-way-dep -->
