college="JJCET"
year=3
print(f"college: {college}")
print(f"year: {year}")
a=int(input("What is your attendance percentage: "))
if(a>=75):
    print("You are eligible")
else:
    print("You're not eligible")

arr=["library","exam","bus pass"]
print("=====================Array elements=====================")
for i in arr:
    print(i,end=" ")