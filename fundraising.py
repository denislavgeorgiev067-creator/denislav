class FundraisingCampaign:

    def __init__(self, target=1000):
        self.target = target
        self.total_raised = 0

    def add_donation(self, amount):

        if amount <= 0:
            return False

        self.total_raised += amount
        return True

    def get_total_raised(self):
        return self.total_raised

    def get_progress_percentage(self):

        return (self.total_raised / self.target) * 100


def main():

    campaign = FundraisingCampaign()

    while True:

        print("\n=== Charity Fundraising Tracker ===")
        print("A. Add Donation")
        print("B. View Total Raised")
        print("C. View Campaign Progress")
        print("D. Exit")

        choice = input("Enter your choice: ")

        if choice == "A":

            try:
                amount = float(input("Enter donation amount (£): "))
            except ValueError:
                print("Please enter a valid amount.")
                continue

            if campaign.add_donation(amount):
                print("Donation added successfully.")
            else:
                print("Donation amount must be greater than zero.")

        elif choice == "B":

            print(
                f"Total Raised: £{campaign.get_total_raised():.2f}"
            )

        elif choice == "C":

            print(
                f"Campaign Progress: "
                f"{campaign.get_progress_percentage():.1f}%"
            )

        elif choice == "D":

            print("Thank you for using the system.")
            break

        else:

            print("Invalid choice.")


if __name__ == "__main__":
    main()