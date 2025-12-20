d = {}
count = 4

while len(d) < count:
    
        name = input ("enter friends name: ")
        lang = input ("enter language name: ")

        if name == "" or lang == "":
                print("name and language cannot be empty")
                continue
        d[name] = lang
#d.update({name: lang})  
    
print(d)