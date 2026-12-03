class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        start = 1  # 最慢的速度
        end = max(piles)  # 最快的速度

        while start < end:
            k = (start + end) // 2
            hours = sum((pile + k - 1) // k for pile in piles)  # 需要花費的時間總和

            if hours > h:
                start = k + 1
            else:
                end = k
        return start