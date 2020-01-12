# Definition instance space

The entire instance space is a 4d array:

```
R[i][j][idx][ver]

```

Fields:

- i: replicaID.
- j: replicaID.
- idx: index of a instance.
- ver: instance version number.

Explanation:

- `R[i]`: all data on replica `i`
- `R[i][j]`: instances initiated by replica `j` those are stored on replica `i`.
- `R[i][j][idx]`: `idx`-th instance by replica `j`.
- `R[i][j][idx][ver]`: value of `idx`-th instance of version `ver`.

## instance space layout

In a replica, there are two columns for every leader:

- The instance column
- and the instance value column.

New created instance is appended to instance column
and new created instance value is appended to instance value column.


```
|                 instance value column                                              |
|                 |                                                                  |
| instance column |                                                                  |
|              |  |        2₀                                                        |
|              |  |        1₁C                                                       |
|              |  ↓     2  0₁C      1₁C                                              |
|              ↓  0₁C   1  1₀    1  1₀                                               |
|              0  0₀    0  0₀    0  0₀C                                              |
|              ------------------------         -------------         -------------  |
| leader:      [0]      [1]      [2]            [0]  [1]  [2]         [0]  [1]  [2]  |
|              ========================         =============         =============  |
| replica:     R[0]                             R[1]                  R[2]           |
```

-   Instance `R[0][0][0]` has two version:`0` and `1` during its life time,
    and is finally committed at `ver=1`(marked with `C`).

-   Instance `R[0][2][0]` has only 1 version:`0`
    and is committed at `ver=0`(fast-commit).

-   Instance `R[0][2][1]` has 4 ver(`0~3`),
    and is committed at `ver=3`, which means it is committed by a recovery
    process.
