# class Solution:
    # def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
    #     seen = {}
    #     for word in strs:
    #         key = ''.join(sorted(word))
    #         if key in seen:
    #             seen[key].append(word)
    #         else:
    #             seen[key] = [word]
    #     return list(seen.values())
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for word in strs:
            count = [0] * 26  # frequency of 'a' through 'z'
            for ch in word:
                count[ord(ch) - ord('a')] += 1
            groups[tuple(count)].append(word)

        return list(groups.values())