
### Proof: finite steps

The number of steps this algo takes to find a vertex to remove is finite.

Proof:

mean cycle size is finite:
一个环的形成要求: `a₀ → a₁ → a₂ ... aᵢ → a₀`
对`aᵢ, aᵢ₊₁`, 假设产生`aᵢ ←  aᵢ₊₁`的概率是p, `aᵢ.seq <  aᵢ₊₁.seq` 的概率是0.5
则`aᵢ → aᵢ₊₁`或`aᵢ.seq > aᵢ₊₁.seq`的概率是k=1-0.5p
形成一个长度为n的环的几率是kⁿ=(1-0.5p)ⁿ
平均换的长度为`1 k + 2 k² + ...` = `k/(1-k)²`
假设p=0.5, 平均环长度是`c = 12`.

All walking from `V₀ᵢ` always walks to `e₀ᵢ` then walks along one of the outgoing
edges
from `e₀ᵢ`.
Thus further walking is just like walking among `{e₀ᵢ}`, except there are
multiple edges between two vertices, and a vertex has edges pointing to itself.

Assumes `e₀ᵢ` only has finite number(`k` at most) of outgoing edges.
When all of its edges are remove the total number of edges removed is finite:
first round: `n = c`
second: `n = n * c`
...
`n = cᵏ`


Edges in `Eⱼ(G)` splits the `G.vertices` into groups:
A group `V₀ᵢ` is set of all vertices that a walk from it will remove `e₀ᵢ`:
`V₀ᵢ = {x ∈ G.vertices | e₀ᵢ ∈ rmSeq(G, x)}` for every `e₀ᵢ ∈ E₀(G)`.
`V₁ᵢ = {x ∈ G.vertices | e₁ᵢ ∈ rmSeq(G, x)}` for every `e₁ᵢ ∈ E₁(G)`.
...


After removing an edge `e₀ᵢ = (x, y)`,
if the further walking go back to `V₀ᵢ`, the next edge to remove also sources
from `x`, because the walking path is fixed and `x` has the smallest `seq`.

∴ (1): If the walking involves only one group, it keeps removing edges from
exactly one vertex.

If the further walking goes to another group, it actually unions multiple
groups into one. E.g., if it walks to `V₀ⱼ` from `e₀ᵢ`, further walking from a vertex in either `V₀ᵢ` or `V₀ⱼ` will always go to `e₀ⱼ`.

Assumes the `seq` of all reachable vertices from `x` only spans a finite
range(from the assumption that an instance will be committed in finite time, by its leader or by a recovery), (2): the number of groups that have a vertex with `seq` in a finite range is also finite:

With given finite value `a, b`:
`|{x | a < x.seq < b}|` is finite.
`|{g | ∃x ∈ g, a < x.seq < b}|` is finite.


Define the max `seq` of 
Assumes that the max span of `seq` of all reachable vertices from a
vertex is `r = max({max({y.seq | ∃(x, y) ∈ G}) - min({y.seq | ∃(x, y) ∈ G}) | x ∈ G})`.
The max number of vertices that have a `seq` in range `r` is `k`:

∴ After unioning `k` groups, the walking always goes back to a same
group. Thus from (1) and (2), this algo keeps removing edges from exactly one vertex. Finally this vertex will be removed and executed, in finite steps.

QED.

Example is shown in the following digraph:
A walking starts from `8` will go back to V₀₀ after removing the first edge `(1, 2)`.
A walking starts from `7` will union `V₀₁` and `V₀₂` after removing edge `(3, 4)`.

```
     .→ 8 ←--.       7 ←----------.
     |  ↓    |       ↓            |
     |  2    '-----→ 4      .→ 6  |
     |  ↕            ↕      |  ↕  |
     `- 1            3 -----'  5 -'
       ---          ---       ---
       V₀₀          V₀₁       V₀₂
       e₀₀=(1,2)    e₀₁=(3,4) e₀₂=(5,6)
       ---          -------------
       V₁₀          V₁₁ = V₀₁ ∪ V₀₂
       e₁₀=(1,8)    e₁₁=(3,6)
```
