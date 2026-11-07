def digit_or_not(amount):
    if amount.isdigit():
        return int(amount)
    else:
        print("Wrong Input\n")
        return digit_or_not(input("provide the Input as Integer: "))

def response(reply):
    if reply.lower() == "yes":
        print("Enter your monthly Amount: \n")
        return digit_or_not(input())
    elif reply.lower() == "no":
        return 0
    else:
        print("Wrong Input\n")
        return response(input("Provide the appropriate response (Yes / No): "))

def own_house():
    print("Do you own a house? (Yes / No): \n")
    own_house_response = input()
    if own_house_response.lower() == "yes":
        print("Average monthly House Maintenance: \n")
        house_maintenance = digit_or_not(input())
    
        print("Is there any House Loan? (Yes / No): \n")
        house_loan = response(input())

        return house_maintenance + house_loan
    elif own_house_response.lower() == "no":
        return 0
    else:
        print("Wrong Input\n")
        return own_house()

def rent_house():
    print("Do you live in a rented? (Yes / No): \n")
    rent_house_response = input()
    if rent_house_response.lower() == "yes":
        print("Provide your monthly Rent: \n")
        monthly_rent = digit_or_not(input())
    
        print("Monthly Maintenance Charges: \n")
        maintenance_charges = digit_or_not(input())
    
        return monthly_rent + maintenance_charges
    elif rent_house_response.lower() == "no":
        return 0
    else:
        print("wrong Input\n")
        return rent_house()

def housing():
    return own_house() + rent_house()

def food():
    print("Enter the approximate amount you spend on FOOD every month:\n")
    print("Amount spent on Groceries: \n")
    groceries = digit_or_not(input())

    print("Amount spent on Outside Food (Dine In / Home Delivery): \n")
    outside_food = digit_or_not(input())
    
    return groceries + outside_food

def own_vehicle():
    print("Number of vehicles you own: \n")
    no_of_vehicles = digit_or_not(input())
    
    print("Fuel Expenses for a vehicle each month: \n")
    fuel_expenses = digit_or_not(input())
    total_fuel_expenses = no_of_vehicles * fuel_expenses
    
    print("Approximate Fuel Expenses:", total_fuel_expenses)
    
    print("Service / Maintenance cost per vehicle per month: \n")
    service_charges = digit_or_not(input())
    total_service_charges = no_of_vehicles * service_charges
    
    print("Approximate Maintenance Cost:", total_service_charges)
    
    print("Provide your each Vehicle Insurance:\n")
    vehicle_insurance = 0
    for vehicle in range(no_of_vehicles):
        print("Provide the Insurance amount: \n")
        vehicle_insurance += digit_or_not(input())
    print("Total Insurance Amount for your vehicle:", vehicle_insurance)
    
    return total_fuel_expenses + total_service_charges + vehicle_insurance

def public_transportation():
    print("Provide the approximate amount spent on public transport per month: \n")
    public_transport = digit_or_not(input())
    
    return public_transport

def transportation():
    print("Do you own a Vehicle (Yes / No): \n")
    transport = input()
    if transport.lower() == "yes":
        return own_vehicle() + public_transportation()
    elif transport.lower() == "no":
        return public_transportation()
    else:
        print("Wrong Input\n")
        return transportation()

def utilities():
    print("Provide approximate Electricity Bill you pay per month: \n")
    electricity_bill = digit_or_not(input())

    print("Provide approximate Water Bill you pay per month: \n")
    water_bill = digit_or_not(input())

    print("Internet / WIFI bill per month: \n")
    wifi_bill = digit_or_not(input())

    print("Provide the Gas / Gas Cylinder Bill you pay per month: \n")
    gas_bill = digit_or_not(input())

    print("Number of Mobiles you own: \n")
    no_of_mobiles = digit_or_not(input())
    mobile_recharge = 0
    for mobile in range(no_of_mobiles):
        print("Provide the monthly mobile recharge of each mobile: \n")
        mobile_recharge += digit_or_not(input())

    return electricity_bill + water_bill + wifi_bill + gas_bill + mobile_recharge

def emi():
    print("Do you have any EMI's, if any provide the number of EMI's you are paying currently: \n")
    no_of_emis = digit_or_not(input())
    emi_amount = 0
    for emis in range(no_of_emis):
        print("Provide the amount of each EMI: \n")
        emi_amount += digit_or_not(input())

    return emi_amount

