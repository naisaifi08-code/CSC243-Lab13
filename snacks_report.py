valid = []
sold = {}
kinds = {}
try:
    with open("snacks.txt", "r") as file:
        for line in file:
            fields = line.strip().split(",")
            
            if len(fields) != 3:
                continue 
           
            name = fields[0]
            snack = fields[1]
        
            try:
               amount = int(fields[2])
            except ValueError:
               continue
        
            valid.append([name, snack, amount])
            sold[name] = amount
        
            if snack not in kinds:
                kinds[snack] = []
            
            kinds[snack].append(name)
except FileNotFoundError:
    print("File not found.")
    
print(len(valid))
print(sold)
print(kinds)
print(len(kinds["chips"]))

with open("big.txt", "w") as file:
    for row in valid:
        name = row[0]
        amount = row[2]
        
        if amount >= 3:
            file.write(name + "\n")
with open("big.txt", "r") as file:
    for line in file:
        print(line.strip())
        
        
