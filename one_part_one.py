from collections import Counter
big_list = []
with open("one.txt", "r") as f:
    for number in f:
        big_list.append(number)
counts = Counter(big_list)
three_modes_tuples = counts.most_common(n=3)
mode_multiplication = 1
for mode_tuple in three_modes_tuples:
    mode_multiplication = mode_multiplication * int(mode_tuple[0])
print(mode_multiplication)