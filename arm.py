a = int(input("Enter a number: "))
dig_sum = 0
temp = a
while temp > 0:
    digit = temp%10
    dig_sum += digit**3
    temp //= 10
if dig_sum == a:
    print("The number",a,"is an armstrong number.")
else:
    print("The number",a,"is not an armstrong number.")