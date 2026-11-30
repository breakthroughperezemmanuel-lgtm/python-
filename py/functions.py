def name(fname, lname):
    return fname + " " + lname

details=name("John", "Doe")
print(details)


def school_management(*schoolname):
    return schoolname

names=school_management("Greenwood High", "Sunrise Public School", "Riverdale Academy")
print(names)