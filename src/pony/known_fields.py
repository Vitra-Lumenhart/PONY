"""Offline comparison to explicitly supplied, consented RF fingerprints.
No scanning, packet collection, network identifiers, triangulation, or tracking.
Gaussian model is a toy research baseline, not a physical ranging model.
"""
from dataclasses import dataclass
import math

@dataclass(frozen=True)
class Fingerprint:
    pose_label: str
    # Alias (e.g. A, B), average RSSI dBm, standard deviation dB
    fields: dict[str,tuple[float,float]]

def compare(observations, candidates, *, min_common=2, min_posterior=.8, min_margin=.25):
    """Compare a fixed set of observed aliases; abstain unless >=2 calibration
    candidates cover the same set, evidence discriminates, and quality passes.
    A uniform prior applies only to supplied candidates; it is not real-world confidence.
    """
    if not 0<min_posterior<=1 or not 0<=min_margin<=1:raise ValueError('bad gates')
    if not all(isinstance(k,str) and k.isalnum() and len(k)<=12 and math.isfinite(v) for k,v in observations.items()):
        raise ValueError('use finite dBm values and short local aliases, no addresses')
    candidates=list(candidates)
    labels=[x.pose_label for x in candidates]
    if len(set(labels))!=len(labels):raise ValueError('duplicate pose labels')
    if len(candidates)<2:return {'status':'abstain','reason':'need competing hypotheses'}
    common=set(observations)
    for x in candidates:common&=set(x.fields)
    if len(common)<min_common:return {'status':'abstain','reason':'insufficient shared anchors'}
    log_scores=[]; mahalanobis=[]
    for c in candidates:
        total=0.;d2=0.
        for a in sorted(common):
            mu,sigma=c.fields[a]
            if not math.isfinite(mu) or not math.isfinite(sigma) or sigma<=0:raise ValueError('invalid fingerprint')
            z=(observations[a]-mu)/max(sigma,2.0);d2+=z*z
            total+=-.5*z*z-math.log(max(sigma,2.0))
        log_scores.append(total);mahalanobis.append(d2)
    best=max(log_scores);weights=[math.exp(x-best) for x in log_scores];norm=sum(weights)
    ranked=sorted(zip(labels,(x/norm for x in weights),mahalanobis),key=lambda x:x[1],reverse=True)
    name,p,d2=ranked[0]
    if d2/len(common)>9:return {'status':'abstain','reason':'out of calibrated distribution','ranked':ranked}
    if p<min_posterior or p-ranked[1][1]<min_margin:return {'status':'abstain','reason':'ambiguous field','ranked':ranked}
    return {'status':'candidate_only','pose_label':name,'conditional_score':p,'ranked':ranked,'anchors':sorted(common)}
