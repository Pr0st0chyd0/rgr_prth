import random
import numpy as np
import math
import matplotlib.pyplot as plt
import scipy as sp

def hist(array, k):
    l = len(array)
    minim = min(array)
    maxim = max(array)
    step = (maxim-minim)/k

    cnt_in_span = [len([g for g in array if (g>=minim+i*step and g<minim+(i+1)*step)]) for i in range(k)] + [0]
    cnt_in_span[-2]+=l-sum(cnt_in_span)

    res_array = [round(i/l,4) for i in cnt_in_span]

    x_coord = [str(round(minim+i*step,2)) for i in range(k)] + [str(round(maxim,2))]

    plt.bar(x_coord, res_array, align="edge", color="skyblue", edgecolor="black", width=1)
    plt.yticks(res_array)

def truncation(n, x_min, x_max, f_max):
    array = []
    while len(array) != n:
        x = x_min + random.random()*(x_max-x_min)
        y = random.random()*f_max

        if y <= -0.5*x + 1.5:
            array.append(x)
    return array

def inverse_f(n):
    array = []
    for _ in range(n):
        u = random.random()
        array.append(3-2*math.sqrt(1-u))
    return array

n1 = 5000
n2 = 5500
sample_trun = truncation(n1, 1, 3, 1)
sample_inv = inverse_f(n2)

k = int(1 + np.log2((n1+n2)/2))
r = k - 1
chi2_c = sp.stats.chi2.ppf(0.95, r)

step = (3-1)/k
cnt_in_span_trun = [len([g for g in sample_trun if (g>=1+i*step and g<1+(i+1)*step)]) for i in range(k)]
cnt_in_span_inv = [len([g for g in sample_inv if (g>=1+i*step and g<1+(i+1)*step)]) for i in range(k)]

chi2_s = 0

for p1, p2 in zip(cnt_in_span_trun,cnt_in_span_inv):
    p1_t = n1 * (p1+p2) / (n1+n2)
    p2_t = n2 * (p1+p2) / (n1+n2)
    chi2_s += (p1 - p1_t)**2 / p1_t + (p2 - p2_t)**2 / p2_t

print(chi2_s, chi2_c)