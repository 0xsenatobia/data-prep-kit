# Data transformation utilities
import math

def bucketize(values, n_bins=5):
    mn, mx = min(values), max(values)
    step = (mx - mn) / n_bins
    bins = [mn + i * step for i in range(n_bins + 1)]
    return [min(range(n_bins), key=lambda b: abs(v - (bins[b]+bins[b+1])/2)) for v in values]

def log_transform(values):
    return [round(math.log(max(v, 0.001)), 4) for v in values]

def exponential_transform(values, base=2):
    return [round(base ** v, 4) for v in values]

def moving_average(values, window=3):
    result = []
    for i in range(len(values)):
        start = max(0, i - window + 1)
        result.append(round(sum(values[start:i+1]) / (i - start + 1), 4))
    return result

def deduplicate(values):
    seen = set()
    return [v for v in values if not (v in seen or seen.add(v))]
