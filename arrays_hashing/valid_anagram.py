

def valid_anagram(s, t):

    first = {}
    second = {}

    if len(s) != len(t):
        return False

    for ch in s:
        first[ch] = first.get(ch, 0)+1

    for ch in t:
        second[ch] = second.get(ch, 0)+1

    return first == second


print(valid_anagram("cat", "tac"))
print(valid_anagram("rat", "car"))
print(valid_anagram("ab", "abc"))
