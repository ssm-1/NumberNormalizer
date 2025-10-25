
phone_num = (input("Enter a US number in any format: "))

count = 0

phone_num = phone_num.strip()
print(phone_num)

phone_num=phone_num.replace("(", " ")
phone_num=phone_num.replace(")", " ")
phone_num=phone_num.replace("-", " ")
phone_num=phone_num.replace(".", " ")

print(phone_num)

for i in phone_num: 
    if i == "1" or i == "2" or i == "3" or i == "4" or i == "5" or i == "6" or i == "7" or i == "8" or i == "9": 
        count = count + 1


print(f"number of digits {count}")

phone_num = phone_num.split(" ")

phone_num = "".join(phone_num)
print(f"Joined number is {phone_num}")
    

if count == 10:
    print(f"({phone_num[0:3]} {phone_num[3:6]}-{phone_num[6:10]})")
    


#
# 1. Ask the user to enter a U.S. phone number in **any format**.
# 2. Use .strip() to remove any leading/trailing spaces.
# 3. Replace common separators (-, (, ), .) with spaces.
# 4. Use .split() to break into chunks, then .join() to merge the digits.
# 5. Check if the cleaned number has **exactly 10 digits**.
# 6. If yes, format it like this: (123) 456-7890
# 7. If not, print an error message: "Please enter exactly 10 digits."'