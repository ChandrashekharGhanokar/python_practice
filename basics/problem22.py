yearly_salary=float(input("Enter the total salary:"))

if yearly_salary>=500000 and yearly_salary<=1000000:
    tax_amount=yearly_salary*0.1
elif yearly_salary>1000000 and yearly_salary<=2000000:
    tax_amount=yearly_salary*0.2
elif yearly_salary>2000000 and yearly_salary<=3000000:
    tax_amount=yearly_salary*0.3
elif yearly_salary>3000000:
    tax_amount=yearly_salary*0.4
else:
    tax_amount=0

hra=yearly_salary*0.1

da=yearly_salary*5/100

pf=yearly_salary*3/100

actual_yearly_salary=yearly_salary-tax_amount-hra-da-pf

in_hand_salary=actual_yearly_salary/12
print("The in hand salary is::",in_hand_salary)

