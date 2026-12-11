# person={"name":"Arun","age":19,1:"hi"}
# person.update({"course":["pyhton",{"marks":92}]})
# print(person["course"][1]["marks"])

# q1
# student={"name":"asha","age":19}
# print(student)


# q2
# person={"name":"ravi","city":"pune"}
# print(person["city"])


# q3
# product={
#     "item":"pen",
#     "price":10
# }
# product["price"]=15
# print(product)


# q4
# person={
#     "name":"mina"
# }
# person["course"]="python"
# print(person)


# q5
# colors={
#     "red":"#f00",
#     "green":"#0f0",
#     "blue":"#00f"
# }
# del colors["green"]
# print(colors)


# q6
# subjects={
#     "math":90,
#     "science":85,
#     "English":88
# }
# for key,value in subjects.items():
#     print(key,value)


# q7
# person={
#     "name":"arun",
#     "age":20
# }
# print(person.get("city","unknown"))


# q8
# items={
#     "book":120,
#     "pen":15,
#     "bag":500
# }
# total=sum(items.values())
# print(total)

# students={"sales":["Asha","Ravi"], "Tech":["Meena","Ravi"]}
# output={}
# for key,value in students.items():
#     for name in value:
#         if name not  in output:
#             output[name]=key  
#         output[name].append(key)
# for key,value in sorted(output.items()):
#     print(key,end="")   
       
