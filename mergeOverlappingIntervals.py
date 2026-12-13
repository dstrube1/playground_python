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

Why: 
"""

def merge(data: list[list[int]] | None) -> : list[list[int]]:
	if data is None or len(data) == 0 or len(data) == 1:
		return data
	sorted_data = sorted(data, key=lambda pair: pair[0])

	# a new merged result list, starting with the first element in data
	merged = []
	# Appending items like this so as to not modify the original
	merged.append([sorted_data[0][0], sorted_data[0][1]])
	#print("Initial merged list: ", merged)

	for i in range(1,len(sorted_data)):
		# Assume list structure is [[a,b], [b,c]]
		next_d = sorted_data[i]
		
		# merged[-1] : last item in merged
		if merged[-1][1] >= next_d[0]:
			# Overlap = merge
			merged[-1][1] = max(merged[-1][1], next_d[1])
		else:
			merged.append([next_d[0], next_d[1]])
	return merged


list1 =  [[1, 3], [2, 6], [8, 10], [15, 18]]
print("Start: ", list1)
result = merge(list1)
print("Result: ", result)
print("Was list1 modified?: ", list1) # No

# Unsorted overlaps: 
list1 = [[8, 10], [1, 3], [15, 18], [2, 6]]
print("Start: ", list1)
result = merge(list1)
print("Result: ", result)

# Touching endpoints (end == next_start) count as overlapping and merge:
list1 = [[1, 4], [4, 5]] 
print("Start: ", list1)
result = merge(list1)
print("Result: ", result)

# Nested / contained interval: 
list1 = [[1, 10], [2, 5]]
print("Start: ", list1)
result = merge(list1)
print("Result: ", result)

# Empty list
list1 = [] 
print("Start: ", list1)
result = merge(list1)
print("Result: ", result)

# Single item list
list1 = [[7, 9]]
print("Start: ", list1)
result = merge(list1)
print("Result: ", result)


"""
#breaks if first element is empty
list1 = [[], [7, 9]]
print("Start: ", list1)
result = merge(list1)
print("Result: ", result)

"""
