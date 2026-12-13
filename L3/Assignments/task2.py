scores = [15, 18, 12, 20, 16]

scores.append(19)
print(scores)

scores.remove(12)
print(scores)

scores[1] = 17
print(scores)

scores.insert(2, 14)
print(scores)

scores.sort()
print(scores)

scores.reverse()
print(scores)

print("Number of elements:", len(scores))
