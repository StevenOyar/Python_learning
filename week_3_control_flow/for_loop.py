names = ["steven", "oyaro", "Nala", "faith", "chep"]
# for loop
for item in names:
    print("Name: ", item)


# loops with break
# break statement will terminate the loop immediately when encountered.
for number in range(1, 15):
    if number == 11:
        print("Break the loop at the 8")
        break
    elif number % 2 == 0:
        print(f"skipping {number}: its even number.")
        continue
    print(f"processing number: {number}...")
