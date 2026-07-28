import random
from app import create_app
from app.models import db
from app.models.employee import Employee

app = create_app()

names = [
    "Aarav", "Vivaan", "Aditya", "Krishna", "Rohan",
    "Priya", "Ananya", "Sneha", "Ishita", "Neha",
    "Rahul", "Karan", "Arjun", "Meera", "Simran",
    "Akash", "Nikhil", "Pooja", "Ritika", "Sakshi",
    "Aman", "Harsh", "Varun", "Yash", "Tanya",
    "Diya", "Riya", "Ankit", "Shreya", "Vikas",
    "Kabir", "Aditi", "Mohit", "Naina", "Sarthak"
]

departments = [
    "IT",
    "HR",
    "Finance",
    "Marketing",
    "Sales",
    "Operations"
]

with app.app_context():

    for i in range(1, 101):

        employee = Employee(
            name=f"{random.choice(names)} {i}",
            email=f"employee{i}@gmail.com",
            password="1234",
            salary=random.randint(30000, 150000),
            department=random.choice(departments)
        )

        db.session.add(employee)

    db.session.commit()

print("100 Employees Added Successfully!")