def loan():
    print("Do you have any other Loans apart from \"House Loan\" or \"Vehicle Loan\" (Yes / No): \n")
    loans = input()
    if loans.lower() == "yes":
        print("Provide the number of Loans you are paying currently: \n")
        no_of_loans = digit_or_not(input())
        loan_amount = 0
        for loans in range(no_of_loans):
            loan_amount += digit_or_not(input())

        return loan_amount
    elif loans.lower() == "no":
        return 0
    else:
        print("Wrong Input\n")
        return loan()

def medicine():
    print("Do you have any Medical Expenses you bear per month (Yes / No): \n")
    medicine_expenses = input()
    if medicine_expenses.lower() == "yes":
        print("Provide the approximate medicine expenses you pay each month: \n")
        return digit_or_not(input())
    elif medicine_expenses.lower() == "no":
        return 0
    else:
        print("Wrong Input\n")
        return health()

def health_insurance():
    print("Do you have any Health Insurance Policy (Yes / No): \n")
    insurance = input()
    if insurance.lower() == "yes":
        print("Provide the number of Health Insurance Policies you hold: \n")
        no_of_policies = digit_or_not(input())

        policies_amount = 0
        for policy in range(no_of_policies):
            print("Provide the amount you pay for each Health Insurance Policy per month: \n")
            policies_amount += digit_or_not(input())
        return policies_amount
    elif insurance.lower() == "no":
        return 0
    else:
        print("Wrong Input\n")
        return health_insurance()

def health():
    return medicine() + health_insurance()

def family():
    print("Amount you spend on Parents Support: \n")
    parents_support = digit_or_not(input())

    print("Amount you spend on House Help / Maid: \n")
    house_help = digit_or_not(input())

    print("Do you have any Children if yes, provide the number: \n")
    children = digit_or_not(input())

    children_education = 0
    for child in range(children):
        print("Provide the school fees per child: \n")
        children_education += digit_or_not(input())

        print("Provide the amount you spend on tution fees per child: \n")
        children_education += digit_or_not(input())

    return parents_support + house_help + children_education

def investments():
    print("Do you have any Investments or SIP or FD or Stocks, where you have to pay every month (Yes / No): \n")
    savings = input()
    if savings.lower() == "yes":
        print("Provide the number of Investments you need to pay: \n")
        no_of_investments = digit_or_not(input())

        investment_amount = 0
        for investment in range(no_of_investments):
            print("Provide the amount you invest per month in each investment: \n")
            investment_amount += digit_or_not(input())

        return investment_amount
    elif savings.lower() == "no":
        return 0
    else:
        print("Wrong Input\n")
        return investments()

def insurance():
    print("Do you have any other Insurance Policies, apart from Vehicle Insurance or Medical Insurance (Yes / No): \n")
    insurance_policy = input()
    if insurance_policy.lower() == "yes":
        print("Provide the number of policies you have: \n")
        no_of_insurance_policies = digit_or_not(input())

        policy_amount = 0
        for policy in range(no_of_insurance_policies):
            print("Enter the each insurance amount: \n")
            policy_amount += digit_or_not(input())
        return policy_amount
    elif insurance_policy.lower() == "no":
        return 0
    else:
        print("Wrong Input\n")
        return insurance()

def entertainment():
    print("Provide the amount you spend on entertainment (Movies / Shopping / OTT Subscriptions / Travelling) per month: \n")
    return digit_or_not(input())

def miscellaneous():
    print("If there is any other amount you spend on miscellaneous things, provide the amount")
    return digit_or_not(input())

def income(salary_amount, business_amount, freelance_amount, other_amount):
    return salary_amount + business_amount + freelance_amount + other_amount

def expenditure():
    return housing() + food() + transportation() + utilities() + emi() + loan() + health() + family() + investments() + insurance() + entertainment() + miscellaneous()

print("Are you a Salaried Person (Yes / No): \n")
salary = response(input())

print("Do you own a Business (Yes / No): \n")
business = response(input())

print("Are you a Freelancer (Yes / No): \n")
freelance = response(input())

print("Any Other source of Income (Yes / No): \n")
other = response(input())

total_income = income(salary_amount = salary, business_amount = business, freelance_amount = freelance, other_amount = other)

#housing_expenditure = housing()

#food_expenditure = food()

#transportation_expenditure = transportation()

#utilities_expenditure = utilities()

#emi_expenditure = emi()

#loan_expenditure = loan()

#health_expenditure = health()

#family_expenditure = family()

#savings_investments = investments()

#insurance_expenditure = insurance()

#entertainment_expenditure = entertainment()

#miscellaneous_expenditure = miscellaneous()

total_expenditure = expenditure()

print("Expenses Tracker:", (total_income - total_expenditure))