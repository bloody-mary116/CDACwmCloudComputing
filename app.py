from flask import Flask

app = Flask(__name__)

employees = [
    {
        "id": 1,
        "name": "Arjun",
        "city": "Kochi",
        "department": "IT"
    },
    {
        "id": 2,
        "name": "Rahul",
        "city": "Trivandrum",
        "department": "HR"
    },
    {
        "id": 3,
        "name": "Priya",
        "city": "Kottayam",
        "department": "Finance"
    },
    {
        "id": 4,
        "name": "Anjali",
        "city": "Kozhikode",
        "department": "Marketing"
    },
    {
        "id": 5,
        "name": "Vishnu",
        "city": "Thrissur",
        "department": "Development"
    }
]


@app.get('/')
def home():
    return {
        "message": "Welcome to Emp Management API!",
        "application": "Emp Management API",
        "version": "1.0.0"
    }


@app.get('/employees')
def get_employees():
    return employees, 200


if __name__ == '__main__':
    app.run(debug=True)