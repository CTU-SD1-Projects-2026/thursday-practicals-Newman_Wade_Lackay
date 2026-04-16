#Calculate Average Function 
def main(): 
  num_students = int(input("How many students? ")) 
  for i in range(num_students): 
   print("\nStudent", i + 1) 
main()

def calculate_average(mark1, mark2, mark3): 
 return (mark1 + mark2 + mark3) / 3
    
 
  
#Now ask user for the marks

name = input("Enter student name: ")
mark1 = float(input("Enter the first mark: "))
mark2 = float(input("Enter the second mark: "))
mark3 = float(input("Enter the third mark: "))




def get_grade(average): 
  if average >= 75:
       return "A"
  elif average >= 60:
       return "B"
  elif average >= 50:
       return "C"
  else:
       return "F" 


def check_pass_fail(average):
    if average >= 50:
        return "Pass"
    else:
        return "Fail"

def display_reslut(name, average, grade, status):
    print("---Student Result ---")
    print("Name:", name)
    print("Average:", average)
    print("Grade:", grade)
    print("Status:", status)

average = calculate_average(mark1, mark2, mark3)
grade = get_grade(average)
status = check_pass_fail(average)

display_reslut(name, average, grade, status)
