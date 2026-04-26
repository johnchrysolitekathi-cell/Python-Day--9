import copy


def build_inventory():
    inventory = []

    product1 = {
        "name": "Laptop",
        "info": {
            "cost": 50000,
            "quantity": 10,
            "supplier": {"rating": 4.5}
        }
    }

    product2 = {
        "name": "Phone",
        "info": {
            "cost": 20000,
            "quantity": 25,
            "supplier": {"rating": 4.2}
        }
    }

    inventory.append(product1)
    inventory.append(product2)

    return inventory


def update_inventory(items, roll):
    pos = roll % len(items)

    i = 0
    while i < len(items):
        items[i]["info"]["cost"] = items[i]["info"]["cost"] * 0.9

        if i == pos:
            items[i]["info"]["quantity"] = items[i]["info"]["quantity"] - 5

        i += 1


def check_changes(base, new_data):
    diff = 0
    same = 0

    for i in range(len(base)):
        if base[i] != new_data[i]:
            diff += 1
        else:
            same += 1

    return diff, same


# Input
roll = int(input("Enter roll number: "))

# Create data
main_data = build_inventory()
backup_data = copy.deepcopy(main_data)

# Copies
copy1 = list(main_data)  # shallow copy
copy2 = copy.deepcopy(main_data)  # deep copy

# Apply updates
update_inventory(copy1, roll)
update_inventory(copy2, roll)

# Compare
res1 = check_changes(backup_data, copy1)
res2 = check_changes(backup_data, copy2)

# Output
print("\nOriginal Inventory:")
print(backup_data)

print("\nAfter Shallow Copy Modification:")
print(copy1)

print("\nAfter Deep Copy Modification:")
print(copy2)

print("\nShallow Copy Result:", res1)
print("Deep Copy Result:", res2)

print("\nConclusion:")
print("Shallow copy affects original data due to shared references.")
print("Deep copy keeps data independent.")
