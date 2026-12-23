import math
from statistics import NormalDist
_N = NormalDist()
def norm_sf(x): return 1 - _N.cdf(float(x))
def norm_ppf(p):
    try: return [ _N.inv_cdf(float(q)) for q in p ]
    except TypeError: return _N.inv_cdf(float(p))
