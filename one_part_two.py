from collections import Counter
big_list = []
with open("input_one.txt", "r") as f:
    for number in f:
        big_list.append(number)
counts = Counter(big_list)
modes_tuples = counts.most_common()
three_modes_tuples = modes_tuples[-4:-1]
print(three_modes_tuples)
print(modes_tuples[-10:-1])
mode_multiplication = 1
for mode_tuple in three_modes_tuples:
    mode_multiplication = mode_multiplication * int(mode_tuple[0])
print(mode_multiplication)