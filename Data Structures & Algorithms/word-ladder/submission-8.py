class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordList.append(beginWord)
        patterns_by_w = defaultdict(list)
        words_by_p = defaultdict(list)
        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + '*' + word[j+1:]
                patterns_by_w[word].append(pattern)
                words_by_p[pattern].append(word)
        
        count = 0
        visit = set(beginWord)
        q = deque([beginWord])
        while q:
            count += 1
            nq = deque()
            while q:
                word = q.popleft()
                print(count, word)
                if word == endWord:
                    return count
                for pattern in patterns_by_w[word]:
                    for neig in words_by_p[pattern]:
                        if neig not in visit:
                            visit.add(neig)
                            nq.append(neig)
            q = nq
        return 0