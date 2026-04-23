def mean(d):
    return sum(d) / len(d)
    
def median(d):
    d = sorted(d)
    n = len(d)
    if n % 2 == 0 :
        return (d[n//2] + d[n//2 - 1]) / 2 
    else:
        return d[n//2]

def mode(d):
    freq = {}
    for x in d:
        freq[x] = freq.get(x, 0) + 1
    m = max(freq.values())
    return [k for k, v in freq.items() if v == m]

def variance(d):
    m = mean(d)
    return sum((x - m) ** 2 for x in d) / (len(d) - 1)

def std(d):
    return variance(d) ** 0.5

nominal = input("Nominal: ").split()
ordinal = list(map(float, input("Ordinal: ").split()))

discrete = list(map(float, input("Discrete: ").split()))
continuous = list(map(float, input("Continuous: ").split()))
interval = list(map(float, input("Interval: ").split()))
ratio = list(map(float, input("Ratio: ").split()))

print("\nNominal Mode:", mode(nominal))

print("\nOrdinal Median:", median(ordinal))
print("Ordinal Mode:", mode(ordinal))

numeric_data = {
    "Discrete": discrete,
    "Continuous": continuous,
    "Interval": interval,
    "Ratio": ratio
}
for name,d in numeric_data.items():
    print(f"\n{name} Data:")
    print("Mean:", mean(d))
    print("Median:", median(d))
    print("Mode:", mode(d))
    print("Variance:", variance(d))
    print("Std Dev:", std(d))