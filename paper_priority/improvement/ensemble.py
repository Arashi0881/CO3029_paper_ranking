"""Label-free fixed-weight ensembles, evaluated on one complete batch."""
import numpy as np
import pandas as pd
from scipy.stats import rankdata
from ..errors import StateError

def percentile(scores):
    scores=np.asarray(scores,dtype=float)
    if not len(scores) or not np.isfinite(scores).all():raise StateError('Invalid ensemble score batch')
    return np.full(1,.5) if len(scores)==1 else (rankdata(scores,method='average')-1)/(len(scores)-1)


def combine(left,right,config,left_identity=None,right_identity=None):
    if left_identity is not None and left_identity!=right_identity:raise StateError('Ensemble training/evaluation lineage differs')
    if left.id.duplicated().any() or right.id.duplicated().any() or set(left.id)!=set(right.id):raise StateError('Ensemble ID coverage mismatch')
    right=right.set_index('id').loc[left.id]
    a=left.rank_score.to_numpy(float);b=right.rank_score.to_numpy(float)
    if not np.isfinite(a).all() or not np.isfinite(b).all():raise StateError('Nonfinite ensemble scores')
    weight=config['weight']
    if config['mode']=='percentile':score=1+4*(weight*percentile(a)+(1-weight)*percentile(b))
    elif config['mode']=='raw':score=weight*a+(1-weight)*b
    else:raise StateError('Unknown ensemble mode')
    return pd.DataFrame({'id':left.id.to_list(),'rank_score':score})
