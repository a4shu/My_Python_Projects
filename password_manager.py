import pyperclip  # Pyperclip library clipboard mein text copy karne ke kaam aati hai

FILE_NAME = "passwords.txt"  # Passwords save karne wali text file ka naam store karta hai

def save_password():  # Website aur password save karne ke liye function banaya
    website = input("Enter website: ")  # User se website ka naam input leta hai
    password = input("Enter password: ")  # User se password input leta hai

    with open(FILE_NAME, "a") as f:  # Password file ko append mode mein kholta hai taaki purana data delete na ho
        f.write(f"{website}<||>{password}\n")  # Website aur password ko ek line mein file mein save karta hai

def get_password():  # Saved password retrieve karne ke liye function banaya
    website = input("Enter website: ")  # User se website ka naam poochta hai

    with open(FILE_NAME, "r") as f:  # Password file ko read mode mein kholta hai
        for line in f:  # File ki har line par ek-ek karke loop chalata hai
            if website in line:  # Check karta hai ki website ka naam current line mein hai ya nahi
                password = line.strip().split("<||>")[1]  # Extra whitespace hatakar separator se split karta hai aur password nikalta hai
                pyperclip.copy(password)  # Password ko clipboard mein copy karta hai
                print("Password copied to clipboard!")  # Password copy hone ka message dikhata hai
                break  # Password milne par loop ko rok deta hai
        else:  # Ye tab execute hota hai jab loop bina break ke complete ho jata hai
            print("Website not found.")  # Website na milne par message dikhata hai

def main():  # Main menu chalane ke liye function banaya
    while True:  # Menu ko baar-baar dikhane ke liye infinite loop chalata hai
        print("1. Save Password")  # Pehla option dikhata hai
        print("2. Get Password")  # Doosra option dikhata hai
        print("3. Exit")  # Teesra option dikhata hai
        choice = input("Choose an option: ")  # User se menu ka option select karwata hai

        if choice == '1':  # Check karta hai ki user ne option 1 select kiya hai
            save_password()  # Password save karne wala function chalata hai
        elif choice == '2':  # Check karta hai ki user ne option 2 select kiya hai
            get_password()  # Password retrieve karne wala function chalata hai
        elif choice == '3':  # Check karta hai ki user ne option 3 select kiya hai
            print("Exiting...")  # Program band hone ka message dikhata hai
            break  # Infinite loop ko rok deta hai
        else:  # Jab user koi galat option enter karta hai
            print("Invalid choice. Please try again.")  # Galat option ka message dikhata hai

main()  # Main function ko call karke Password Manager start karta hai