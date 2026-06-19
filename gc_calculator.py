dna = input("Enter DNA Sequence: ").upper()

length = len(dna)

g = dna.count("G")
c = dna.count("C")
a = dna.count("A")
t = dna.count("T")

gc = ((g + c) / length) * 100
at = ((a + t) / length) * 100

print("Sequence Length:", length)
print("GC Content:", round(gc, 2), "%")
print("AT Content:", round(at, 2), "%")