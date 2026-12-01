
def get_user_information():
    height=float(input("Enter your height:"))
    weight=float(input("Enter your weight"))

    return height,weight

def calculte_bmi(weight,height):
    return weight/((height/100)*2)

def get_bmi_resulte(bmi):
    if bmi <18.5:
        print("under weight")
    elif 18.5<=bmi<25:
        print("normal")
    elif 25<=bmi<30:
        print("over weight")
    elif 30<=bmi<35:
        print("obese")
    else:
        print("extremely obese")

def main():
    height,weight=get_user_information()
    bmi=calculte_bmi(height,weight)
    get_bmi_resulte(bmi) 
    bmi=calculte_bmi(weight,height)
    print("your BMI is:",bmi)
    get_bmi_resulte(bmi)
if __name__=="__main__":
    main() 

