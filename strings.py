farmer = "  wanjiku njoroge "
clean = farmer.strip().title()

print(clean)              # Wanjiku Njoroge
print(len(clean))         # 15
print(clean.upper())      # WANJIKU NJOROGE
print("Njoroge" in clean) # True
print("=" * 20)           # a line of 20 = signs


name = "Wanjiku Njoroge"
litres = 23.5
amount = litres * 52

print(f"{name} delivered {litres} litres")
print(f"Pay: KSh {amount:,.2f}")
print(f"Twice as much: {litres * 2} litres")
print(f"[{litres:>8.1f}]")
print(f"[{name:<18}]")
print(f"{1500000:,}")