import json
def Load_data():
    try:
        with open("data.json","r") as file:
            return json.load(file)
    except(FileNotFoundError,json.JSONDecodeError):
            return "File is not available"

def dump_data(data):
    with open("data.json","w") as file:
            json.dump(data,file,indent=4)
print("******* RAKESH TUITION CENTER *********")
print('MENU')
print("1.Add Student\n2. View students\n3. Search student\n4.Update student\n5.Delete\n6.Exit")
opt=int(input("enter your option: "))

#Add_student function
def Add_student():
    try:
        with open("data.json","r") as file:
            student_data=json.load(file)
    except (FileNotFoundError,json.JSONDecodeError):
        student_data=[]
    student={}
    student['Roll_No']=int(input("Enter Roll_No: "))
    student['name']=input("Enter Name: ")
    student['Dept']=input("Enter Department: ")
    student['Marks']=int(input("Enter Marks: "))

    found=False
    for char in student_data:
        if student['Roll_No']==char['Roll_No']:
            found=True
    
    if found==True:
        print(f"***Roll_no:{student['Roll_No']} is already Existed")
        
    else:
        student_data.append(student)
        print("data written succesfully.")

    with open("data.json","w") as file:
        json.dump(student_data,file,indent=4)
        
#view_student
def View_students():
    try:
        with open("data.json","r") as file:
            data=json.load(file)
            for content in data:
                print("\n")
                print(str(content).replace(",","\n"))
                
    except (FileNotFoundError,json.JSONDecodeError):
        print("NO Data Available")

#search_student
def Search_student():
    opt=input("search By(Name/Roll_no): ")
    option=opt.lower()
    
    #if search student by name
    if option=="name":
        name=input("enter name: ")
        data=Load_data()
       
        #logic
        for information in data:
            if name.lower()==(information["name"]).lower():
                print("="*40)
                print(str(information).replace(", ","\n"))
                           
    # else search by ROLL_NO
    else:
        Roll_No=int(input("Enter Roll_no: "))
        data=Load_data()
            
        #logic
        for information in data:
            if Roll_No==information["Roll_No"]:
                print("="*40)
                print(str(information).replace(", ","\n"))

#update student
def Update_student():
    print("-"*40)
    print('UPDATING THE DATA')
    print("1.ROll_No\n2.Name\n3.Dept\n4.Marks")
    opt=int(input("what do you want to update: "))
    if opt==1:
        Roll_No=int(input("Enter Roll_no: "))
        data= Load_data()
        
        for char in data:
            if Roll_No==char["Roll_No"]:
                New_Roll_No= int(input("Enter New Roll_No: "))
                char.update({"Roll_No":New_Roll_No})
                dump_data(data)
                print("Data updated")

    elif opt==2:
        Name=input("Enter Name: ")
        data=Load_data()

        for char in data:
            if Name.lower()==char["name"].lower():
                New_Name=input("Enter New Name: ")
                char.update({"name" : New_Name})
                dump_data(data)
                print("data updated")

    elif opt==3:
        Dept=input("Enter Department: ")
        data=Load_data()

        for char in data:
            if Dept.lower()==char["Dept"].lower():
                New_Dept=input("Enter New Dept: ")
                char.update({"Dept" : New_Dept})
                dump_data(data)
                print("data updated")

    elif opt==4:
        Marks=int(input("Enter Marks: "))
        data=Load_data()


      
        for char in data:
            if Marks==char["Marks"]:
                New_Marks=int(input("Enter New Marks: "))
                char.update({"Marks" : New_Marks})
                dump_data(data)            
                print("data updated")                       
                                               
    else:
        print("Invalid option")

# Delete student
def Delete_student():
    print("Delete By:")
    print("1.Roll_no\n2.Name\n3.Dept\n4.Marks")
    opt=int(input("Enter your option: "))
    
    if opt==1:
        data=Load_data()
        
        Roll_No=int(input("Enter Roll_No: "))
        
        for char in data:
            if Roll_No==char['Roll_No']:
                data.remove(char)
        
        dump_data(data)

    elif opt==2:
        data=Load_data()
        
        Name=input("Enter Name: ")
        
        for char in data:
            if Name.lower()==char['name'].lower():
                data.remove(char)
        
        dump_data(data)

    elif opt==3:
        data=Load_data()
        
        Dept=input("Enter Dept: ")
        
        for char in data:
            if Dept.lower()==char['Dept'].lower():
                data.remove(char)
        
        dump_data(data)

    elif opt==4:
        data=Load_data()
        
        Marks=int(input("Enter Marks: "))
        
        for char in data:
            if Marks==char['Marks']:
                data.remove(char)
        
        dump_data(data)

if opt==1:
    Add_student()
elif opt==2:
    View_students()
elif opt==3:
    Search_student()
elif opt==4:
    Update_student()
elif opt==5:
    Delete_student()
else:
    print("Invalid option")
