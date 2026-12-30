last_year = 500
field1 =120
field2 =85
field3 =150
field4 =95
field5 =110
total = field1 + field2 + field3 + field4 + field5
average = total/5
print("total harvest:", total, "kg")
print("average harvest", average, "kg")
price_per_kg =15
earnings = total * price_per_kg
print("ernings:", earnings, "Rs.")
bags = total // 25
leftover = total % 25
print("bags filled in total:", bags)
print("leftover harvest:", leftover, "kg")
print("Same as last year", total==last_year)
print("greater than last year", total>last_year)
print("Atleast as good", total>= 400)
total += 30
print("after bonus crop, total is", total)
total -= 15
print("after seed reserves, the crops left are", total)
bags = total// 25
print("final bags packed:", bags)