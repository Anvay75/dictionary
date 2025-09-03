Anvay = {"name" : "Anvay",
"age" : 10,
"hobby" : "playing piano"
}

print(Anvay)
print(Anvay["hobby"])

print(Anvay.keys())
print(Anvay.values())
for c in Anvay.keys():
    print(c," ",Anvay[c])

user_input = input("what key do you want to search for : ")

if user_input in Anvay:
    print("Key exists") 
else:
    print ("don't search for random keys")




hobby = input("what is your hobby : ")

Anvay["hobby"] = hobby
print(Anvay)