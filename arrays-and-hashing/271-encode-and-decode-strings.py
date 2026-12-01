from typing import List

# Own work solution
"""
class Solution:
    def encode(self, strs: List[str]) -> str:
        result = ""
        
        for text in strs:
            length = len(text)
            length_str = str(length).zfill(3)

            result += length_str + text

        return result

    def decode(self, s: str) -> List[str]:
        result = []

        i = 0
        while i < len(s):
            text_first_index = i + 3
            key = s[i:text_first_index]
            length = int(key)

            result.append(s[text_first_index:text_first_index + length])
            i = text_first_index + length
        
        return result
"""

# Final solution
class Solution:
    def encode(self, strs: List[str]) -> str:
        result = ""
        
        for text in strs:
            length = len(text)
            length_str = str(length)

            result += length_str + "#" + text

        return result

    def decode(self, s: str) -> List[str]:
        result = []

        i = 0
        j = 0
        while i < len(s):
            while s[j] != "#":
                j += 1
            
            length = int(s[i:j])
            
            i = j + 1
            result.append(s[i:i+length])
            j = i + length
            i = j
        
        return result
        

if __name__ == "__main__":
    solution = Solution()
    # print(solution.encode(["Hello", "World"]))
    # print(solution.decode(solution.encode(["Hello", "World"])))
    print(solution.decode(solution.encode(["Hello", "World", "Lol"])))
    # print(solution.decode(solution.encode([""])))