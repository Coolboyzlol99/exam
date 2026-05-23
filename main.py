#Starting print
print("In this program I have used nested loops to check eligibilty for an exam.")

#Checking for medical cause
medical_cause = input("Did you have a medical problem? Y/N: ").strip().upper()
if medical_cause == "Y":
    print("You are eligible.")

else:
    attendence = int(input("Enter your attendence: "))
    if attendence >= 75:
        print("You are eligible.")
    else:
        print("You are not eligible.")
