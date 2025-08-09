import pandas as pd
def calculate_emi(principal, rate, time):
    monthly_rate = rate / 12 / 100
    months = time * 12
    emi = principal * monthly_rate * (1 + monthly_rate)**months / ((1 + monthly_rate)**months - 1)
    return emi


def scheduler(principal, rate, time): 
    monthly_rate = rate / 12 / 100
    months = time * 12 
    emi = principal * monthly_rate * (1 + monthly_rate)**months / ((1 + monthly_rate)**months - 1)

    schedule = [] 
    balance = principal
    for month in range(1, months + 1): 
        interest = balance * monthly_rate
        principal_paid = emi - interest 
        balance -= principal_paid
        schedule.append({
            'Month': month,
            'EMI': round(emi, 2),
            'Principal Paid': round(principal_paid, 2),
            'Interest Paid': round(interest, 2),
            'Balance': round(balance, 2)
        })
    return pd.DataFrame(schedule)

