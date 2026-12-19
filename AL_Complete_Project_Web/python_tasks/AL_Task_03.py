from decimal import Decimal, InvalidOperation, ROUND_FLOOR, ROUND_HALF_UP

CURRENCY = "₹"
CENT = Decimal("0.01")


def to_money(amount):
    """Convert an amount to two decimal places."""
    return Decimal(str(amount)).quantize(CENT, rounding=ROUND_HALF_UP)


def calculate_tip(bill_amount, tip_percentage):
    """Return the tip amount for a bill and percentage."""
    bill = to_money(bill_amount)
    percentage = Decimal(str(tip_percentage))

    if bill < 0 or percentage < 0:
        raise ValueError("Bill amount and tip percentage cannot be negative.")

    return to_money(bill * percentage / Decimal("100"))


def split_by_weights(total_amount, weights):
    """Split money by weights and make sure the shares add up exactly."""
    total = to_money(total_amount)
    clean_weights = [Decimal(str(weight)) for weight in weights]

    if not clean_weights:
        raise ValueError("At least one person is required.")
    if any(weight < 0 for weight in clean_weights):
        raise ValueError("Shares cannot be negative.")

    weight_total = sum(clean_weights)
    if weight_total == 0:
        raise ValueError("The total of the shares must be greater than zero.")

    total_cents = int(total * 100)
    exact_cents = [Decimal(total_cents) * weight / weight_total for weight in clean_weights]
    whole_cents = [int(value.to_integral_value(rounding=ROUND_FLOOR)) for value in exact_cents]

    cents_left = total_cents - sum(whole_cents)
    order = sorted(
        range(len(clean_weights)),
        key=lambda index: exact_cents[index] - whole_cents[index],
        reverse=True,
    )

    for index in order[:cents_left]:
        whole_cents[index] += 1

    return [Decimal(value) / 100 for value in whole_cents]


def split_bill(total_amount, number_of_people):
    """Return an equal split of the bill, including any leftover paise."""
    if number_of_people < 1:
        raise ValueError("Number of people must be at least one.")

    return split_by_weights(total_amount, [Decimal("1")] * number_of_people)


def calculate_final_shares(bill_amount, tip_percentage, number_of_people, custom_shares=None):
    """Return each person's bill share, tip share and final amount."""
    bill = to_money(bill_amount)
    tip = calculate_tip(bill, tip_percentage)

    if number_of_people < 1:
        raise ValueError("Number of people must be at least one.")

    if custom_shares is None:
        bill_shares = split_bill(bill, number_of_people)
    else:
        bill_shares = [to_money(share) for share in custom_shares]
        if len(bill_shares) != number_of_people:
            raise ValueError("The number of custom shares must match the number of people.")
        if any(share < 0 for share in bill_shares):
            raise ValueError("A person's share cannot be negative.")
        if sum(bill_shares) != bill:
            raise ValueError("Custom shares must add up to the bill amount.")

    tip_shares = split_by_weights(tip, bill_shares)
    final_shares = [to_money(bill_part + tip_part)
                    for bill_part, tip_part in zip(bill_shares, tip_shares)]

    return {
        "bill_amount": bill,
        "tip_percentage": Decimal(str(tip_percentage)),
        "tip_amount": tip,
        "total_amount": to_money(bill + tip),
        "bill_shares": bill_shares,
        "tip_shares": tip_shares,
        "final_shares": final_shares,
    }


def get_amount(prompt, allow_zero=False):
    """Ask until the user enters a valid amount."""
    while True:
        raw_value = input(prompt).strip().replace(",", "")
        try:
            amount = Decimal(raw_value)
            if not amount.is_finite():
                raise InvalidOperation
            amount = to_money(amount)
            if amount < 0 or (amount == 0 and not allow_zero):
                print("Enter an amount greater than zero." if not allow_zero else "Enter zero or a positive amount.")
                continue
            return amount
        except (InvalidOperation, ValueError):
            print("Please enter a valid number, for example 850 or 850.50.")


def get_tip_percentage():
    while True:
        raw_value = input("Tip percentage (for example, 10 or 12.5): ").strip()
        try:
            percentage = Decimal(raw_value)
            if not percentage.is_finite() or percentage < 0 or percentage > 100:
                print("Enter a percentage between 0 and 100.")
                continue
            return percentage
        except InvalidOperation:
            print("Please enter a valid percentage.")


def get_number_of_people():
    while True:
        try:
            number = int(input("Number of people: ").strip())
            if number < 1:
                print("There must be at least one person.")
                continue
            return number
        except ValueError:
            print("Please enter a whole number, such as 3.")


def get_names(number_of_people):
    names = []
    for index in range(number_of_people):
        name = input(f"Name of person {index + 1}: ").strip()
        names.append(name if name else f"Person {index + 1}")
    return names


def get_custom_shares(names, bill_amount):
    """Collect unequal bill shares and check that they match the bill."""
    while True:
        shares = []
        print("\nEnter each person's part of the bill (before tip).")

        for name in names:
            share = get_amount(f"{name}'s share: ", allow_zero=True)
            shares.append(share)

        entered_total = sum(shares)
        if entered_total == bill_amount:
            return shares

        difference = to_money(bill_amount - entered_total)
        print(f"Those shares add up to {CURRENCY}{entered_total:,.2f}, but the bill is {CURRENCY}{bill_amount:,.2f}.")
        if difference > 0:
            print(f"There is {CURRENCY}{difference:,.2f} left to assign. Please enter the shares again.")
        else:
            print(f"The shares are {CURRENCY}{abs(difference):,.2f} over the bill. Please enter them again.")


def show_breakdown(names, result):
    print("\n" + "=" * 66)
    print("BILL BREAKDOWN")
    print("=" * 66)
    print(f"{'Name':<18} {'Bill share':>14} {'Tip':>12} {'Total':>14}")
    print("-" * 66)

    for name, bill_part, tip_part, final_part in zip(
        names, result["bill_shares"], result["tip_shares"], result["final_shares"]
    ):
        bill_text = f"{CURRENCY}{bill_part:,.2f}"
        tip_text = f"{CURRENCY}{tip_part:,.2f}"
        total_text = f"{CURRENCY}{final_part:,.2f}"
        print(f"{name[:18]:<18} {bill_text:>14} {tip_text:>12} {total_text:>14}")

    print("-" * 66)
    print(f"{'Bill amount:':<25}{CURRENCY}{result['bill_amount']:,.2f}")
    print(f"{'Tip (' + str(result['tip_percentage']) + '%):':<25}{CURRENCY}{result['tip_amount']:,.2f}")
    print(f"{'Total with tip:':<25}{CURRENCY}{result['total_amount']:,.2f}")
    print("=" * 66)


def main():
    print("=" * 46)
    print("             TIP & SPLIT CALCULATOR")
    print("=" * 46)

    bill_amount = get_amount("Enter the total bill amount: ")
    tip_percentage = get_tip_percentage()
    number_of_people = get_number_of_people()
    names = get_names(number_of_people)

    print("\nChoose how to split the bill:")
    print("1. Split equally")
    print("2. Enter a different share for each person")

    while True:
        choice = input("Your choice (1 or 2): ").strip()
        if choice in ("1", "2"):
            break
        print("Please choose 1 or 2.")

    custom_shares = None
    if choice == "2":
        custom_shares = get_custom_shares(names, bill_amount)

    result = calculate_final_shares(
        bill_amount,
        tip_percentage,
        number_of_people,
        custom_shares,
    )
    show_breakdown(names, result)
    print("Each person's total includes their share of the tip.")
    print("Thanks for using the calculator.")


if __name__ == "__main__":
    main()
