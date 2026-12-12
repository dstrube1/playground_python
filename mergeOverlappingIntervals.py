#mergeOverlappingIntervals.py
# Merge Overlapping Intervals
"""
Given a list of intervals where each interval is represented as a pair [start, end] 
(with start <= end), return a new list of non-overlapping intervals that cover all 
the intervals in the input.

Example 1
Input: [[1, 3], [2, 6], [8, 10], [15, 18]]

Output: [[1, 6], [8, 10], [15, 18]]

Why: [1, 3] and [2, 6] overlap at 2..3, so they merge into [1, 6].

Example 2
Input: [[1, 4], [4, 5]]

Output: [[1, 5]]

Why: Touching endpoints (end == next_start) count as overlapping and merge.
"""

def merge(data):
	if data is None or len(data) == 0 or len(data) == 1:
		return data
	sorted_data = sorted(data, key=lambda pair: pair[0])

	# a new merged result list, starting with the first element in data
	merged = list(sorted_data[0])

	for i in range(1,len(sorted_data)):
		if i == len(sorted_data):
			# done
			break
		# Assume list structure is [[a,b], [b,c]]
		next_d = sorted_data[i]
		
		if (merged[i-1][1] >= next_d[0]):
			# Overlap = merge
			merged[i-1][1] = max(merged[-1][1], next_d[1])
		else:
			merged.append(next_d)

list0 =  [[1, 3], [2, 6], [8, 10], [15, 18]]

list1 = list0.copy()
print("Start: ", list1)
#
result = merge(list1)
#
print("Result: ", result)


