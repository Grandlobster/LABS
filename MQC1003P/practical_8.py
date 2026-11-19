def naive_search(text, pattern):
    n, m = len(text), len(pattern)
    positions, comparisons = [], 0
    for s in range(n - m + 1):            
        j = 0
        while j < m:
            comparisons += 1
            if text[s + j] != pattern[j]:
                break
            j += 1
        if j == m:
            positions.append(s)
    return positions, comparisons
def compute_lps(pattern):
    """lps[i] = length of longest proper prefix which is also a suffix."""
    m = len(pattern)
    lps = [0] * m
    length, i = 0, 1
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length != 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1
    return lps
def kmp_search(text, pattern):
    n, m = len(text), len(pattern)
    lps = compute_lps(pattern)
    positions, comparisons = [], 0
    i = j = 0
    while i < n:
        comparisons += 1
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == m:
                positions.append(i - j)
                j = lps[j - 1]
        elif j != 0:
            j = lps[j - 1]
        else:
            i += 1
    return positions, comparisons, lps
text = "ABABDABACDABABCABABABABCABAB"
pattern = "ABABCABAB"
print("Text    :", text)
print("Pattern :", pattern)
pos, comp = naive_search(text, pattern)
print("\n(i) Naive String Matching")
print("  Pattern found at index(es):", pos)
print("  Character comparisons     :", comp)
pos, comp, lps = kmp_search(text, pattern)
print("\n(ii) KMP String Matching")
print("  LPS array                 :", lps)
print("  Pattern found at index(es):", pos)
print("  Character comparisons     :", comp)
