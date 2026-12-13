Nu = int(input())
row = input()
Numbers = [int(num)for num in row.split()]
p = []

np = []

for num in Numbers:
    if num %2 == 0:
        p.append(num)
    else:
        np.append(num)

np = sorted(np)
p = sorted(p,reverse = True)
answer = ""
for num in np:
    answer += str(num)
    answer += " "
for num in p:
    answer += str(num)
    answer += " "
print(answer)