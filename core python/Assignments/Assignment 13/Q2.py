# Python Program to Concatenate Two Dictionaries Into One

d1={"ID":1,"name":"siddhi","age":21}
d2={"salary":1500,"post":"HR","Qualification":"BCS"}
d3={}
for key in d1:
    d3[key]=d1[key]
for key in d2:
    d3[key]=d2[key]
print(d3)

