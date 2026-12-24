# Student Management REST API

A Student Management REST API developed using **Python and FastAPI** to perform CRUD operations on student records.

## Project Overview

This project demonstrates how RESTful APIs can be developed using FastAPI. It allows users to create, retrieve, update and delete student information through HTTP requests.

## Technologies Used

- Python 3.14
- FastAPI
- Uvicorn
- Pydantic
- Visual Studio Code
- Git and GitHub

## Features

- Add new student records.
- Retrieve all student details.
- Retrieve an individual student using Student ID.
- Update existing student information.
- Delete student records using Student ID.
- Validate incoming data using Pydantic.
- Handle errors for unavailable student records and duplicate IDs.

## API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| POST | `/student` | Add a student |
| GET | `/student` | View all students |
| GET | `/student/{student_id}` | View one student |
| PUT | `/student/{student_id}` | Update student details |
| DELETE | `/student/{student_id}` | Delete a student |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Angelin0803/RestAPI_miniproject.git
```

### 2. Navigate to the project folder

```bash
cd RestAPI_miniproject
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m uvicorn main:app --reload
```

## API Documentation

After starting the server, open:

- Application: http://127.0.0.1:8000
- Interactive API documentation: http://127.0.0.1:8000/docs

## Learning Outcomes

- Understanding REST API architecture.
- Implementing CRUD operations.
- Working with HTTP methods and endpoints.
- Using FastAPI and Pydantic.
- Handling API requests and responses.
- Managing projects using Git and GitHub.

## Future Enhancements

- Integrate a database such as SQLite or MySQL.
- Implement authentication and authorization.
- Add improved validation and error handling.

## Author

**Angelin Abigail**

GitHub: https://github.com/Angelin0803

---

*This project was developed as a hands-on learning project to explore REST API development using FastAPI and Python.*