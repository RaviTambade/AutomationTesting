print("Welcome to Automation testing")
status=False
count=56
fullname="Ravi Tambade"


customer_name = "Sneha"
age = 28
premium = 25000.50
active = True

print("Customer:", customer_name)
print("Age:", age)
print("Premium:", premium)
print("Active:", active)

print(type(customer_name))
print(type(age))
print(type(premium))
print(type(active))


sum_assured = 1000000
rate = 0.025


# Calculate annual premium
premium = sum_assured * rate

print("Premium:", premium)

premium = 25000
premium += 2000

print("Updated Premium:", premium)


if(premium >20000):
    print("High premium policy")
    print("Need to choose another provider")

print("Policy processing completed")
