class HitCounter:

    def __init__(self):
        """
        time complexity: O(1)
        space complexity: O(1)
        """
        self.hitCounter = {}

    def hit(self, timestamp: int) -> None:
        """
        time complexity: O(1)
        space complexity: O(1)
        """
        self.hitCounter[timestamp] = self.hitCounter.get(timestamp, 0) + 1

    def getHits(self, timestamp: int) -> int:
        """
        time complexity: O(300) -> O(1)
        space complexity: O(1)
        """
        total = 0
        # count the sum for the existing hits
        for t in range(timestamp - 300 + 1, timestamp+1):
            if t in self.hitCounter:
                total += self.hitCounter[t]

        return total



# Your HitCounter object will be instantiated and called as such:
# obj = HitCounter()
# obj.hit(timestamp)
# param_2 = obj.getHits(timestamp)
