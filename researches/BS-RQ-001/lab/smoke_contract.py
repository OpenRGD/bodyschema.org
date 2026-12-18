"""BS-02A.0 smoke-only local data boundary; not an owner evidence contract."""
from hashlib import sha256
import json
import re
from fractions import Fraction

SCHEMA = "BS-02A0-SMOKE-V1"
CASES = ("clean", "lineage", "witness", "counter", "empty")
ARMS = ("B0", "A000", "A100", "A010", "A110", "A111")
REVISIONS = ("fixture.rev0", "fixture.rev1")
PHASES = ("fit", "review", "counter", "queries")
INPUT_MRAD = 250
MAX_BYTES = 65536
MAX_ROWS = 6
PARAMS = {"q": 12, "c": 20, "a": 40, "cap": 100, "proposal": 15,
          "target_error": 20, "exceedance": 50}
STATUS = frozenset(("PREDICTED_SYNTHETIC", "OUTSIDE_DECLARED_CONTEXT",
                    "REALIZED_INPUT_MISSING", "ZERO_REALIZED_INPUT",
                    "OUTSIDE_DECLARED_MAGNITUDE", "BASELINE_MISSING",
                    "OUTSIDE_DECLARED_BASELINE", "INSUFFICIENT_TRAINING_ROWS"))
FALSE_FLAGS = ("prediction_qualified", "response_analysis_qualified",
               "source_access_verified", "physical_identity_verified",
               "body_binding_verified", "controller_applicability_verified",
               "realized_action_verified", "time_qualified", "independence_verified",
               "uncertainty_qualified", "grants_actuation",
               "grants_operation_authorization", "may_arm_runtime",
               "interpolation_performed", "extrapolation_performed")

class BoundaryError(ValueError):
    pass

def need(ok, message):
    if not ok:
        raise BoundaryError(message)

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
                      allow_nan=False).encode("ascii")

def digest(value):
    return sha256(canonical(value)).hexdigest()

def _pairs(items):
    result = {}
    for key, value in items:
        need(key not in result, "duplicate JSON key")
        result[key] = value
    return result

def _bad_constant(value):
    raise BoundaryError("nonfinite JSON value")

def load(raw):
    need(type(raw) is bytes and 0 < len(raw) <= MAX_BYTES, "input byte bound")
    try:
        return json.loads(raw.decode("utf-8"), object_pairs_hook=_pairs,
                          parse_constant=_bad_constant)
    except (UnicodeError, RecursionError, ValueError) as exc:
        raise BoundaryError("invalid bounded JSON") from exc

def fields(obj, keys):
    need(type(obj) is dict and set(obj) == set(keys), "unexpected or missing fields")

def mrad(value, optional=False):
    if optional and value is None:
        return
    need(type(value) is int and -1000 <= value <= 1000, "bounded integer mrad required")

def rad(value):
    mrad(value)
    sign = "-" if value < 0 else ""
    whole, frac = divmod(abs(value), 1000)
    return sign + str(whole) + "." + str(frac).zfill(3)

def ref_parts(case, phase, i):
    suffix = case + "." + phase
    return {"trial_ref": "fixture.bs02a0.trial." + suffix + "." + str(i),
            "group_ref": "fixture.bs02a0.group." + suffix,
            "source_ref": "fixture.bs02a0.source." + suffix + "." + str(i)}

