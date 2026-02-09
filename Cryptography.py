import hashlib

# -----------------------------
# Vehicle Storage
# -----------------------------
vehicles = {}

# -----------------------------
# SHA-256 Hashing
# -----------------------------
def sha256_hash():
    message = input("Enter message to hash: ")
    hash_value = hashlib.sha256(message.encode()).hexdigest()
    print("\nSHA-256 Hash:")
    print(hash_value, "\n")

# -----------------------------
# Digital Signature (Pure Python)
# -----------------------------
def digital_signature():
    print("\nGenerating private and public keys...")

    private_key = "my_private_key_123"
    public_key = "my_private_key_123"  # simplified for demo

    message = input("Enter message to sign: ")

    signature = hashlib.sha256((message + private_key).encode()).hexdigest()
    print("\nSignature generated.")

    verify = hashlib.sha256((message + public_key).encode()).hexdigest()

    if signature == verify:
        print("Signature Verification: VALID ✅\n")
    else:
        print("Signature Verification: INVALID ❌\n")

# -----------------------------
# Vehicle Registration
# -----------------------------
def register_vehicle():
    plate = input("Enter Vehicle Number Plate: ").upper()

    if plate in vehicles:
        print("❌ Vehicle already registered\n")
        return

    owner = input("Enter Owner Name: ")
    model = input("Enter Vehicle Model: ")

    vehicles[plate] = {"Owner": owner, "Model": model}
    print("✅ Vehicle Registered Successfully\n")

def retrieve_vehicle():
    plate = input("Enter Vehicle Number Plate: ").upper()

    if plate in vehicles:
        print("\nOwner:", vehicles[plate]["Owner"])
        print("Model:", vehicles[plate]["Model"], "\n")
    else:
        print("❌ Vehicle not found\n")

# -----------------------------
# Menu
# -----------------------------
def menu():
    while True:
        print("===== MENU =====")
        print("1. Generate SHA-256 Hash")
        print("2. Digital Signature")
        print("3. Register Vehicle")
        print("4. Retrieve Vehicle")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            sha256_hash()
        elif choice == "2":
            digital_signature()
        elif choice == "3":
            register_vehicle()
        elif choice == "4":
            retrieve_vehicle()
        elif choice == "5":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice\n")

if __name__ == "__main__":
    menu()
