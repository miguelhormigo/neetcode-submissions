class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordList.append(beginWord)
        adj = defaultdict(list)
        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + '*' + word[j+1:]
                adj[pattern].append(word)
        
        visit = set()
        res = 1
        q = deque([beginWord])
        while q:
            res += 1
            for _ in range(len(q)):
                word = q.popleft()
                visit.add(word)
                for j in range(len(word)):
                    pattern = word[:j] + '*' + word[j+1:]
                    for new_w in adj[pattern]:
                        if new_w not in visit:
                            if new_w == endWord:
                                return  res
                            q.append(new_w)
        return 0