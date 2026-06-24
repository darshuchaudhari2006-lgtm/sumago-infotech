#string

name="revati more"
print(name)
print(len(name))



print("first character:",name[0])
print("last character:",name[-1])


if"python"in name:
    print("python present in a string:")
else:
    print("python not present in a string:")


print(name.upper())
print(name.lower())


print(name[::-1])


s='a','e','i','o','u'
print(len(s))



text="   py th on pro gra m"
print(text.count('o'))

if text==text[::-1]:
    print("palindrom:")
else:
    print("Not palindrom:")

print(text.rstrip())
print(text)