math=int(input("Enter marks of math:"))
english=int(input("Enter marks of english:"))
science=int(input("Enter marks of science:"))
social=int(input("Enter marks of social:"))

sum=math+english+science+social
percentage=(sum/400)*100
print("total:" ,sum)
print("Percentage" ,percentage, end=" %")