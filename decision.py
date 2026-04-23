#decision tree
import math
data = [
    ["Sunny","Hot","High","Weak","No"],
    ["Sunny","Hot","High","Strong","No"],
    ["Rainy","Hot","High","Weak","Yes"],
    ["Rainy","Mild","High","Weak","Yes"]
]

attributes = ["Outlook","Temperature","Humidity","Wind"]

def entropy(data):
    total = len(data)
    yes = 0
    no = 0
    for row in data:
        if row[-1] == "Yes":
            yes += 1
        else:
            no += 1
            
    def calc(p):
        if p == 0:
            return 0
        return -p * math.log2(p)
    return calc(yes/total) + calc(no/total)

def info_gain(data, index):
    total_entropy = entropy(data)
    total = len(data)
    values = []
    for row in data:
        if row[index] not in values:
            values.append(row[index])
    weighted_entropy = 0
    for v in values:
        subset = []
        for row in data:
            if row[index] == v:
                subset.append(row)
        weighted_entropy += (len(subset)/total) * entropy(subset)
    return total_entropy - weighted_entropy

print("Total Entropy:", entropy(data))
index = 0
for i in range(len(attributes)):
    print(attributes[i], "Gain: ", info_gain(data,i))
    if info_gain(data,i) > info_gain(data,index):
        index = i
print("Best Attribute:", attributes[index])