class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sorted_speed = []
        stack = []
        n = len(position)
        for i in range(n):
            sorted_speed.append((position[i], speed[i]))
        sorted_speed = sorted(sorted_speed, key=lambda x:x[0])
        for p, s in sorted_speed:
            time = (target - p) / s
            while stack != [] and stack[-1] <= time:
                stack.pop()
            stack.append(time)

        return len(stack)