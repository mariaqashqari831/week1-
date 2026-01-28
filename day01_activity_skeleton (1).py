"""
Day 1 Activity: Refactoring repeated code into functions.
Goal: Replace repeated stats logic with reusable functions.
"""

# Sample data
cat_a = [1, 2, 3, 4, 5]
cat_b = [10, 20, 30]

"""
Day 1 Activity: Refactoring repeated code into functions.
Goal: Replace repeated stats logic with reusable functions.
"""

cat_a = [1, 2, 3, 4, 5]
cat_b = [10, 20, 30]


def calculate_stats(data):
    mean = sum(data) / len(data)
    Max = max(data)
    return {f"mean: {mean}, max: {Max}"}

stats_a = calculate_stats(cat_a)
stats_b = calculate_stats(cat_b)

print("A:", stats_a)
print("B:", stats_b)
print("A",cat_a)
print("B",cat_b) 