"""Selection masks and strictly monotone priority encoding, independent of labels."""
import math
import numpy as np
from .errors import DataError


def policies(family,config):
    result=[{'kind':'all'}]
    result += [{'kind':'threshold','value':v} for v in config['selection']['score_thresholds']]
    if family=='logistic': result += [{'kind':'readable','value':v} for v in config['selection']['readable_thresholds']]
    result += [{'kind':'fraction','value':v} for v in config['selection']['top_fractions']]
    return result


def apply_policy(ids,scores,policy,readable=None):
    ids=list(ids);scores=np.asarray(scores,dtype=float)
    if len(ids)!=len(scores) or not np.isfinite(scores).all() or len(set(ids))!=len(ids): raise DataError('Invalid ranking scores/IDs')
    selected=np.zeros(len(ids),dtype=bool);kind=policy['kind']
    if kind=='all': selected[:]=True
    elif kind=='threshold': selected=scores>=policy['value']
    elif kind=='readable':
        if readable is None or len(readable)!=len(ids) or not np.isfinite(readable).all(): raise DataError('Readable probabilities unavailable/invalid')
        selected=np.asarray(readable)>=policy['value']
    elif kind=='fraction':
        if not 0<policy['value']<=1: raise DataError('Invalid top fraction')
        order=sorted(range(len(ids)),key=lambda i:(-scores[i],ids[i]));selected[order[:math.ceil(policy['value']*len(ids))]]=True
    else: raise DataError('Unknown selection policy')
    priority=np.zeros(len(ids),dtype=float)
    levels=np.unique(scores[selected]);u=len(levels)
    if u==1: priority[selected]=10.
    elif u>1: priority[selected]=1+9*np.searchsorted(levels,scores[selected])/(u-1)
    return priority
