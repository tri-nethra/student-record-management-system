import json
import os

USERS_FILE = "users.json"
STUDENTS_FILE = "students.json"

DEFAULT_USERS = {
    "admin": "admin123"
}

def load_users():
    
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r') as file:
            return json.load(file)
    else:
        save_users(DEFAULT_USERS)
        return DEFAULT_USERS

def save_users(users):
   
    with open(USERS_FILE, 'w') as file:
        json.dump(users, file, indent=4)

def load_students():
   
    if os.path.exists(STUDENTS_FILE):
        with open(STUDENTS_FILE, 'r') as file:
            return json.load(file)
    return {}

def save_students(students):

    with open(STUDENTS_FILE, 'w') as file:
        json.dump(students, file, indent=4)

def validate_student_id(student_id):
    
    if len(student_id) < 3 or len(student_id) > 10:
        return False
    return student_id.isalnum()

def validate_name(name):
    
    if len(name) < 2 or len(name) > 50:
        return False
    return all(c.isalpha() or c.isspace() for c in name)

def validate_age(age):

    try:
        age_int = int(age)
        return 5 <= age_int <= 19
    except ValueError:
        return False

def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10

def validate_class(class_num):
    try:
        class_int = int(class_num)
        return 1 <= class_int <= 12
    except ValueError:
        return False

def validate_marks(marks):
    try:
        marks_num = float(marks)
        return 0 <= marks_num <= 100
    except ValueError:
        return False

def validate_email(email):
    if '@' not in email or '.' not in email:
        return False
    if len(email) < 5 or len(email) > 50:
        return False
    return True


def login():
    users = load_users()
    
    print("\n" + "="*50)
    print("         STUDENT RECORD MANAGEMENT SYSTEM")
    print("="*50)
    print("\n           >>> LOGIN <<<\n")
    
    max_attempts = 3
    attempts = 0
    
    while attempts < max_attempts:
        username = input("Enter Username: ").strip()
        password = input("Enter Password: ").strip()
        
        if username in users and users[username] == password:
            print("\n✓ Login Successful!")
            print(f"Welcome, {username}!")
            return True
        else:
            attempts += 1
            remaining = max_attempts - attempts
            if remaining > 0:
                print(f"\n✗ Invalid credentials! {remaining} attempt(s) remaining.\n")
            else:
                print("\n✗ Maximum login attempts exceeded. Exiting...")
                return False
    
    return False

def add_student():
    students = load_students()
    
    print("\n" + "-"*50)
    print("           ADD NEW STUDENT")
    print("-"*50)
    
    while True:
        student_id = input("\nEnter Student ID (3-10 alphanumeric): ").strip()
        if not validate_student_id(student_id):
            print("✗ Invalid ID! Must be 3-10 alphanumeric characters.")
            continue
        if student_id in students:
            print("✗ Student ID already exists!")
            continue
        break
    
    while True:
        name = input("Enter Student Name: ").strip()
        if not validate_name(name):
            print("✗ Invalid name! Use only letters and spaces (2-50 chars).")
            continue
        break
    
    while True:
        age = input("Enter Age (5-19): ").strip()
        if not validate_age(age):
            print("✗ Invalid age! Must be between 5 and 19.")
            continue
        break
    
    while True:
        phone = input("Enter Phone Number (10 digits): ").strip()
        if not validate_phone(phone):
            print("✗ Invalid phone! Must be exactly 10 digits.")
            continue
        break
    
    while True:
        class_num = input("Enter Class (1-12): ").strip()
        if not validate_class(class_num):
            print("✗ Invalid class! Must be between 1 and 12.")
            continue
        break
    
    while True:
        email = input("Enter Email: ").strip()
        if not validate_email(email):
            print("✗ Invalid email format!")
            continue
        break
    
    subjects = {}
    print("\n--- Enter Subjects and Marks ---")
    print("(Type 'done' when finished)")
    
    while True:
        subject = input("\nEnter Subject Name (or 'done' to finish): ").strip()
        
        if subject.lower() == 'done':
            if len(subjects) == 0:
                print("✗ You must enter at least one subject!")
                continue
            break
        
        if not subject:
            print("✗ Subject name cannot be empty!")
            continue
    
        while True:
            marks = input(f"Enter Marks for {subject} (0-100): ").strip()
            if not validate_marks(marks):
                print("✗ Invalid marks! Must be between 0 and 100.")
                continue
            subjects[subject] = float(marks)
            break
    
    
    total_marks = sum(subjects.values())
    num_subjects = len(subjects)
    percentage = total_marks / num_subjects if num_subjects > 0 else 0
    
    
    students[student_id] = {
        "name": name,
        "age": int(age),
        "phone": phone,
        "class": int(class_num),
        "email": email,
        "subjects": subjects,
        "total_marks": total_marks,
        "percentage": round(percentage, 2),
        
    }
    
    save_students(students)
    print("\n✓ Student record added successfully!")
    print(f"  Total Marks: {total_marks}/{num_subjects * 100}")
    print(f"  Percentage: {percentage:.2f}%")

