import customtkinter as ctk
app = ctk.CTk()

def Bmi():
    feet,inch = (entry_height.get().split())
    w = int(entry_weight.get()) 
    meter = (int(feet) * 0.3048) + (int(inch) * 0.0254)   #in meter
    bmi = w/(meter*meter)

    label.configure(text=f"BMI = {bmi:.2f}")

    if bmi<18.5:
        health.configure(text="😐Underweight😑")
    elif 18.5< bmi >24.9:
        health.configure(text="🤩Healthy Weight🤩")
    elif 24.9< bmi >29.9:
        health.configure(text="😶Overweight😶")
    else:
        health.configure("🤐you put wrong information🤐")

    

app.title("myy appp")

app.columnconfigure(0,weight=5)
app.geometry("500x500")
app.resizable(False,False)


entry_weight = ctk.CTkEntry(app,placeholder_text="enter weight")
entry_weight.grid(row=0,column=0,pady=30)

entry_height = ctk.CTkEntry(app,placeholder_text="enter height: 5 2 like")
entry_height.grid(row = 2,column = 0,)

button = ctk.CTkButton(app,text="Calculate",command=Bmi)
button.grid(row=3,column=0,pady=30)

label = ctk.CTkLabel(app,text="")
label.grid(row=4,column=0,)

health = ctk.CTkLabel(app,text="")
health.grid(row=5,column=0)



app.mainloop()
