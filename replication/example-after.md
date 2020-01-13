## Examples of relation after

-   Initially, there are 3 instances `x, y, z`.

    When `a` is initiated on `R0`, `R0` believes it is after all others:
    `a₀ > {x, y, z}`.

    When `b` is initiated on `R1`, `R1` believes it is after all others:
    `b₀ > {x, y, z}`.

    When `c` is initiated on `R2`, `R2` believes it is after all others:
    `c₀ > {x, y, z}`.

    When `d` is initiated on `R0`, `R0` believes it is after all others:
    `d₀ > {a, x, y, z}`.

    ```
    d
    ↓
    a            b            c
    x y z      x y z      x y z
    -----      -----      -----
    R0         R1         R2
    ```

-   When `d` is replicated to `R1`,
    `R1` believes that `d₁¹ > {a, b, x, y, z}`.

    `d₁¹` got a new relation `d₁¹ > b`:

    ```
    d          d
    ↓           ↘
    a            b            c
    x y z      x y z      x y z
    -----      -----      -----
    R0         R1         R2
    ```

-   Then `c` is replicated to `R1`,
    `R1` believes that `c₁¹ > {d, a, b, x, y, z}`.

    `c₁¹` got three new relations `c₁¹ > {b, d, a}`(
    because `R1` believes `d > a` thus `c₁¹ > a`):

    ```
                  .c
                ↙  |
    d          d   |
    ↓           ↘ ↙
    a            b            c
    x y z      x y z      x y z
    -----      -----      -----
    R0         R1         R2
    ```

-   Then `a` is replicated to `R1`,
    `R1` believes that `a₁¹ > {b, x, y, z}`.

    `a₁¹` got only one new relation `a₁¹ > b`:
    `R1` already believes `d₀ > a` because it had received `d₀` from `R0`.
    `c₁¹ > d` thus `c₁¹ > a`.

    ```
                  .c
                ↙  |
    d          d   |
    ↓          ↓↘ ↙
    a          a→b            c
    x y z      x y z      x y z
    -----      -----      -----
    R0         R1         R2
    ```

-   Then `a` is replicated to `R2`,
    `R2` believes that `a₁² > {c, x, y, z}`.

    `a₁²` got one new relation `a₁² > c`

    ```
                  .c
                ↙  |
    d          d   |
    ↓          ↓↘ ↙
    a          a→b        a--→c
    x y z      x y z      x y z
    -----      -----      -----
    R0         R1         R2
    ```

We see that different replicas have their own view of instance relations.
