print(7 / 2, 7 // 2, 7 % 2, 2 ** 10)
print(10 / 2)
print(round(2.5), round(3.5), round(18.456, 2))
print(0.1 + 0.2)

litres_delivered = 37
can_capacity = 10
full_cans = litres_delivered // can_capacity
litres_left_over = litres_delivered % can_capacity
print(f"Full cans: {full_cans}")
print(f"Litres left over: {litres_left_over}")