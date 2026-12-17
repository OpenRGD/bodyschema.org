"""Hand-authored full-cardinality, off-grid fixture packets for interface tests."""
from qualification_packet import SCHEMA,CASES,ROWS,INPUT,refs
from smoke_contract import REVISIONS,digest

R0,R1=REVISIONS

def make(case):
    if case not in CASES:
        raise ValueError("fixed off-grid cases only")
    target=R1
    # Deliberately different magnitude, values and identities from SYN-01.
    fit=["80"]*8
    if case=="fractional":
        review=[("255/2","128",R1)]*6+[("75","75",R0)]*6
        counter=[("127","128",R1)]*6
        truth=["128"]*7+[None]
        nominal,change="128","48"
    elif case=="withhold":
        review=[("160","160",R1)]*12
        counter=[("90","90",R1)]*6
        truth=["90"]*8
        nominal,change="90","10"
    else:
        review=[("145",None,None)]*12
        counter=[("145",None,None)]*6
        truth=[None]*8
        nominal,change="80","0"
    packet={"schema":SCHEMA,"case_ref":case,"fit_revision":R0,"target_revision":target}
    def row(phase,i,revision,**values):
        value={**refs(case,phase,i),"revision":revision,**values}
        return {**value,"digest":digest(value)}
    packet["fit"]=[row("fit",i,R0,z_mrad=z) for i,z in enumerate(fit)]
    for phase,data in (("review",review),("counter",counter)):
        packet[phase]=[row(phase,i,target,z_mrad=z,w_mrad=w,ell=ell)
                       for i,(z,w,ell) in enumerate(data)]
    packet["queries"]=[row("queries",i,target,input_mrad=str(INPUT),before_mrad="0")
                       for i in range(ROWS["queries"])]
    oracle={"case_ref":case,"actual_revision":R0 if case=="insufficient" else R1,
            "nominal_mrad":nominal,"change_mrad":change,
            "reference":{r["trial_ref"]:v for r,v in zip(packet["queries"],truth)}}
    return packet,oracle
