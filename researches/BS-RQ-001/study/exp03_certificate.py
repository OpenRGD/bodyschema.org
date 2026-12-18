"""Exact bounded-error feasible sets for a two-parameter synthetic model.
Not a metrology engine, proof of physical independence, or authority.
"""
from fractions import Fraction as F
from itertools import combinations,product
from exp03_identity import BASE,EPS,BOUND,MATERIAL,WIDTH,LAMBDAS

def interval(values):
    if not values: return None
    return max(v-EPS for v in values),min(v+EPS for v in values)

def box(dl,dh,cl,ch):
    return [(F(1),F(0),F(dh)),(-F(1),F(0),-F(dl)),
            (F(0),F(1),F(ch)),(F(0),-F(1),-F(cl))]

def strip(a,b,limits):
    if limits is None: return []
    lo,hi=limits
    return [(F(a),F(b),hi),(-F(a),-F(b),-lo)]

def vertices(constraints):
    """Enumerate vertices of a bounded closed 2-D polyhedron exactly.
    Degenerate feasible segments and points are retained.
    """
    pts=set()
    for (a,b,h),(d,e,k) in combinations(constraints,2):
        det=a*e-b*d
        if not det: continue
        x=(h*e-b*k)/det
        y=(a*k-h*d)/det
        if all(u*x+v*y<=w for u,v,w in constraints): pts.add((x,y))
    return sorted(pts)

def contains(certificate,delta,bias,lam):
    delta,bias,lam=F(delta),F(bias),str(F(lam))
    for region in certificate["regions"]:
        if region["lambda"]==lam and all(F(a)*delta+F(b)*bias<=F(h)
                                          for a,b,h in region["constraints"]):
            return True
    return False

def labels(constraints):
    # Closed threshold boxes overlap at exactly +/-8; deliberately conservative.
    signs={"negative":(-BOUND,-MATERIAL),"neutral":(-MATERIAL,MATERIAL),
           "positive":(MATERIAL,BOUND)}
    result=set()
    for (d,dr),(c,cr) in product(signs.items(),repeat=2):
        if vertices(constraints+box(*dr,*cr)):
            result.add("H0" if d==c=="neutral" else "H1" if c=="neutral"
                       else "H2" if d=="neutral" else "H3")
    return result

def certificate(rows,lambdas,*,direct=None):
    if tuple(lambdas) not in tuple((x,) for x in LAMBDAS)+(LAMBDAS,):
        raise ValueError("unreviewed coupling assumptions")
    z=[F(r["z_mrad"])-BASE for r in rows]
    w=[F(r["w_mrad"])-BASE for r in rows if r["w_mrad"] is not None]
    t=[F(r["t_mrad"])-BASE for r in rows if r["t_mrad"] is not None]
    a=interval(z+w); b=interval(t)
    regions=[]; hypotheses=set(); points=[]
    for l in lambdas:
        constraints=box(-BOUND,BOUND,-BOUND,BOUND)+strip(1,1,a)+strip(1,F(l),b)
        if direct is not None:
            constraints+=strip(1,0,interval([F(v)-BASE for v in direct]))
        vv=vertices(constraints)
        if not vv: continue
        hypotheses.update(labels(constraints))
        points.extend(vv)
        regions.append({"lambda":l,"constraints":[[str(v) for v in c] for c in constraints],
                        "vertices":[[str(x),str(y)] for x,y in vv]})
    r={"kind":"CONDITIONAL_FEASIBLE_SET","assumptions":{"base_mrad":BASE,"error_bound_mrad":EPS,
        "parameter_bound_mrad":BOUND,"material_mrad":MATERIAL,"max_width_mrad":WIDTH,
        "lambdas":list(lambdas),"constant_response_and_common_bias":True},
       "row_count":len(rows),"third_count":len(t),"regions":regions,"hypotheses":sorted(hypotheses),
       "physical_qualified":False,"scientific_acceptance":False}
    if direct is not None:
        r["direct_count"]=len(direct)
        r["assumptions"]["direct_reference_coupling"]="0"
    if not points:
        return {**r,"delta_bounds":None,"bias_bounds":None,"state":"MODEL_INCONSISTENT","narrow":False}
    dl,dh=min(x for x,y in points),max(x for x,y in points)
    cl,ch=min(y for x,y in points),max(y for x,y in points)
    state=("POSITIVE_CHANGE" if dl>MATERIAL else "NEGATIVE_CHANGE" if dh<-MATERIAL
           else "NO_MATERIAL_CHANGE" if -MATERIAL<dl and dh<MATERIAL else "UNRESOLVED")
    return {**r,"delta_bounds":[str(dl),str(dh)],"bias_bounds":[str(cl),str(ch)],"state":state,
            "narrow":state!="UNRESOLVED" and dh-dl<=WIDTH and ch-cl<=WIDTH}

def gates(review,joint):
    if not review["regions"]: return "REVIEW_INCONSISTENT"
    if not review["narrow"]: return "REVIEW_UNRESOLVED"
    if not joint["regions"]: return "COUNTER_INCONSISTENT"
    return "CANDIDATE"
