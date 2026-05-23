phone_directory = {
    "Ali": 11111111,
    "Abbas"  : 22222222,
    "Umair" : 33333333,
    "Asad":  44444444
}
phone_directory["Abbas"] = 55555555
Name= input("Enter the Name: ")
Number= int(input("Enter the Phone number"))
phone_directory[Name] = Number
print(phone_directory)