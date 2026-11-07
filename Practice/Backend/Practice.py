def digit_or_not(amount):
    if amount.isdigit():
        return int(amount)
    else:
        print("\nWrong Input, provide Integer\n")
        return digit_or_not(input())

def response(reply):
    if reply.lower() == "yes":
        print("\nEnter your monthly Amount: \n")
        return digit_or_not(input())
    elif reply.lower() == "no":
        return 0
    else:
        print("\nWrong Input\n")
        return response(input("Enter Yes / No: "))

def own_house():
    print("\nAverage monthly House Maintenance: \n")
    house_maintenance = digit_or_not(input())
    
    print("\nIs there any House Loan? (Yes / No): \n")
    house_loan = response(input())

    return house_maintenance + house_loan

def rent_house():
    print("\nProvide your monthly Rent: \n")
    monthly_rent = digit_or_not(input())
    
    print("\nMonthly Maintenance Charges: \n")
    maintenance_charges = digit_or_not(input())
    
    return monthly_rent + maintenance_charges

def housing():
    print("\nDo you own a House? (Yes / No): \n")
    housing_response = input()
    if housing_response.lower() == "yes":
        return own_house()
    elif housing_response.lower() == "no":
        return rent_house()
    else:
        print("\nWrong Input\n")
        return housing()

def food():
    print("\nEnter the approximate amount you spend on FOOD every month:\n")
    print("\nAmount spent on Groceries: \n")
    groceries = digit_or_not(input())

    print("\nAmount spent on Outside Food / Dine In: \n")
    outside_food = digit_or_not(input())

    print("\nAmount spent on Food Delivery: \n")
    food_delivery = digit_or_not(input())

    print("\nAmount spent on Snacks: \n")
    snacks = digit_or_not(input())

    print("\nAmount spent on Beverages: \n")
    beverages = digit_or_not(input())
    
    return groceries + outside_food + food_delivery + snacks + beverages

def own_vehicle():
    print("\nNumber of vehicles you own: \n")
    no_of_vehicles = digit_or_not(input())
    
    print("\nFuel Expenses for a vehicle each month: \n")
    fuel_expenses = digit_or_not(input())
    total_fuel_expenses = no_of_vehicles * fuel_expenses
    
    print("\nApproximate Fuel Expenses:", total_fuel_expenses)
    
    print("\nService / Maintenance cost per vehicle per month: \n")
    service_charges = digit_or_not(input())
    total_service_charges = no_of_vehicles * service_charges
    
    print("\nApproximate Maintenance Cost:", total_service_charges)
    
    print("\nProvide your each Vehicle Insurance:\n")

    vehicle_insurance = 0
    for vehicle in range(no_of_vehicles):
        print("Provide the Insurance amount: \n")
        vehicle_insurance += digit_or_not(input())
    print("\nTotal Insurance Amount for your vehicle:", vehicle_insurance)
    
    return total_fuel_expenses + total_service_charges + vehicle_insurance

def public_transportation():
    print("\nProvide the approximate amount spent on public transport per month: \n")
    public_transport = digit_or_not(input())
    
    return public_transport

def transportation():
    print("\nDo you own a Vehicle (Yes / No): \n")
    transport = input()
    if transport.lower() == "yes":
        return own_vehicle() + public_transportation()
    elif transport.lower() == "no":
        return public_transportation()
    else:
        print("\nWrong Input\n")
        return transportation()

def utilities():
    print("\nProvide approximate Electricity Bill you pay per month: \n")
    electricity_bill = digit_or_not(input())

    print("\nProvide approximate Water Bill you pay per month: \n")
    water_bill = digit_or_not(input())

    print("\nInternet / WIFI bill per month: \n")
    wifi_bill = digit_or_not(input())

    print("\nProvide the Gas / Gas Cylinder Bill you pay per month: \n")
    gas_bill = digit_or_not(input())

    print("\nNumber of Mobiles you own: \n")
    no_of_mobiles = digit_or_not(input())
    mobile_recharge = 0
    for mobile in range(no_of_mobiles):
        print("\nProvide the monthly mobile recharge of each mobile: \n")
        mobile_recharge += digit_or_not(input())

    return electricity_bill + water_bill + wifi_bill + gas_bill + mobile_recharge

def emi():
    print("\nDo you have any EMI's, if any provide the number of EMI's you are paying currently: \n")
    no_of_emis = digit_or_not(input())
    emi_amount = 0
    for emis in range(no_of_emis):
        print("\nProvide the amount of each EMI: \n")
        emi_amount += digit_or_not(input())

    return emi_amount

def loan():
    print("\nDo you have any other Loans apart from \"House Loan\" or \"Vehicle Loan\" (Yes / No): \n")
    loans = input()
    if loans.lower() == "yes":
        print("\nProvide the number of Loans you are paying currently: \n")
        no_of_loans = digit_or_not(input())
        loan_amount = 0
        for loans in range(no_of_loans):
            print("\nProvide the each monthly Loan Amount: \n")
            loan_amount += digit_or_not(input())

        return loan_amount
    elif loans.lower() == "no":
        return 0
    else:
        print("\nWrong Input\n")
        return loan()

