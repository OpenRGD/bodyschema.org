"""Synthetic read broker: policy sees only the catalog and returned records."""
from copy import deepcopy
from exp04_identity import ACQUISITION_POLICIES,ORDER,COST,BUDGET
from exp04_policy import choose
from smoke_contract import need

def acquire(bundle,store,policy):
    need(policy in ACQUISITION_POLICIES,"unknown policy")
    need(set(store)=={k for k in ORDER if bundle["catalog"][k]},"store inventory")
    history=[]
    # Only the broker accesses the selected record, after a request.
    for _ in range(len(ORDER)+1):
        kind,s=choose(bundle,history,policy)
        if kind is None: return history
        need(kind in store and kind not in [r["kind"] for r in history],"invalid request")
        need(s["spent"]+COST[kind]<=BUDGET,"budget")
        history.append({"kind":kind,"record":deepcopy(store[kind])})
    raise RuntimeError("request loop exceeded")
