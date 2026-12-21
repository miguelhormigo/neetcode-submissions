class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        counter = {}
        i = 0
        res = 0

        for j in range(len(fruits)):
            counter[fruits[j]] = counter.get(fruits[j], 0) + 1

            while len(counter) > 2:
                counter[fruits[i]] -= 1
                if counter[fruits[i]] == 0:
                    del counter[fruits[i]]
                i += 1
            
            res = max(res, j - i + 1)
        
        return res