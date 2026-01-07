# to check python is p[resent in which line :
with open("log.txt") as f:
    lines = f.readlines()
    lineno = 1
    for line in lines:
        if "python" in line:
            print(f"the python is present in line no {lineno}")
            break
        lineno += 1
    else:
        print("python is not in these lines")