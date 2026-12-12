def valid_anagram_sort(s, t):

    return sorted(s) == sorted(t)


print(valid_anagram_sort("anagram","nagaram"))
print(valid_anagram_sort("rat","car"))
print(valid_anagram_sort("aab","abb"))
