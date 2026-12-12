from collections import Counter
from arrays_hashing.two_sum_brute import two_sum
from arrays_hashing.two_sum_dict import two_sum_dict

words = ["a", "b", "a", "c", "a"]
counts = {}

for w in words:
    counts[w] = counts.get(w, 0)+1


print(counts)

c = Counter(words)

print(c)


print("Brute Force version: ")
print(two_sum([3, 5], 6))
print(two_sum([1, 2, 3, 4], 7))
print(two_sum([2, 7, 11, 15], 9))

print("Dict version: ")

print(two_sum_dict([3, 5], 6))
print(two_sum_dict([1, 2, 3, 4], 7))
print(two_sum_dict([2, 7, 11, 15], 9))
