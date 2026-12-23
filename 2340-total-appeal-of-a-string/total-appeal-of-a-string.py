class Solution:
    def appealSum(self, s: str) -> int:
        
        #brute force as you

        # size = len(s)
        # ans = 0
        # for i in range(size):
        #     count_ch = set()
        #     for j in range(i,size):
        #         count_ch.add(s[j])
        #         print(count_ch )
        #         ans += len(count_ch)

        # return ans


        last = [0] * 26
        cur = ans = 0
        for i, ch in enumerate(s):
            c = ord(ch) - 97
            cur += i + 1 - last[c]
            ans += cur
            last[c] = i + 1
        return ans
