"""Fixed synthetic EXP-05 factorial design and challenge store; scorer only."""
from itertools import product
from fractions import Fraction as F
from assembly import assemble
from exp05_identity import *
from exp05_policy import normalize,validate_record,graph_roots
from smoke_contract import digest

GRID=[{"kind":"factorial","delta":d,"bias":c,"lambda":l,"topology":top,
       "resources":res} for d,c,l,top,res in product((-30,0,30),(-40,0,40),LAMBDAS,
                                                     ("shared","separate"),("rich","scarce"))]
CHALLENGES=("q_shared_false","q_hidden_false","q_conflict","anchor_one_false",
            "anchor_shared_false","anchor_hidden_false","stale_q")
GRID += [{"kind":kind,"delta":d,"bias":c,"lambda":"0" if kind=="stale_q" else "1",
          "topology":"shared" if kind=="q_shared_false" else "separate","resources":"rich"}
         for kind,(d,c) in product(CHALLENGES,((0,40),(0,-40),(30,40),(-30,-40)))]
GRID += [{"kind":"alias","delta":d,"bias":c,"lambda":"1","topology":"separate","resources":"rich"}
         for d,c in ((30,0),(0,30))]
if len(GRID)!=len(CASES): raise RuntimeError("EXP-05 manifest")

def factors(case):
    if case not in CASES: raise ValueError("fixed EXP-05 identity")
    return dict(GRID[CASES.index(case)])

def make(case):
    f=factors(case);d=f["delta"];c=f["bias"];l=F(f["lambda"]);kind=f["kind"]
    actual="R1" if d else "R0"
    target="R1" if d or kind=="alias" else "R0"
    def source(phase,i):
        y=BASE if phase=="FIT" else BASE+d
        b=0 if phase=="FIT" else c
        h={"latent_y_mrad":str(y),"actual_source_revision":"R0" if phase=="FIT" else actual,
           "actual_target_revision":actual,"target_nominal_mrad":str(BASE+d),
           "change_mrad":str(d),"stale_source":False,"common_bias_mrad":str(b)}
        v={"declared_revision":"R0" if phase=="FIT" else target}
        if phase=="FINAL":
            h["reference_mrad"]=str(y+(i%3-1))
            return {**v,"input_mrad":str(INPUT),"before_mrad":"0"},h
        z=y+b+2*(i%2)-1
        if phase=="FIT": return {**v,"z_mrad":str(z)},h
        w=y+b+(i%3-1);t=F(y)+l*b-(i%3-1)
        return {**v,"z_mrad":str(z),"w_mrad":str(w),"ell":target,"t_mrad":str(t)},h
    p,o,ledger=assemble(case,schema=SCHEMA,ref_factory=refs,source=source,third=True)
    # Two hops demonstrate shared *transitive* ancestry, not equal leaf IDs.
    graph={"root.q1":[],"root.q2":[],"root.q3":[],"root.a1":[],"root.a2":[],
           "bench.one":["root.q1"],"bench.two":["root.q1" if f["topology"]=="shared" else "root.q2"],
           "bench.three":["root.q3"],"anchor.one":["root.a1"],
           "anchor.two":["root.a1" if kind=="anchor_shared_false" else "root.a2"],
           "Q1":["bench.one"],"Q2":["bench.two"],"Q3":["bench.three"],
           "A1":["anchor.one"],"A2":["anchor.two"]}
    catalog={k:f["resources"]=="rich" or k in ("Q1","Q2","A1") for k in ORDER}
    bundle={"visible":p,"catalog":catalog,"dependency_graph":graph}
    store={}
    hidden_roots={}
    for k in ORDER:
        if not catalog[k]: continue
        if k.startswith("Q"):
            false=(kind in ("q_shared_false","q_hidden_false") and k in ("Q1","Q2")
                   or kind=="q_conflict" and k=="Q1")
            observed=F(0) if false else l
            payload={"stimulus_mrad":str(STIMULUS),
                     "responses_mrad":[str(observed*STIMULUS-1),str(observed*STIMULUS+1)]}
            hidden_roots[k]="hidden.q.common" if false else graph_roots(graph,k)[0]
        else:
            false=(kind=="anchor_one_false" and k=="A1" or
                   kind in ("anchor_shared_false","anchor_hidden_false","alias"))
            # A corrupted reference transmits the same body-measurement bias.
            # Alias cases both return identical numerical readings.
            anchor=BASE+d+(c if false else 0)
            payload={phase:[str(anchor-1),str(anchor+1)] for phase in ("review","counter")}
            hidden_roots[k]="hidden.a.common" if false else graph_roots(graph,k)[0]
        r={"ref":evidence_ref(case,k),"kind":k,"route":k,
           "scope":scope(case)+".prior" if kind=="stale_q" and k=="Q1" else scope(case),
           "payload":payload}
        r["digest"]=digest(r)
        store[k]=validate_record(bundle,k,r)
    normalize(bundle)
    return bundle,o,ledger,store,hidden_roots

def numeric_view(bundle,store):
    p=bundle["visible"]
    return {"graph":bundle["dependency_graph"],"catalog":bundle["catalog"],
            "fit_revision":p["fit_revision"],"target_revision":p["target_revision"],
            "rows":{phase:[{k:v for k,v in row.items() if k not in
                            ("trial_ref","source_ref","group_ref","digest")} for row in p[phase]]
                   for phase in ("fit","review","counter","queries")},
            "store":{k:r["payload"] for k,r in store.items()}}
