hobby = input("what hobbys do you have : ")
age = input("how old are you : ")
name = input("what's your name : ")

dude = {"hobbys" : hobby,
"ages" : age,
"names" : name
}
for i in dude.keys():
    print(i," : ",dude[i])

