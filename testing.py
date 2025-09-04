temperature_temp = 40
if temperature_temp > 35:
    print("Its sunny")


# for password

correct_password = "python"

for attempt in range(5):  # allowing password attempt till 4 tries
    password = input("Enter your password: ")
    print("Attempt")

    if password == correct_password:
        print("You're logged in")
        break

else:
    print("Too many failed attempts")
