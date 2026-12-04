from collections import Counter

counts = Counter(int(line) for line in open("input.txt"))

first = second = third = (float('inf'), 0)

for num, freq in counts.items():
    item = (freq, num)
    if item < first:
        first, second, third = item, first, second
    elif item < second:
        second, third = item, second
    elif item < third:
        third = item

print(first[1] * second[1] * third[1])
