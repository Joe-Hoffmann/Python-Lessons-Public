def errors():
    try:
        file = open("a_file.txt")
        a_dictionary = {"key":"value"}
        print(a_dictionary["key"])
    except FileNotFoundError:
        file = open("a_file.txt","w")
        file.write("Something")
    except KeyError as error_message:
        print(f"The key {error_message} does not excist.")
    else:
        content = file.read()
        print(content)
    finally:
        raise KeyError("I made up this error")

height = float(input("Height: "))#height shouldn't go over 3 meters
weight = int(input("Weight: "))

if height > 3:
    raise ValueError("Human height should not be over 3 meters") #Raising your own exceptions

bmi = weight / (height * height)
print(bmi)