def view_all_students():
    students = load_students()
    
    print("\n" + "-"*50)
    print("           ALL STUDENT RECORDS")
    print("-"*50)
    
    if not students:
        print("\nNo student records found!")
        return
    
    print(f"\nTotal Students: {len(students)}\n")
    
    for student_id, data in students.items():
        print(f"{'='*50}")
        print(f"Student ID    : {student_id}")
        print(f"Name          : {data['name']}")
        print(f"Age           : {data['age']}")
        print(f"Phone         : {data['phone']}")
        print(f"Class         : {data['class']}")
        print(f"Email         : {data['email']}")
        print(f"\nSubjects & Marks:")
        for subject, marks in data['subjects'].items():
            print(f"  • {subject}: {marks}")
        print(f"\nTotal Marks   : {data['total_marks']}/{len(data['subjects']) * 100}")
        print(f"Percentage    : {data['percentage']}%")
    
    print(f"{'='*50}")

def search_student():
    """Search for a student by ID or Name"""
    students = load_students()
    
    print("\n" + "-"*50)
    print("           SEARCH STUDENT")
    print("-"*50)
    
    if not students:
        print("\nNo student records found!")
        return
    
    print("\n1. Search by Student ID")
    print("2. Search by Name")
    
    while True:
        choice = input("\nEnter choice (1-2): ").strip()
        if choice in ['1', '2']:
            break
        print("✗ Invalid choice! Enter 1 or 2.")
    
    if choice == '1':
        student_id = input("\nEnter Student ID: ").strip()
        if student_id in students:
            data = students[student_id]
            print(f"\n{'='*50}")
            print(f"Student ID    : {student_id}")
            print(f"Name          : {data['name']}")
            print(f"Age           : {data['age']}")
            print(f"Phone         : {data['phone']}")
            print(f"Class         : {data['class']}")
            print(f"Email         : {data['email']}")
            print(f"\nSubjects & Marks:")
            for subject, marks in data['subjects'].items():
                print(f"  • {subject}: {marks}")
            print(f"\nTotal Marks   : {data['total_marks']}/{len(data['subjects']) * 100}")
            print(f"Percentage    : {data['percentage']}%")
            print(f"{'='*50}")
        else:
            print("\n✗ Student not found!")
    
    else:  
        search_name = input("\nEnter Student Name: ").strip().lower()
        found = False
        
        for student_id, data in students.items():
            if search_name in data['name'].lower():
                found = True
                print(f"\n{'='*50}")
                print(f"Student ID    : {student_id}")
                print(f"Name          : {data['name']}")
                print(f"Age           : {data['age']}")
                print(f"Phone         : {data['phone']}")
                print(f"Class         : {data['class']}")
                print(f"Email         : {data['email']}")
                print(f"\nSubjects & Marks:")
                for subject, marks in data['subjects'].items():
                    print(f"  • {subject}: {marks}")
                print(f"\nTotal Marks   : {data['total_marks']}/{len(data['subjects']) * 100}")
                print(f"Percentage    : {data['percentage']}%")
                print(f"{'='*50}")
        
        if not found:
            print("\n✗ No matching students found!")

