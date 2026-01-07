# to create table of n no in diferent file
def generate_tables(n):
    table = ""
    for i in range(1,11):

        table += f" {n} x {i} = {n*i}\n"
    with open(f"tables/table_{n}","w") as f:
         f.write(table)


for i in range (2,21):
    generate_tables(i)
