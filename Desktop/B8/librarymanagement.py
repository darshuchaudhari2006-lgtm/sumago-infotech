#library management 
#Q1
copies = int(input("Enter Available Copies: "))

if copies>0 :
    print("Book is Available")
else:
    print("Book is not Available")
    
    
    
#Q2  
late_days = int(input("Enter Late Days: "))
fine = late_days * 10

print("Fine Amount =", fine)


#Q3
status = input("Enter Membership Status: ")

if status.lower() == "active":
    print("Membership is Valid")
else:
    print("Membership is Invalid")


#Q4
books = int(input("Enter Number of Borrowed Books: "))

if books > 3:
    print("Borrowing Limit Exceeded")
else:
    print("You Can Borrow More Books")  


#Q5
status = input("Enter Membership Status: ")
copies = int(input("Enter Available Copies: "))
books = int(input("Enter Borrowed Books: "))

if status.lower() == "active" and copies > 0 and books < 3:
    print("Book Issued Successfully")
else:
    print("Book Cannot Be Issued")    



#Q6
reserved = input("Is the Book Reserved? (yes/no): ")

if reserved.lower() == "no":
    print("Book Can Be Issued")
else:
    print("Book Cannot Be Issued")



#Q7
fine = int(input("Enter Fine Amount: "))
member = input("Are You a Premium Member? (yes/no): ")

if member.lower() == "yes":
    discount = fine * 0.20
    final_fine = fine - discount
    print("Final Fine =", final_fine)
else:
    print("Final Fine =", fine)          


#Q8
fine = int(input("Enter Pending Fine Amount: "))

if fine > 100:
    print("Borrowing Restricted")
else:
    print("Borrowing Allowed")



#Q9
status = input("Are You a Registered Member? (yes/no): ")

if status.lower() == "yes":
    print("Digital Library Access Granted")
else:
    print("Access Denied")



#Q10
membership = input("Enter Membership Status (Active/Inactive): ")
copies = int(input("Enter Available Copies: "))
borrowed_books = int(input("Enter Borrowed Books: "))

if membership.lower() == "active" and copies > 0 and borrowed_books < 3:
    print("Book Issue Request Approved")
else:
    print("Book Issue Request Rejected")