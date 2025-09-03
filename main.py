Anvay = {"name" : "Anvay",
"age" : 10,
"hobby" : "playing piano"
}

print(Anvay)
print(Anvay["hobby"])


user_input = input("what key do you want to search for : ")

if user_input in Anvay:
    print("Key exists") 
else:
    print ("don't search for random keys")




hobby = input("what is your hobby : ")

Anvay["hobby"] = hobby
print(Anvay)
Anvay["favourite subject"] = "english"

print(Anvay.keys())
print(Anvay.values())
for c in Anvay.keys():
    print(c," ",Anvay[c])

del (Anvay["age"])

print(Anvay)

Anvay["favourite subject"] = "literacy"

print(Anvay)

Anvay["marks"] = [98,67,90,94,100]
for i in Anvay.keys():
    print(i," : ",Anvay[i])
print (Anvay["marks"][4])

classroom = {"cool":{"age":12,"hobby":"Dancing"},
             "me":{"age":11,
                   "hobby":"Singing"}}

print(classroom.keys())
print(classroom.values())
