"""Exact provisional weighted-relevance/recall harmonic metric, no cutoff."""
import numpy as np
from .errors import DataError
from .config import METRIC_ID


def evaluate(ids,labels,priority,verification='provisional'):
    ids=list(ids)
    try: y=np.asarray(labels,dtype=float);p=np.asarray(priority,dtype=float)
    except (ValueError,TypeError) as error: raise DataError('Labels/priority must be numeric') from error
    if y.ndim!=1 or p.ndim!=1 or len(ids)!=len(y) or len(y)!=len(p): raise DataError('Metric input lengths/shapes differ')
    if len(set(ids))!=len(ids) or any(not isinstance(i,str) or not i or i!=i.strip() for i in ids): raise DataError('Metric IDs must be unique nonempty strings')
    if not np.isfinite(y).all() or not ((y>=1)&(y<=5)&(y==np.floor(y))).all(): raise DataError('Metric labels must be integer 1..5')
    if not np.isfinite(p).all() or (p<0).any(): raise DataError('Priority must be finite and nonnegative')
    selected=sorted((i for i in range(len(ids)) if p[i]>0),key=lambda i:(-p[i],ids[i]))
    relevant=int((y>1).sum());readable=int((y[selected]>1).sum())
    if selected:
        weights=1/np.log2(np.arange(1,len(selected)+1)+1)
        q=float(np.dot(weights,(y[selected]-1)/4)/weights.sum())
    else: q=0.
    r=readable/relevant if relevant else 0.
    return {'Q':q,'R':r,'Score':2*q*r/(q+r) if q and r else 0.,'n_total':len(ids),'n_selected':len(selected),
            'n_relevant':relevant,'n_selected_relevant':readable,'metric_id':METRIC_ID,'verification':verification,'valid_for_comparison':bool(ids)}


def evaluate_frames(labels,predictions,verification='provisional'):
    if labels.id.duplicated().any() or predictions.id.duplicated().any() or set(labels.id)!=set(predictions.id): raise DataError('Metric frame ID sets differ or duplicate')
    joined=labels[['id','Label']].merge(predictions[['id','priority']],on='id',validate='one_to_one')
    return evaluate(joined.id,joined.Label,joined.priority,verification)


def summarize(results):
    valid=[r for r in results if r.get('valid_for_comparison') and r.get('status','ok')=='ok']
    if not valid: raise DataError('No valid folds to summarize')
    output={'n_valid_folds':len(valid),'std_definition':'population descriptive std; folds/repeats are dependent'}
    for key in ['Q','R','Score']:
        values=[r[key] for r in valid]
        output['mean_'+key]=float(np.mean(values));output['std_'+key]=float(np.std(values))
    output['mean_selected_fraction']=float(np.mean([r['n_selected']/r['n_total'] for r in valid]))
    return output
