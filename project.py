# Simple Recyclable vs Non-Recyclable Classifier (Rule-Based)

def classify(item):
    item = item.lower()

    recyclable_keywords = [
        "plastic", "bottle", "paper", "cardboard", "glass", 
        "metal", "steel", "tin", "aluminium", "can", "jar",
        "newspaper", "magazine", "box"
    ]

    non_recyclable_keywords = [
        "food", "peel", "banana", "chips", "packet", "thermocol",
        "styrofoam", "cloth", "ceramic", "waste", "organic",
        "leftover", "tissue", "sanitary", "diaper"
    ]

    # check recyclable
    for word in recyclable_keywords:
        if word in item:
            return "recyclable"

    # check non-recyclable
    for word in non_recyclable_keywords:
        if word in item:
            return "non_recyclable"

    # fallback — ALWAYS give a result
    return "non_recyclable (by default, no recycling properties found)"


print("\nRecycle Classifier Ready!")
print("Type 'exit' to stop.\n")

while True:
    item = input("Enter an item: ").strip()
    if item.lower() == "exit":
        break

    result = classify(item)
    print(f"Result: {result}\n")
