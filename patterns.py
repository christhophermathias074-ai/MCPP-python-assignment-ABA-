
#Q2: MULTIPLICATION TABLES USING NESTED LOOPS

print("Multiplication tables from 1 to 10")
print("    ", end="")
for table in range(1, 11):
    print(f"{table:4}", end="")
print()

for multiplier in range(1, 11):
    print(f"{multiplier:4}", end="")
    for table in range(1, 11):
        print(f"{table * multiplier:4}", end="")
    print()
