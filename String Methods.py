course = "   python programming   "

print(course[3])
# Will return the first 3 indexes

print(course[0:5])
# Will return the first 5 indexes

print(course.upper())
# Will return every value in the variable as a capital letter

print(course.lower())
# Will return every value in the variable as a lower case letter

print(course.title())
# Will place a capital letter on every new word

print(course.strip())
# Will remove any unnecessary spaces within the string

print(course.lstrip())
# Strips values from the left

print(course.rstrip())
# Strips values from the right

print(course.find("Pro"))
# Will search the string

print(course.replace("p", "j"))
# Replaces values in a string

print("pro" in course)
# Will return a boolean response - True/ False

print("swift" not in course)
# Will return a boolean respone - True/ False

print(type(course))
# Will return the type of data the variable is