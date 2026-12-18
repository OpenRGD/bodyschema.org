# BS-02A.0 — Offline smoke harness

**Engineering candidate. Smoke only; full SYN-01 study and independent review HOLD.**

The five tiny cases here were independently specified for conformance, not generated from the 224-block candidate study. There is deliberately no full-grid generator, run mode, scientific decision or physics simulator. The configured study thresholds are not hardware parameters. No actual evidence, motor action or network service is consumed by the harness. Dependency acquisition for the optional PR CI uses public source checkouts and the original upstream Python test requirement; tests themselves use local fixtures.

## Data flow

- `smoke_fixtures.py` constructs visible and scorer-only packets with disjoint fixture source IDs and exact content commitments.
- `smoke_contract.py` validates bounded, closed visible fields, phase identity, hashes and native non-authority flags. These are local smoke input checks, not owner admission or a wire schema.
- `owner_pins.py` checks the existing actual PROPRIO checkout, exact commit and imported file blobs. `smoke_predict.py` uses its native fit and predict APIs in a separate subprocess, receiving visible JSON only. No generator truth, reference availability or endpoint in its arguments or input; no replacement estimator, disabled owner guards or real native source. Public fixture source is inspectable; not a security sandbox, blind custody or preregistration.
- `smoke_score.py` separately evaluates exact rational illustrative losses, missing-reference bounds, coverage, common-row error and research-only proposal classification, preserving native output. No ERROR becomes an abstention.
- `run_smoke.py` only runs fixed smoke cases and writes a new local JSON receipt. No arbitrary study input or full-grid option.

## Reproduce locally

Use an isolated Python 3.10 or 3.12 environment. Acquire the exact public PROPRIO source in a separate clean checkout (pin below), with LF bytes; install its unchanged `requirements-test.txt` (jsonschema 4.23.0) into that environment. No copies of upstream algorithms or schema files in BodySchema. The package source checks fail closed if modified. From repository root (Bash):

    git -c core.autocrlf=false clone https://github.com/OpenRGD/rgd-proprioception.git /path/to/prop
    git -C /path/to/prop checkout --detach 348f86fd97fa19fd911e0ca4a6bc82079416e16a
    python -m pip install -r /path/to/prop/requirements-test.txt
    export BS_PROP_CHECKOUT=/path/to/prop
    python -B -m unittest discover -s researches/BS-RQ-001/lab -p test_smoke.py -v
    python -B -O -m unittest discover -s researches/BS-RQ-001/lab -p test_smoke.py -v
    python -I -B researches/BS-RQ-001/lab/run_smoke.py --prop "$BS_PROP_CHECKOUT" --output /path/to/new-smoke-receipt.json

The output path must not exist. Source acquisition and dependency resolution are separate from offline test execution; only the direct jsonschema requirement is pinned upstream, transitive versions are logged by CI, not a confirmatory lock. No secrets or private repos needed.

The narrow PR workflow runs original owner tests (CAL/RI at their original pins, Python 3.10/3.12 normal and -O) separately from BodySchema smoke tests. The runner explicitly propagates -O to the predictor, checks the child mode, and compares semantic commitments across normal and optimized runs (only optimization metadata and its enclosing prediction hash are excluded). It logs compact case summaries and retains bounded JSON receipts for 7 days as ordinary GitHub Actions artifacts. A green workflow is software conformance only. No deployment, scheduled workflow, cloud service or full study. Do not equate any test count with independent scientific observations.

## Scope left open

Full SYN-01 generator, 224-block aggregate, exact dependency lock, full-grid scoring decision and independent reviewer/custodian acceptance are not provided here. Existing native D.4 validation remains separate from optional Q/R/C witness heuristics. The smoke scorer is a local example of analytic metrics, not final preregistered analysis. The tiny cases are visible, favorable and unfavorable by construction, and cannot support an effect-size estimate, scientific hypothesis acceptance or physical safety. All physical G1–G6 and CMS gates remain HOLD.

## BS-02A.1.1 shared implementation candidate

The smoke wrapper keeps its original closed input and output contract. `native_policy.py` shares the actual native fit/predict and optional Q/R/C policy loop with a separate off-grid qualification wrapper; `score_validated` shares the analytic scoring core after packet validation. Exact semantic regression is required; no scope expansion to SYN-01. The historical BS-02A.0 acceptance is tied to its exact original source.
