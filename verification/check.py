import numpy as np
from scipy.special import roots_hermite
from scipy.stats import poisson

u = np.array([1.,0.])
v = np.array([.6,.8])
P, Q = np.outer(u,u), np.outer(v,v)
assert np.linalg.norm(P@Q-Q@P) > .5
assert np.linalg.matrix_rank(P+Q) == 2
assert np.linalg.eigvalsh(P+Q)[-1] > 1
x, w = roots_hermite(72)
b = .1
beta = np.log1p(1/b)
for L in [25.,100.,400.]:
    threshold = int(np.ceil(L/beta))
    values = []
    for shift in (-1.,0.,1.):
        E = L/beta+shift*np.sqrt(L)
        means = abs(np.sqrt(E)+np.sqrt(b)*(x[:,None]+1j*x[None,:]))**2
        values.append(float(w@poisson.sf(threshold-1,means)@w/np.pi))
    assert 0 < values[0] < values[1] < values[2] < 1
    print(int(L), *(round(y,5) for y in values))
