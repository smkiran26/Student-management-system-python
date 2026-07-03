
import json, os
FILE="students.json"
def load():
    return json.load(open(FILE)) if os.path.exists(FILE) else []
def save(d): json.dump(d,open(FILE,"w"),indent=2)
def grade(avg):
    return "A" if avg>=90 else "B" if avg>=75 else "C" if avg>=60 else "D" if avg>=40 else "F"
while True:
    s=load()
    print("\n1.Add 2.View 3.Search 4.Update 5.Delete 6.Exit")
    ch=input("Choice: ")
    if ch=="1":
        name=input("Name: "); m=list(map(int,input("Enter 3 marks: ").split()))
        sid=(max([x["id"] for x in s],default=0)+1)
        t=sum(m); a=t/3
        s.append({"id":sid,"name":name,"marks":m,"total":t,"average":a,"grade":grade(a)})
        save(s)
    elif ch=="2":
        [print(x) for x in s]
    elif ch=="3":
        i=int(input("ID: "))
        print(next((x for x in s if x["id"]==i),"Not found"))
    elif ch=="4":
        i=int(input("ID: "))
        for x in s:
            if x["id"]==i:
                x["name"]=input("New name: ") or x["name"]; save(s); print("Updated"); break
    elif ch=="5":
        i=int(input("ID: "))
        s=[x for x in s if x["id"]!=i]; save(s)
    elif ch=="6": break
