
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print("Set A:", A)
print("Set B:", B)

print("Union:", A.union(B))
print("Intersection:", A.intersection(B))
print("Difference:", A.difference(B))
print("Symmetric Difference:", A.symmetric_difference(B))

A.add(70)
print("After add:", A)

A.update([80, 90])
print("After update:", A)

A.remove(20)
print("After remove:", A)

A.discard(100)
print("After discard:", A)

print("Is Subset:", {10, 30}.issubset(A))
print("Is Superset:", A.issuperset({10, 30}))
print("Is Disjoint:", A.isdisjoint(B))

print("Length:", len(A))
print("Copy:", A.copy())

A.clear()
print("After clear:", A)
