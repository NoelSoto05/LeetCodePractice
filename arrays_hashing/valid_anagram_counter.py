from collections import Counter


def valid_anagram_counter(s, t):

    return Counter(s) == Counter(t)


print(valid_anagram_counter("anagram", "nagaram"))
print(valid_anagram_counter("rat", "car"))
print(valid_anagram_counter("aab", "abb"))
