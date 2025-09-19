'''
Sliding Window / Hashing
Problem: Find the length of the longest substring with at most 2 distinct characters.
Input: "eceba" → Output: 3 ("ece").
'''

def main(input_str: str) -> str:
    freq = {}
    i = 0
    max_len = 0
    start_idx = 0

    for j, c in enumerate(input_str):
        freq[c] = freq.get(c, 0) + 1

        # shrink window if > 2 distinct
        while len(freq) > 2:
            left_char = input_str[i]
            freq[left_char] -= 1
            if freq[left_char] == 0:
                del freq[left_char]
            i += 1

        # update best
        if j - i + 1 > max_len:
            max_len = j - i + 1
            start_idx = i

    return input_str[start_idx:start_idx + max_len]



if __name__ == '__main__':
    test_1 = main("eceba")
    assert test_1 == "ece", f"Test case failed: expected ece, got {test_1}"
    print (test_1)

    test_2, result_2 = main("ccaabbb"),"aabbb"
    assert test_2 == result_2, f"Test case failed: expected {result_2}, got {test_2}"
    print (test_2)

    test_3, result_3 = main("abcabcabc"),["ab", "bc","ca"]
    assert test_3 in result_3, f"Test case failed: expected {result_3}, got {test_3}"
    print (test_3)

    test_4, result_4 = main("a"),["a"]
    assert test_4 in result_4, f"Test case failed: expected {result_4}, got {test_4}"
    print (test_4)

