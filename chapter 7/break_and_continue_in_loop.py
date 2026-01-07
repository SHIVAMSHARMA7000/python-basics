# to get first even no between 21 to 40 by using break statement
for i in range(21,40):
    if i%2 == 0:
        print(i) # here loop is break when it get his first prime no
        break

# to skip the value and print other using continue statement
for i in range(100):
    if i==78:  # here it will skip the value of 78 and continue the loop
        continue
    print(i)