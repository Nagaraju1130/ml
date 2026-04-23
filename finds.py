data = [
    ['Sunny', 'Warm', 'Normal', 'Strong', 'Yes'],
    ['Sunny', 'Warm', 'High', 'Strong', 'Yes'],
    ['Rainy', 'Cold', 'High', 'Strong', 'No'],
    ['Sunny', 'Warm', 'High', 'Strong', 'Yes']
]
hy = None
for ex in data:
    if ex[-1] == 'Yes':   
        if hy is None:
            hy = ex[:-1]
        else:
            for i in range(len(hy)):
                if hy[i] != ex[i]:
                    hy[i] = '?'   
print("Final Hypothesis:", hy)



