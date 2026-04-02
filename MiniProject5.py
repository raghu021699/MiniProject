#Unique Visitor Counter

visitors = set()
for i in range(5):
    name = input("Enter visitor name: ")
    visitors.add(name)

print("Unique Visitors:")
for v in visitors:
    print(v)