"""Seven original, source-bound visual specifications rendered as HTML/CSS.
All scientific values come from the frozen source summaries or figure brief.
"""
from fractions import Fraction
from html import escape as h

def num(x):
    return float(Fraction(x))

def fmt(x, digits=2):
    if x is None:
        return "Not estimable"
    return f"{num(x):.{digits}f}".rstrip("0").rstrip(".") if digits else str(int(num(x)))

def percent(x):
    return fmt(Fraction(x)*100,1)+"%"

def bar(label, value, maximum, display, style=""):
    w = 0 if value is None else num(value)/maximum*100
    if not 0 <= w <= 100:
        raise ValueError("bar out of range")
    return (f'<div class="barline"><span>{h(label)}</span>'
            f'<span class="track" aria-hidden="true"><span class="bar {style}" style="--w:{w:.5f}%"></span></span>'
            f'<span class="val">{h(display)}</span></div>')

def group(title, body, note=""):
    return '<div class="group"><div class="group-title">'+h(title)+'</div>'+body+(
        '<p class="mini-note">'+h(note)+'</p>' if note else '')+'</div>'

def frame(spec, body, note):
    return (f'<figure class="figure" id="{h(spec["id"].lower())}" aria-label="{h(spec["alt"])}">'
            f'<div class="plate-number">{h(spec["id"])} / Research plate</div>'
            f'<h2>{h(spec["title"])}</h2>{body}<figcaption>{h(note)}</figcaption></figure>')

def make_figure(spec, load):
    fid=spec["id"]
    if fid=="FIG-E02-01":
        labels=["Physical body","Observation","Calibrated interpretation","Estimate","Prediction"]
        flow='<div class="flow">'+'<b aria-hidden="true">→</b>'.join(f'<span>{h(x)}</span>' for x in labels)+'</div>'
        return frame(spec,flow+'<p class="mini-note">Declared morphology, context and assumptions supply a separate line of information.</p>',
                     "Original conceptual illustration. A working framework, not a normative processing pipeline.")
    if fid=="FIG-E04-01":
        rows=spec["data"]["rows"]
        content=""
        for row in rows:
            content+=group(row["world"],bar("True response",row["truth"],200,str(row["truth"])+" mrad")+
                         bar("Reading",row["reading"],200,str(row["reading"])+" mrad","baseline"),
                         "Common additive bias: "+str(row["bias"])+" mrad.")
        return frame(spec,content,"Noiseless illustrative example of an observational alias. Not physical robot data.")
    data=load(spec["source_paths"][0])
    if fid=="FIG-EXP01-01":
        labels={"clean":"Clean","mixed_independent":"Mixed independent error mechanism",
                "shared_error":"Shared error","missing_witness":"Missing witnesses",
                "unchanged_shared":"Unchanged body, shared error"}
        content=""
        for row in data["condition_summaries"]:
            a,b=row["B1"],row["B2"]
            content+=group(labels[row["condition"]],
                           bar("B1",a["mae_mrad"],50,fmt(a["mae_mrad"])+" mrad","baseline")+
                           bar("B2",b["mae_mrad"],50,fmt(b["mae_mrad"])+(" mrad" if b["mae_mrad"] is not None else "")),
                           f"Coverage B1 / B2: {percent(a['coverage'])} / {percent(b['coverage'])}.")
        return frame(spec,content,"Each condition: four blocks, 32 scheduled FINAL opportunities. Missing-witness case: 16 references; B2 MAE undefined; paired loss gain [−39.5, 10.5] mrad at a=40. Bars show conditional MAE, not unconditional performance.")
    if fid=="FIG-EXP02-01":
        content=""
        for row in data["marginals"]:
            if row["factor"]!="lambda": continue
            gain=row["contrasts"]["B2_B3"]["common_mae_gain_mrad"]
            cov=row["arms"]["A111T"]["coverage"]
            content+=group("Bias transmission λ = "+row["value"],
                          bar("Paired gain",gain,35,fmt(gain)+" mrad")+
                          bar("B3 coverage",Fraction(cov)*100,100,percent(cov),"baseline"),
                          "B2 coverage: 100%.")
        return frame(spec,content,"Each marginal: 72 factorial blocks, 576 FINAL opportunities. Gain is on common evaluable rows; coverage uses all scheduled rows. λ is deterministic bias transmission, not a correlation coefficient. Separate bar scales.")
    if fid=="FIG-EXP03-01":
        content=""
        for case in ("x096","x097"):
            row=next(x for x in data["cases"] if x["case_ref"]==case)
            lo,hi=map(num,row["review_delta_bounds"])
            left=(lo+10)/60*100; width=(hi-lo)/60*100
            if left<0 or left+width>100: raise ValueError("range out of bounds")
            content+=group(case+" / "+row["factors"]["assumption"]+" coupling",
                           f'<div class="range-track" aria-hidden="true"><span class="range-fill {"caution" if case=="x097" else ""}" style="--left:{left:.5f}%;--w:{width:.5f}%"></span></div>'
                           '<div class="range-axis"><span>−10</span><span>0</span><span>10</span><span>20</span><span>30</span><span>40</span><span>50</span></div>',
                           f"REVIEW change projection: [{fmt(row['review_delta_bounds'][0])}, {fmt(row['review_delta_bounds'][1])}] mrad. Compatible explanations: {', '.join(row['review_hypotheses'])}.")
        return frame(spec,content,"Identical numerical observations with different declared coupling knowledge. These are projection extrema of conditional feasible sets, not confidence intervals or guarantees that every interior pair is feasible.")
    if fid in ("FIG-EXP04-01","FIG-EXP05-01"):
        rows=data["summary"]["factorial"]["policies"]
        policies=("B5","B6") if fid=="FIG-EXP04-01" else ("P2","P3")
        content=group("Prediction coverage", "".join(bar(k,Fraction(rows[k]["coverage"])*100,100,percent(rows[k]["coverage"]), "baseline" if i==0 else "") for i,k in enumerate(policies)))
        limit=432 if fid=="FIG-EXP04-01" else 540
        content+=group("Realized evidence credits", "".join(bar(k,rows[k]["total_credits"],limit,str(rows[k]["total_credits"])+" credits","baseline" if i==0 else "") for i,k in enumerate(policies)))
        if fid=="FIG-EXP04-01":
            content+=group("Decision loss at a=40 mrad", "".join(bar(k,rows[k]["loss_mrad"]["40"],40,fmt(rows[k]["loss_mrad"]["40"],4)+" mrad","baseline" if i==0 else "") for i,k in enumerate(policies)))
            return frame(spec,content,"108 factorial blocks, same four-credit maximum per block. Identical conditional MAE (0.625 mrad). In four separate deceptive-qualification challenges B6 accepted all and MAE was 44 mrad. Costs are synthetic.")
        counts={k:sum(g["policies"][k]["wrong_robust_acceptance"] for g in data["summary"]["challenges"].values()) for k in policies}
        content+=group("Separate challenge / alias set", "".join(bar(k,counts[k],30,str(counts[k])+" / 30","caution") for k in policies),
                       "False robust acceptances, not real-world risk rates.")
        return frame(spec,content,"Coverage and credits refer to 108 valid-model factorial blocks, same five-credit maximum. The lower-loss P0/P1 comparators remain in the article table. Challenge counts refer to 30 separately constructed cases; do not pool these denominators.")
    raise ValueError("unknown figure "+fid)
