import sqlite3

# ================= DATABASE CONNECTION =================
conn = sqlite3.connect("bloodbank.db")
cursor = conn.cursor()

# Create Donors Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS donors (
    donor_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    blood_group TEXT NOT NULL,
    contact TEXT NOT NULL
)
""")

# Create Blood Stock Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS blood_stock (
    blood_group TEXT PRIMARY KEY,
    units INTEGER NOT NULL
)
""")

conn.commit()

VALID_BLOOD_GROUPS = ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"]

# ================= FUNCTIONS =================

# Add Donor
def add_donor():
    name = input("Enter Donor Name: ").strip()

    if name == "":
        print("❌ Name cannot be empty!\n")
        return

    try:
        age = int(input("Enter Age: "))
        if age <= 0:
            print("❌ Age must be positive!\n")
            return
    except ValueError:
        print("❌ Invalid Age! Enter numeric value.\n")
        return

    blood_group = input("Enter Blood Group (A+, A-, B+, B-, O+, O-, AB+, AB-): ").upper()

    if blood_group not in VALID_BLOOD_GROUPS:
        print("❌ Invalid Blood Group!\n")
        return

    contact = input("Enter Contact: ").strip()
    if contact == "":
        print("❌ Contact cannot be empty!\n")
        return

    # Insert donor
    cursor.execute("INSERT INTO donors (name, age, blood_group, contact) VALUES (?, ?, ?, ?)",
                   (name, age, blood_group, contact))

    # Update stock
    cursor.execute("SELECT units FROM blood_stock WHERE blood_group=?", (blood_group,))
    result = cursor.fetchone()

    if result:
        cursor.execute("UPDATE blood_stock SET units = units + 1 WHERE blood_group=?", (blood_group,))
    else:
        cursor.execute("INSERT INTO blood_stock (blood_group, units) VALUES (?, 1)", (blood_group,))

    conn.commit()
    print("✅ Donor Added & Stock Updated Successfully!\n")


# View Donors
def view_donors():
    cursor.execute("SELECT * FROM donors")
    records = cursor.fetchall()

    if not records:
        print("No donors found.\n")
        return

    print("\n----- DONOR LIST -----")
    for row in records:
        print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Blood: {row[3]} | Contact: {row[4]}")
    print()


# Search Blood Group
def search_blood():
    group = input("Enter Blood Group to Search: ").upper()

    cursor.execute("SELECT units FROM blood_stock WHERE blood_group=?", (group,))
    result = cursor.fetchone()

    if result:
        print(f"Available Units of {group}: {result[0]}\n")
    else:
        print("❌ Blood Group Not Found!\n")


# View Blood Stock
def view_stock():
    cursor.execute("SELECT * FROM blood_stock")
    records = cursor.fetchall()

    if not records:
        print("No blood stock available.\n")
        return

    print("\n----- BLOOD STOCK -----")
    for row in records:
        print(f"Blood Group: {row[0]} | Units Available: {row[1]}")
    print()


# Delete Donor
def delete_donor():
    try:
        donor_id = int(input("Enter Donor ID to Delete: "))
    except ValueError:
        print("❌ Invalid ID!\n")
        return

    cursor.execute("SELECT blood_group FROM donors WHERE donor_id=?", (donor_id,))
    result = cursor.fetchone()

    if not result:
        print("❌ Donor Not Found!\n")
        return

    blood_group = result[0]

    cursor.execute("DELETE FROM donors WHERE donor_id=?", (donor_id,))
    cursor.execute("UPDATE blood_stock SET units = units - 1 WHERE blood_group=?", (blood_group,))
    conn.commit()

    print("✅ Donor Deleted & Stock Updated Successfully!\n")


# ================= MAIN MENU =================
def main():
    while True:
        print("===== BLOOD BANK MANAGEMENT SYSTEM =====")
        print("1. Add Donor")
        print("2. View Donors")
        print("3. Search Blood Group")
        print("4. View Blood Stock")
        print("5. Delete Donor")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_donor()
        elif choice == "2":
            view_donors()
        elif choice == "3":
            search_blood()
        elif choice == "4":
            view_stock()
        elif choice == "5":
            delete_donor()
        elif choice == "6":
            print("Exiting Program...")
            break
        else:
            print("❌ Invalid Choice!\n")


if __name__ == "__main__":
    main()
