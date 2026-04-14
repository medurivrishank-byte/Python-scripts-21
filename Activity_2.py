dict1={"Vrishank":12,"Shreyans":12,"Rithvik":12,"Praneeth":14,"Hamsini":16}
print(f"The original dictionary: {dict1}")
value=12
counter=0
for key in dict1:
    if dict1[key]==value:
        counter+=1
print(f"Frequency of {value} is {counter}")