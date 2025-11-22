#birthday app
dict={}
while True:
    print("==============================BIRTHDAY APP============================")
    print("1.Show Birthday")
    print("2.Add to Birthday list")
    print("3.Exit")
    ch=int(input("enter choice"))
    if ch==1:
        if len(dict.keys())==0:
            print("Nothing to show")
        else:
            name=input("enter name to look for a birthday")
            birthday=dict.get(name,"no data found")
            print(birthday)
    elif ch==2:
        name=input("enter friends name")
        date=input("enter birthdate")
        dict[name]=date
        print("Birthday added")
    elif ch==3:
        break
    else:
        print("choose a valid option")
