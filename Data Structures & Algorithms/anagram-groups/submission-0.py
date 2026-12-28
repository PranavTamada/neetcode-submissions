class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anags = defaultdict(list)
        result = []
        for string in strs:
            anags[''.join(sorted(string))].append(string)
        for key in anags.keys():
            result.append(anags[key])
        return result