class Solution:
    def minWindow(self, s: str, t: str) -> str:
        target = Counter(t)
        state = defaultdict(int)
        start = 0
        best_start = 0
        curr_min = float('inf')

        for end in range(len(s)):
            state[s[end]] += 1

            while all(state[char] >= count
                      for char, count in target.items()):
                if end - start + 1 < curr_min:
                    curr_min = end - start + 1
                    best_start = start

                state[s[start]] -= 1
                start += 1

        if curr_min == float('inf'):
            return ""

        return s[best_start:best_start + curr_min]