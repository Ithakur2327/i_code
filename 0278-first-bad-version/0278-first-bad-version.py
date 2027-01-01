class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 0, n
        bad = n
        
        while left <= right:
            mid = (left + right) // 2
            
            if isBadVersion(mid):
                bad = mid
                right = mid - 1 
            else:
                left = mid + 1 
        
        return bad