"""Strict experiment configuration, shared by library and CLI callers."""
import copy
import math
from .errors import DataError

METRIC_ID = 'reading-priority-qr-v1'
EXPECTED = {'train':2494,'test':596,'sample':596}
REQUIRED = {'schema_version','metric_id','expected_counts','holdout','cv','features','feature_bundles','models','selection','selection_tie_break','thread_limit','external_data','pretrained_models','run_purpose'}


def validate_config(config):
    if not isinstance(config,dict) or REQUIRED-set(config) or set(config)-REQUIRED-{'dataset_version_reason','external_content'}:
        raise DataError('Config has missing or unknown fields')
    if config['schema_version']!=1 or config['metric_id']!=METRIC_ID:
        raise DataError('Unsupported config schema/metric; version the scorer before changing it')
    if config['expected_counts']!=EXPECTED and not config.get('dataset_version_reason'):
        raise DataError('Counts override requires dataset_version_reason')
    if set(config['expected_counts'])!=set(EXPECTED) or any(not isinstance(n,int) or n<1 for n in config['expected_counts'].values()):
        raise DataError('Invalid expected_counts')
    if not isinstance(config['thread_limit'],int) or config['thread_limit']<1:
        raise DataError('thread_limit must be a positive integer')
    if config['run_purpose'] not in {'research','smoke','reproduce'}:
        raise DataError('Invalid run_purpose')
    if config['external_data']!='disabled' or config['pretrained_models']!='disabled' or 'external_content' in config:
        raise DataError('External enrichment is deferred until official permission and the extension are implemented')
    allowed={'T','V','Y','A','TV','TVY','TVA','TYA','VYA','TVYA'}
    if not config['feature_bundles'] or len(set(config['feature_bundles']))!=len(config['feature_bundles']) or set(config['feature_bundles'])-allowed:
        raise DataError('Invalid feature_bundles')
    h=config['holdout']; cv=config['cv']
    if set(h)!={'seed','singleton_size','grouped_n_splits','grouped_fold'} or set(cv)!={'n_splits','seeds'}:
        raise DataError('Unknown holdout/cv fields')
    if h['singleton_size']<1 or h['grouped_n_splits']<2 or h['grouped_fold']!=0 or cv['n_splits']<2 or not cv['seeds'] or len(set(cv['seeds']))!=len(cv['seeds']):
        raise DataError('Invalid holdout/cv settings')
    if set(config['models'])!={'ridge','logistic'} or set(config['selection'])!={'score_thresholds','readable_thresholds','top_fractions'}:
        raise DataError('Invalid model/selection schema')
    for family,key in [('ridge','alpha'),('logistic','C')]:
        model=config['models'][family]
        expected={key,'solver','tol'} | ({'max_iter'} if family=='logistic' else set())
        if set(model)!=expected or model['solver']!=('lsqr' if family=='ridge' else 'lbfgs'):
            raise DataError('Invalid model settings')
        if not model[key] or any(not math.isfinite(v) or v<=0 for v in model[key]) or model['tol']<=0:
            raise DataError('Regularization/tolerance must be positive')
    for name,values in config['selection'].items():
        if not isinstance(values,list) or any(not isinstance(v,(int,float)) or not math.isfinite(v) for v in values):
            raise DataError('Selection grids must contain finite numbers')
        if name=='top_fractions' and any(not 0<v<=1 for v in values): raise DataError('Fraction outside (0,1]')
        if name=='readable_thresholds' and any(not 0<=v<=1 for v in values): raise DataError('Probability threshold outside [0,1]')
    if set(config['features'])!={'title','authors'} or set(config['features']['title'])!={'ngram_range','min_df','max_features','sublinear_tf'} or set(config['features']['authors'])!={'delimiter','count_is_approximate'}:
        raise DataError('Unknown feature settings')
    if config['features']['title']['min_df']<1 or config['features']['title']['max_features']<1:
        raise DataError('Invalid title features')
    if not config['features']['authors']['delimiter']:
        raise DataError('Author delimiter cannot be empty')
    if config['selection_tie_break']!={'tolerance':1e-12,'order':['feature_count','all','threshold','fraction','candidate_id']}:
        raise DataError('Unsupported tie-break; explicitly version design before changing it')
    return copy.deepcopy(config)
