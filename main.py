from calculator import calculate_emi, scheduler
from utils import save_to_csv

def main():
    print("\n=== Loan EMI Calculator ===\n")
    principal = float(input("Enter loan amount: "))
    rate = float(input("Enter annual interest rate (%): "))
    years = int(input("Enter loan tenure (in years): "))

    emi = calculate_emi(principal, rate, years)
    print(f"\nYour monthly EMI: ₹{emi:.2f}")

    schedule = scheduler(principal, rate, years)
    print("\nAmortization Schedule (First 5 Months):")
    print(schedule.head())

    save = input("\nSave full schedule to CSV? (y/n): ").lower()
    if save == "y":
        filename = input("Enter the file name ")
        save_to_csv(schedule, f"Schedules/{filename}.csv")

if __name__ == "__main__":
    main()