def validate_visible(obj):
    fields(obj, ("schema", "case_ref", "fit_revision", "target_revision", *PHASES))
    need(obj["schema"] == SCHEMA, "smoke schema only")
    need(obj["case_ref"] in CASES, "fixed smoke case only")
    need(obj["fit_revision"] == REVISIONS[0] and obj["target_revision"] in REVISIONS,
         "unexpected revision")
    inventories = {key: set() for key in ("trial_ref", "source_ref", "digest", "group_ref")}
    for phase in PHASES:
        rows = obj[phase]
        need(type(rows) is list and 1 <= len(rows) <= MAX_ROWS, "smoke phase bound")
        if phase == "queries":
            need(len(rows) == 2, "two scheduled queries")
        scope = obj["fit_revision"] if phase == "fit" else obj["target_revision"]
        groups = set()
        for i, row in enumerate(rows):
            keys = ("trial_ref", "group_ref", "source_ref", "revision", "digest")
            extra = (("input_mrad", "before_mrad") if phase == "queries" else
                     ("z_mrad",) if phase == "fit" else ("z_mrad", "w_mrad", "ell"))
            fields(row, (*keys, *extra))
            for key, expected in ref_parts(obj["case_ref"], phase, i).items():
                need(row[key] == expected, "source/phase identity mismatch")
            need(row["revision"] == scope, "declared revision mismatch")
            need(row["digest"] == digest({k:v for k,v in row.items() if k != "digest"}),
                 "fixture content commitment mismatch")
            for key in ("trial_ref", "source_ref", "digest"):
                need(row[key] not in inventories[key], "duplicate " + key)
                inventories[key].add(row[key])
            groups.add(row["group_ref"])
            if phase == "queries":
                mrad(row["input_mrad"]); mrad(row["before_mrad"])
                need(row["input_mrad"] == INPUT_MRAD and row["before_mrad"] == 0,
                     "unexpected smoke query stratum")
            else:
                mrad(row["z_mrad"])
                if phase != "fit":
                    mrad(row["w_mrad"], optional=True)
                    need(row["ell"] is None or row["ell"] in REVISIONS,
                         "invalid visible witness revision")
        need(not inventories["group_ref"].intersection(groups), "phase group overlap")
        inventories["group_ref"].update(groups)
    return obj

def validate_native(result):
    need(type(result) is dict and result.get("mode") == "SYNTHETIC_PREDICTION_ONLY",
         "unexpected native prediction mode")
    need(all(result.get(k) is False for k in FALSE_FLAGS)
         and result.get("physical_execution") == "HOLD", "authority flag mismatch")
    state = result.get("prediction_status")
    need(state in STATUS, "unknown native status")
    value = result.get("expected_delta_rad")
    if state == "PREDICTED_SYNTHETIC":
        need(type(value) is str and re.fullmatch(r"-?\d+(?:/\d+|\.\d+)?", value) is not None,
             "native rational required")
        try:
            return Fraction(value) * 1000
        except (ValueError, ZeroDivisionError) as exc:
            raise BoundaryError("invalid native rational") from exc
    need(value is None, "refusal with numeric payload")
    return None

def q_reasons(row, q, r, target_revision):
    reasons = []
    if q and row["w_mrad"] is None:
        reasons.append("Q_MISSING")
    elif q and abs(row["z_mrad"] - row["w_mrad"]) > PARAMS["q"]:
        reasons.append("Q_DISAGREEMENT")
    if r and row["ell"] is None:
        reasons.append("R_MISSING")
    elif r and row["ell"] != target_revision:
        reasons.append("R_MISMATCH")
    return reasons


# Optional third-witness research policy; original Q/R/C arms unchanged.
THIRD_ARM="A111T"
EXTENDED_ARMS=ARMS+(THIRD_ARM,)

def policy_flags(arm):
    need(arm in EXTENDED_ARMS,"unknown policy")
    return (False,False,False,False) if arm=="B0" else (
        arm[1]=="1",arm[2]=="1",arm[3]=="1",arm==THIRD_ARM)

def policy_reasons(row,q,r,t,target_revision):
    reasons=q_reasons(row,q,r,target_revision)
    if t:
        if row["t_mrad"] is None:
            reasons.append("T_MISSING")
        elif abs(row["z_mrad"]-row["t_mrad"])>PARAMS["q"]:
            reasons.append("T_DISAGREEMENT")
    return reasons

def counter_disposition(errors,third_errors,t):
    # Both reference residual means must pass when T is enabled.
    primary=len(errors)>=2 and all(x is not None for x in errors) and sum(errors)/len(errors)<=PARAMS["c"]
    if not t:
        return primary
    return (primary and len(third_errors)==len(errors)
            and all(x is not None for x in third_errors)
            and sum(third_errors)/len(third_errors)<=PARAMS["c"])
