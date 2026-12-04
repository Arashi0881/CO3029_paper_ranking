"""Fold-fitted title blocks with fixed hybrid norm."""
import warnings
import numpy as np
import pandas as pd
from scipy import sparse
from sklearn.base import BaseEstimator,TransformerMixin
from sklearn.feature_extraction.text import TfidfVectorizer
from ..features import SparseFeatures,SafeTfidf,VenueBlock,NumericBlock

class CharacterTfidf(TransformerMixin,BaseEstimator):
    def __init__(self,min_df=2):self.min_df=min_df
    def fit(self,x,y=None):
        self.vectorizer_=TfidfVectorizer(analyzer='char_wb',ngram_range=(3,5),min_df=self.min_df,max_features=50000,sublinear_tf=True,dtype=np.float64)
        self.empty_=False
        try:self.vectorizer_.fit(pd.Series(x).fillna('').astype(str))
        except ValueError as e:
            if not any(k in str(e) for k in ['empty vocabulary','no terms remain','max_df corresponds']):raise
            self.empty_=True;warnings.warn('Empty character vocabulary; using zero sparse block')
        return self
    def transform(self,x):
        if self.empty_:return sparse.csr_matrix((len(x),1),dtype=np.float64)
        return self.vectorizer_.transform(pd.Series(x).fillna('').astype(str)).tocsr()


def title_features(representation,min_df=2,metadata=False):
    blocks=[];weights={}
    if representation in {'W','HY'}:blocks.append(('word',SafeTfidf(min_df=min_df),'title'))
    if representation in {'CH','HY'}:blocks.append(('char',CharacterTfidf(min_df),'title'))
    if representation=='HY':weights={'word':1/np.sqrt(2),'char':1/np.sqrt(2)}
    if metadata:blocks.extend([('venue',VenueBlock(),'venue'),('numeric',NumericBlock(True,True),['year','authors'])])
    return SparseFeatures(blocks,transformer_weights=weights or None,sparse_threshold=1.,remainder='drop')
