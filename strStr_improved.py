class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        """
        Find the index of the first occurrence of needle in haystack.
        Return -1 if needle is not part of haystack.
        """
        # Edge cases
        if not needle:
            return 0
        if len(needle) > len(haystack):
            return -1
        
        # Simple sliding window approach
        for i in range(len(haystack) - len(needle) + 1):
            if haystack[i:i + len(needle)] == needle:
                return i
        
        return -1

    def strStr_optimized(self, haystack: str, needle: str) -> int:
        """
        More efficient version using character-by-character comparison
        to avoid creating substrings.
        """
        if not needle:
            return 0
        if len(needle) > len(haystack):
            return -1
        
        for i in range(len(haystack) - len(needle) + 1):
            # Check if all characters match
            match = True
            for j in range(len(needle)):
                if haystack[i + j] != needle[j]:
                    match = False
                    break
            
            if match:
                return i
        
        return -1

    def strStr_builtin(self, haystack: str, needle: str) -> int:
        """
        Using Python's built-in find method (most efficient for interviews)
        """
        return haystack.find(needle)


# Test cases
if __name__ == "__main__":
    solution = Solution()
    
    test_cases = [
        ("sadbutsad", "sad", 0),
        ("leetcode", "leeto", -1),
        ("hello", "ll", 2),
        ("", "", 0),
        ("a", "a", 0),
        ("abc", "c", 2)
    ]
    
    for haystack, needle, expected in test_cases:
        result1 = solution.strStr(haystack, needle)
        result2 = solution.strStr_optimized(haystack, needle)
        result3 = solution.strStr_builtin(haystack, needle)
        
        print(f"haystack='{haystack}', needle='{needle}'")
        print(f"Expected: {expected}, Got: {result1}, {result2}, {result3}")
        print(f"All correct: {result1 == result2 == result3 == expected}")
        print()