def medicine():
    print("\nDo you have any Medical Expenses you bear per month (Yes / No): \n")
    medicine_expenses = input()
    if medicine_expenses.lower() == "yes":
        print("\nProvide the approximate medicine expenses you pay each month: \n")
        return digit_or_not(input())
    elif medicine_expenses.lower() == "no":
        return 0
    else:
        print("\nWrong Input\n")
        return medicine()

def health_insurance():
    print("\nDo you have any Health Insurance Policy (Yes / No): \n")
    insurance = input()
    if insurance.lower() == "yes":
        print("\nProvide the number of Health Insurance Policies you hold: \n")
        no_of_policies = digit_or_not(input())

        policies_amount = 0
        for policy in range(no_of_policies):
            print("\nProvide the amount you pay for each Health Insurance Policy per month: \n")
            policies_amount += digit_or_not(input())
        return policies_amount
    elif insurance.lower() == "no":
        return 0
    else:
        print("\nWrong Input\n")
        return health_insurance()

def health():
    return medicine() + health_insurance()

def family():
    print("\nAmount you spend on Parents Support: \n")
    parents_support = digit_or_not(input())

    print("\nAmount you spend on House Help / Maid: \n")
    house_help = digit_or_not(input())

    print("\nDo you have any Children if yes, provide the number: \n")
    children = digit_or_not(input())

    children_education = 0
    for child in range(children):
        print("\nProvide the school fees per child: \n")
        children_education += digit_or_not(input())

        print("\nProvide the amount you spend on tution fees per child: \n")
        children_education += digit_or_not(input())

    return parents_support + house_help + children_education

def investments():
    print("\nDo you have any Investments or SIP or FD or Stocks, where you have to pay every month (Yes / No): \n")
    savings = input()
    if savings.lower() == "yes":
        print("\nProvide the number of Investments you need to pay: \n")
        no_of_investments = digit_or_not(input())

        investment_amount = 0
        for investment in range(no_of_investments):
            print("\nProvide the amount you invest per month in each investment: \n")
            investment_amount += digit_or_not(input())

        return investment_amount
    elif savings.lower() == "no":
        return 0
    else:
        print("\nWrong Input\n")
        return investments()

def insurance():
    print("\nDo you have any other Insurance Policies, apart from Vehicle Insurance or Medical Insurance (Yes / No): \n")
    insurance_policy = input()
    if insurance_policy.lower() == "yes":
        print("\nProvide the number of policies you have: \n")
        no_of_insurance_policies = digit_or_not(input())

        policy_amount = 0
        for policy in range(no_of_insurance_policies):
            print("\nEnter the each insurance amount: \n")
            policy_amount += digit_or_not(input())
        return policy_amount
    elif insurance_policy.lower() == "no":
        return 0
    else:
        print("\nWrong Input\n")
        return insurance()

def entertainment():
    print("\nProvide the amount you spend on entertainment (Movies / Shopping / OTT Subscriptions / Travelling) per month: \n")
    movies = digit_or_not(input())

    print("\nProvide the amount spent on OTT Subscriptions every month: \n")
    ott_subscriptions = digit_or_not(input())

    print("\nProvide the approximate amount spent on Shopping every month: \n")
    shopping = digit_or_not(input())

    print("\nProvide the approximate amount spent on Vacations or Travelling if any every month: \n")
    vacations = digit_or_not(input())
    
    return movies + ott_subscriptions + shopping + vacations

def miscellaneous():
    print("\nIf there is any other amount you spend on miscellaneous things, provide the amount: \n")
    return digit_or_not(input())

def income(salary_amount, business_amount, freelance_amount, other_amount):
    return salary_amount + business_amount + freelance_amount + other_amount

def expenditure():
    return housing() + food() + transportation() + utilities() + emi() + loan() + health() + family() + investments() + insurance() + entertainment() + miscellaneous()

def savings(total_income, total_expenditure):
    savings = total_income - total_expenditure
    print("Savings:", savings)

    savings_percentage = (savings * 100) / total_income
    print("\nSavings Percentage:", savings_percentage)
    
    return savings_percentage

def budget_status(savings_percentage):
    if savings_percentage >= 45:
        return "Very Good"
    elif savings_percentage >= 35:
        return "Healthy"
    elif savings_percentage >= 25:
        return "Moderate"
    else:
        return "Risky"


print("Are you a Salaried Person (Yes / No): \n")
salary = response(input())

print("\nDo you own a Business (Yes / No): \n")
business = response(input())

print("\nAre you a Freelancer (Yes / No): \n")
freelance = response(input())

print("\nAny Other source of Income (Yes / No): \n")
other = response(input())

total_income = income(salary_amount = salary, business_amount = business, freelance_amount = freelance, other_amount = other)

total_expenditure = expenditure()

total_savings = savings(total_income, total_expenditure)

print("\nExpenses to Income Ratio", total_expenditure, ":", total_income)

savings_percentage = savings(total_income, total_expenditure)

status = budget_status(savings_percentage)

print("\nYour Budget Status:", status)