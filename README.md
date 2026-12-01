# Sloane's honeycomb-cylinder conjectures: a direct proof after Diudea and Zhang et al.

**Authors:** Haobo Ma, Wenlin Zhang

We give a direct proof of N. J. A. Sloane's generating-function conjectures in OEIS A329512 (revision 40, Formula lines 14–16) and A329515 (revision 32, Formula lines 16–18), which follow from torus distance counts of Diudea (2002, Eq. 8) and Zhang, Xu and Yang (2006, §3.2), respectively. Counting the overlap of a planar distance ball with its translate gives, for width m, the distance-r shell size 3r for 1 ≤ r < m, size 3m − floor(m/2) − 1 at r = m, and size 2m thereafter.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24636724](https://doi.org/10.5281/zenodo.24636724)
- Concept DOI: [https://doi.org/10.5281/zenodo.24636723](https://doi.org/10.5281/zenodo.24636723)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [sloane329512](https://mathesis-omega-research.apps.chrono-ai.fun/papers/sloane329512?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Sloane's honeycomb-cylinder conjectures: a direct proof after Diudea and Zhang et al.. Mathesis, version 2. https://doi.org/10.5281/zenodo.24636724

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/13f4288c2940bd2aa4020cec789956b9265769f5/D5/S3/StatisticalMechanics/HoneycombCylinderCoordination.lean#L647) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/13f4288c2940bd2aa4020cec789956b9265769f5/D5/S3/StatisticalMechanics/HoneycombCylinderCoordination.lean#L647) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
