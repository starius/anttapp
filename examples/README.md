# Complete AnTT companions

`src/Lib.antt` contains complete definitions and proofs corresponding to the reading examples. These are checked without holes or permitted axioms by `tools/check-examples.py`. The native natural-number extension is explicitly enabled.

| Course topic | Companion declarations |
|---|---|
| Equality and numerical assumptions | `claim`, `name-example`, `small-to-larger`, `chain` |
| Combining evidence | `both`, `either`, `witness`, `larger-witness`, `both-directions` |
| Lists and Boolean choices | `list-length`, `list-lookup`, `list-absent`, `list-append`, `test`, `choice` |
| Small definitions | `larger`, `Bounded`, `firstOrZero` |
| Recursive definitions | `count`, `Below`, `below` |
| Invariants and views | `Span`, `get-order`, `Set`, `Adds` |
| Omitted guarantees | `adds-with-unconstrained-size`, `impossible-premise` |
| Context and small proofs | The module parameter example, `keepEvidence`, `same`, `apply` |

The set companion deliberately supplies `size = 999` while satisfying `Adds`. This demonstrates that the predicate constrains membership and leaves size open. It is a checked example about the stated predicate, not a claim that a particular Rattle implementation returns this model.

The app also displays fragments of Rattle contracts and generated goal contexts. The fragments are intended for reading in the surrounding lesson context. They are not standalone programs. AnTT checks the companion terms and their types, while the course’s prose and question interpretations also require editorial review.
