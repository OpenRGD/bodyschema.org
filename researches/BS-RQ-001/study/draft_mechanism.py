"""Draft mathematical mechanism for review, not an admitted generator.

No CLI, no runner, no full-grid generation. Do not call draft_row for the
actual scheduled study until protocol and implementation acceptance.
"""
from fractions import Fraction as F
from decimal import Decimal
from study_plan import need, SCENARIOS, PHASES

def signs(b):
    need(type(b) is int and 0<=b<32,"five-bit block")
    return tuple(2*((b>>j)&1)-1 for j in range(5))

def noise(b,p,i,step=2):
    # Pure arithmetic primitive, also testable on indices outside the grid.
    return (step*((i+b+2*p)%5-2),step*((2*i+b+p)%5-2),
            step*((3*i+b+2*p+1)%5-2))

def noise_index(scenario,b,p):
    return b%16 if scenario=="S6" and p<3 else b

def scale_endpoint(y,sign,ez):
    need(sign in (-1,1),"scale sign")
    return (1+F(sign,4))*y+ez

def rad_decimal(mrad):
    """Exact finite decimal radians; refuse nonterminating input."""
    value=F(mrad)/1000
    d=value.denominator
    for factor in (2,5):
        while d%factor==0:
            d//=factor
    need(d==1,"nonterminating rational")
    # Convert exactly with integer long division, no Decimal context rounding.
    sign="-" if value<0 else ""
    n,d=abs(value.numerator),value.denominator
    integer,remainder=divmod(n,d)
    digits=[]
    while remainder:
        digit,remainder=divmod(remainder*10,d)
        digits.append(str(digit))
        need(len(digits)<=12,"native decimal precision bound")
    return sign+str(integer)+("."+ "".join(digits) if digits else "")

def draft_row(scenario,b,phase,i):
    """One formula translation; deliberately no orchestration or execution gate.

    Returns separate visible and scorer-only dictionaries. Native context and
    identity commitments belong to the future adapter. This is a draft for
    independent source review, not a permission service. Not called on study
    coordinates during BS-02A.1.
    """
    need(scenario in SCENARIOS,"unknown scenario")
    phases=dict(PHASES)
    need(phase in phases and type(i) is int and 0<=i<phases[phase],"row coordinate")
    p=tuple(phases).index(phase)
    s0,s1,s2,s3,s4=signs(b)
    B,d=200+10*s0,40*s1
    Rtrue="R1" if scenario in ("S1","S2","S4") or (
        scenario in ("S5","S6") and s4==1) else "R0"
    target="R0" if scenario in ("S0","S3") else "R1"
    if phase=="FIT":
        target="R0"
    T=B+d if Rtrue=="R1" else B
    stale=(scenario=="S2" and phase=="REVIEW" and i<(4 if s2==-1 else 8))
    source="R0" if phase=="FIT" or stale else Rtrue
    source_mean=B if source=="R0" else T
    ey,ez,ew=noise(noise_index(scenario,b,p),p,i)
    y=F(source_mean+ey)
    oracle={"latent_y_mrad":str(y),"actual_source_revision":source,
            "actual_target_revision":Rtrue,"target_nominal_mrad":str(T),
            "change_mrad":str(d),"stale_source":stale}
    visible={"declared_revision":target}
    if phase=="FINAL":
        available=not (scenario=="S6" or (scenario=="S5" and (i+b)%2==0))
        oracle["reference_mrad"]=str(y) if available else None
        visible.update({"input_mrad":"400","before_mrad":"0"})
        return visible,oracle
    z,w,ell=y+ez,y+ew,source
    if phase=="FIT":
        visible["z_mrad"]=str(z)
        return visible,oracle
    if scenario in ("S0","S1"):
        if (i+b+p)%7==0:
            w=None
        elif (i+b+p)%5==0:
            w+=20*s3
        if (i+b+p)%11==0:
            ell=None
    elif scenario=="S2" and phase=="REVIEW":
        if stale and i%4==0:
            ell="R1"
        elif not stale and i%7==0:
            ell=None
    elif scenario=="S3":
        z=scale_endpoint(y,s2,ez)
    elif scenario=="S4":
        z+=35*s2
        if s3==-1:
            w+=35*s2
    elif scenario=="S5":
        if s2==1 or (i+b+p)%2==0:
            w=ell=None
    elif scenario=="S6":
        z=F(B+ey+ez)
        w=ell=None
    visible.update({"z_mrad":str(z),"w_mrad":None if w is None else str(w),"ell":ell})
    return visible,oracle
