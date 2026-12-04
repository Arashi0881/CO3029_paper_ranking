"""Fold-fitted sparse feature blocks; no target/ID/DOI encodings."""
import warnings
import numpy as np
import pandas as pd
from scipy import sparse
from sklearn.base import BaseEstimator,TransformerMixin
from sklearn.compose import ColumnTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import OneHotEncoder,StandardScaler


class SafeTfidf(TransformerMixin,BaseEstimator):
    def __init__(self,ngram_range=(1,2),min_df=2,max_features=30000,sublinear_tf=True):
        self.ngram_range=ngram_range;self.min_df=min_df;self.max_features=max_features;self.sublinear_tf=sublinear_tf

    def fit(self,x,y=None):
        self.vectorizer_=TfidfVectorizer(ngram_range=tuple(self.ngram_range),min_df=self.min_df,max_features=self.max_features,sublinear_tf=self.sublinear_tf,dtype=np.float64)
        self.empty_=False
        try: self.vectorizer_.fit(pd.Series(x).fillna('').astype(str))
        except ValueError as error:
            if not any(s in str(error) for s in ['empty vocabulary','no terms remain','max_df corresponds']): raise
            self.empty_=True
            warnings.warn('Training fold has empty title vocabulary; using fixed zero block',UserWarning)
        return self

    def transform(self,x):
        if self.empty_: return sparse.csr_matrix((len(x),1),dtype=np.float64)
        return self.vectorizer_.transform(pd.Series(x).fillna('').astype(str)).tocsr()


class VenueBlock(TransformerMixin,BaseEstimator):
    def _values(self,x):
        series=pd.Series(x).fillna('').astype(str).str.strip().str.casefold()
        return np.array([['value:'+v if v else 'missing:'] for v in series],dtype=object)

    def fit(self,x,y=None):
        self.encoder_=OneHotEncoder(handle_unknown='ignore',sparse_output=True,dtype=np.float64)
        self.encoder_.fit(self._values(x));return self

    def transform(self,x): return self.encoder_.transform(self._values(x)).tocsr()


class NumericBlock(TransformerMixin,BaseEstimator):
    def __init__(self,year=True,authors=True,delimiter=','):
        self.year=year;self.authors=authors;self.delimiter=delimiter

    def _raw(self,x):
        columns=[];missing=[]
        if self.year:
            years=pd.to_numeric(x['year'],errors='coerce').to_numpy(dtype=float).copy()
            years[~np.isfinite(years)]=np.nan;columns.append(years);missing.append(np.isnan(years).astype(float))
        if self.authors:
            values=x['authors'].fillna('').astype(str)
            columns.append(values.map(lambda s:len([v for v in s.split(self.delimiter) if v.strip()])).to_numpy(dtype=float))
            missing.append(values.str.strip().eq('').to_numpy(dtype=float))
        return np.column_stack(columns),np.column_stack(missing)

    def fit(self,x,y=None):
        values,_=self._raw(x)
        self.medians_=np.array([np.nanmedian(c) if np.isfinite(c).any() else 0. for c in values.T])
        values=np.where(np.isnan(values),self.medians_,values)
        # This is a small dense block. Center it before converting to sparse:
        # uncentered publication years (~700 after scaling) stalled LBFGS.
        self.scaler_=StandardScaler(with_mean=True).fit(values)
        return self

    def transform(self,x):
        values,missing=self._raw(x);values=np.where(np.isnan(values),self.medians_,values)
        return sparse.csr_matrix(np.column_stack([self.scaler_.transform(values),missing]),dtype=np.float64)


class SparseFeatures(ColumnTransformer):
    def fit_transform(self,x,y=None,**params):
        return sparse.csr_matrix(super().fit_transform(x,y,**params),dtype=np.float64)

    def transform(self,x,**params):
        return sparse.csr_matrix(super().transform(x,**params),dtype=np.float64)


def build_features(bundle,config):
    blocks=[]
    if 'T' in bundle: blocks.append(('title',SafeTfidf(**config['features']['title']),'title'))
    if 'V' in bundle: blocks.append(('venue',VenueBlock(),'venue'))
    if 'Y' in bundle or 'A' in bundle:
        columns=(['year'] if 'Y' in bundle else [])+(['authors'] if 'A' in bundle else [])
        blocks.append(('numeric',NumericBlock('Y' in bundle,'A' in bundle,config['features']['authors']['delimiter']),columns))
    return SparseFeatures(blocks,remainder='drop',sparse_threshold=1.)