def update_student():
    """Update an existing student record"""
    students = load_students()
    
    print("\n" + "-"*50)
    print("           UPDATE STUDENT RECORD")
    print("-"*50)
    
    if not students:
        print("\nNo student records found!")
        return
    
    student_id = input("\nEnter Student ID to update: ").strip()
    
    if student_id not in students:
        print("\n✗ Student not found!")
        return
    
    data = students[student_id]
    print(f"\nCurrent Details:")
    print(f"Name   : {data['name']}")
    print(f"Age    : {data['age']}")
    print(f"Phone  : {data['phone']}")
    print(f"Class  : {data['class']}")
    print(f"Email  : {data['email']}")
    print(f"\nSubjects & Marks:")
    for subject, marks in data['subjects'].items():
        print(f"  • {subject}: {marks}")
    
    print("\n(Press Enter to keep current value)")
    
    new_name = input(f"\nNew Name [{data['name']}]: ").strip()
    if new_name:
        if validate_name(new_name):
            data['name'] = new_name
        else:
            print("✗ Invalid name! Keeping current value.")
    
    new_age = input(f"New Age [{data['age']}]: ").strip()
    if new_age:
        if validate_age(new_age):
            data['age'] = int(new_age)
        else:
            print("✗ Invalid age! Keeping current value.")
    
    new_phone = input(f"New Phone [{data['phone']}]: ").strip()
    if new_phone:
        if validate_phone(new_phone):
            data['phone'] = new_phone
        else:
            print("✗ Invalid phone! Keeping current value.")
    

    new_class = input(f"New Class [{data['class']}]: ").strip()
    if new_class:
        if validate_class(new_class):
            data['class'] = int(new_class)
        else:
            print("✗ Invalid class! Keeping current value.")
    
    new_email = input(f"New Email [{data['email']}]: ").strip()
    if new_email:
        if validate_email(new_email):
            data['email'] = new_email
        else:
            print("✗ Invalid email! Keeping current value.")
    
    
    print("\n--- Update Subjects & Marks ---")
    update_subjects = input("Do you want to update subjects/marks? (yes/no): ").strip().lower()
    
    if update_subjects in ['yes', 'y']:
        subjects = {}
        print("\nEnter new subjects and marks (type 'done' when finished)")
        
        while True:
            subject = input("\nEnter Subject Name (or 'done' to finish): ").strip()
            
            if subject.lower() == 'done':
                if len(subjects) == 0:
                    print("✗ You must enter at least one subject!")
                    continue
                break
            
            if not subject:
                print("✗ Subject name cannot be empty!")
                continue
            
            while True:
                marks = input(f"Enter Marks for {subject} (0-100): ").strip()
                if not validate_marks(marks):
                    print("✗ Invalid marks! Must be between 0 and 100.")
                    continue
                subjects[subject] = float(marks)
                break
        

        total_marks = sum(subjects.values())
        num_subjects = len(subjects)
        percentage = total_marks / num_subjects if num_subjects > 0 else 0
        
        data['subjects'] = subjects
        data['total_marks'] = total_marks
        data['percentage'] = round(percentage, 2)
    
    students[student_id] = data
    save_students(students)
    print("\n✓ Student record updated successfully!")

def delete_student():
    students = load_students()
    
    print("\n" + "-"*50)
    print("           DELETE STUDENT RECORD")
    print("-"*50)
    
    if not students:
        print("\nNo student records found!")
        return
    
    student_id = input("\nEnter Student ID to delete: ").strip()
    
    if student_id not in students:
        print("\n✗ Student not found!")
        return
    
    data = students[student_id]
    print(f"\nStudent Details:")
    print(f"ID     : {student_id}")
    print(f"Name   : {data['name']}")
    print(f"Age    : {data['age']}")
    print(f"Class  : {data['class']}")
    print(f"Phone  : {data['phone']}")
    
    while True:
        confirm = input("\nAre you sure you want to delete this record? (yes/no): ").strip().lower()
        if confirm in ['yes', 'y']:
            del students[student_id]
            save_students(students)
            print("\n✓ Student record deleted successfully!")
            break
        elif confirm in ['no', 'n']:
            print("\n✓ Deletion cancelled.")
            break
        else:
            print("✗ Invalid input! Enter 'yes' or 'no'.")

def main_menu():
    while True:
        print("\n" + "="*50)
        print("              MAIN MENU")
        print("="*50)
        print("\n1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        
        while True:
            choice = input("\nEnter your choice (1-6): ").strip()
            if choice in ['1', '2', '3', '4', '5', '6']:
                break
            print("✗ Invalid choice! Please enter a number between 1 and 6.")
        
        if choice == '1':
            add_student()
        elif choice == '2':
            view_all_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            print("\n" + "="*50)
            print("    Thank you for using the system!")
            print("="*50 + "\n")
            break
        
        input("\nPress Enter to continue...")

def main():
    """Main program entry point"""
    if login():
        main_menu()

if __name__ == "__main__":
    main()
    
