class Solution:
    def distanceBetweenBusStops(self, distance: List[int], start: int, destination: int) -> int:
        total = sum(distance)

        if start > destination:
            start, destination = destination, start

        clockwise = sum(distance[start:destination])

        anticlockwise = total - clockwise

        return min(clockwise, anticlockwise)