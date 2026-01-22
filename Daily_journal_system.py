journal_entries = []

def add_entry():
    date = input("Enter date: ")
    entry = input("Write journal entry: ")
    journal_entries.append({"date": date, "entry": entry})
    print("Journal entry saved")

def view_entries():
    if not journal_entries:
        print("No journal entries found")
    else:
        for j in journal_entries:
            print("Date:", j["date"])
            print("Entry:", j["entry"])
            print("----------------")

def main():
    while True:
        print("1. Add Journal Entry")
        print("2. View Journal Entries")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_entry()
        elif choice == "2":
            view_entries()
        elif choice == "3":
            break
        else:
            print("Invalid option")

main()
