from pyswip import Prolog

prolog = Prolog()
prolog.consult("legal_module/legal.pl")

# Loan Eligibility Function
def check_loan(name):
    name = name.lower()

    income = input("Has income? (yes/no): ").lower()
    credit = input("Good credit score? (yes/no): ").lower()
    default = input("Any previous default? (yes/no): ").lower()

    prolog.retractall(f"income({name})")
    prolog.retractall(f"good_credit({name})")
    prolog.retractall(f"no_default({name})")

    if income == "yes":
        prolog.assertz(f"income({name})")
    if credit == "yes":
        prolog.assertz(f"good_credit({name})")
    if default == "no":
        prolog.assertz(f"no_default({name})")

    result = list(prolog.query(f"loan_eligible({name})"))

    if result:
        print("\n Loan Status: Eligible for Loan")
    else:
        print("\n Loan Status: Not Eligible for Loan")

# Bail Eligibility Function
def check_bail(name):
    name = name.lower()

    record = input("Does the person have a criminal record? (yes/no): ").lower()

    prolog.retractall(f"criminal_record({name})")

    if record == "yes":
        prolog.assertz(f"criminal_record({name})")

    result = list(prolog.query(f"bail_eligible({name})"))

    if result:
        print("\n Bail Status: Eligible for Bail")
    else:
        print("\n Bail Status: Not Eligible for Bail")

# Main Menu
while True:
    print("\n===== AI Legal Reasoning System =====")
    print("1. Check Loan Eligibility")
    print("2. Check Bail Eligibility")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        check_loan(name)

    elif choice == "2":
        name = input("Enter name: ")
        check_bail(name)

    elif choice == "3":
        print("Exiting program...")
        break

    else:
        print("Invalid choice, try again.")