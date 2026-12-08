class TimeMap:

    def __init__(self):
        self.emotional_dict = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.emotional_dict[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        records = self.emotional_dict[key]

        start = 0
        end = len(records) - 1
        result = ""
        while start <= end:
            mid = (start + end) // 2
            mid_value, mid_timestamp = records[mid]
            if mid_timestamp <= timestamp:
                result = mid_value
                start = mid + 1
            else:
                end = mid - 1
        return result
