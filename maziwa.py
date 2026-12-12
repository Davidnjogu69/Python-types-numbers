# Maziwa Log: prints a milk delivery slip (Week 1, Day 1)

COOPERATIVE = "Mlima Fresh Dairy Cooperative, Njabini"
PRICE_PER_LITRE = 52.0     # KSh paid to the farmer
TRANSPORT_PER_LITRE = 3.0  # KSh kept for the milk lorry

print(COOPERATIVE)
print("Milk delivery slip")
print()

farmer = input("Farmer name: ").strip().title()
can_number = int(input("Can number: "))
litres = float(input("Litres delivered: "))

gross = litres * PRICE_PER_LITRE
transport = litres * TRANSPORT_PER_LITRE
net = gross - transport
line = "-" * 30

print(line)
print(f"Farmer:  {farmer}")
print(f"Can:     {can_number:03}")
print(f"Litres:  {litres:>12.1f}")
print(f"Gross:   KSh {gross:>8,.2f}")
print(f"Lorry:   KSh {transport:>8,.2f}")
print(f"Net pay: KSh {net:>8,.2f}")
print(line)
print(f"Rate:     KSh {PRICE_PER_LITRE:,.2f}")
