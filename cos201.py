def calculate_income_tax(filing_type, user_income):
    total_tax = 0

    if filing_type == 0:
        tax_levels = [
            (8350, 0.10),
            (33950, 0.15),
            (82250, 0.25),
            (171550, 0.28),
            (372950, 0.33),
            (float('inf'), 0.35)
        ]
    elif filing_type == 1:
        tax_levels = [
            (16700, 0.10),
            (67900, 0.15),
            (137050, 0.25),
            (208850, 0.28),
            (372950, 0.33),
            (float('inf'), 0.35)
        ]
    elif filing_type == 2:
        tax_levels = [
            (8350, 0.10),
            (33950, 0.15),
            (68525, 0.25),
            (104425, 0.28),
            (186475, 0.33),
            (float('inf'), 0.35)
        ]
    elif filing_type == 3:
        tax_levels = [
            (11950, 0.10),
            (45500, 0.15),
            (117450, 0.25),
            (190200, 0.28),
            (372950, 0.33),
            (float('inf'), 0.35)
        ]
    else:
        return None

    previous_limit = 0
    for limit, rate in tax_levels:
        if user_income > previous_limit:
            taxable_part = min(user_income, limit) - previous_limit
            total_tax += taxable_part * rate
            previous_limit = limit
        else:
            break

    return total_tax


print("0 - Single")
print("1 - Married filing jointly")
print("2 - Married filing separately")
print("3 - Head of household")

filing_type = int(input("Enter filing status: "))
user_income = float(input("Enter taxable income: "))

result = calculate_income_tax(filing_type, user_income)

if result is None:
    print("Filing status is invalid.")
else:
    print(f"Your total tax is: ${result:.2f}")
