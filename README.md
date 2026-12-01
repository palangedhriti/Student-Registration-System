```markdown
# Student Record Management Portal

A full-stack web application built with Python and Django designed to manage student data efficiently through complete CRUD (Create, Read, Update, Delete) operations.

---

## Features
* **Full-Stack Architecture:** Built using Python and Django for robust backend management.
* **CRUD Operations:** Seamlessly add, view, update, and delete student records.
* **Relational Database:** Uses SQLite3 for persistent local data storage.
* **Version Control:** Managed using Git and GitHub.

---

## Tech Stack
* **Backend:** Python, Django
* **Frontend:** HTML, CSS
* **Database:** SQLite3
* **Tools:** Git, GitHub, Jupyter Notebook

---

## Getting Started

Follow these steps to run the project locally:

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd Rubiccon-training-

```

2. **Create and activate a virtual environment:**
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate

```


3. **Install dependencies:**
```bash
pip install django

```


4. **Run database migrations:**
```bash
python manage.py makemigrations
python manage.py migrate

```


5. **Start the server:**
```bash
python manage.py runserver

```


6. **Open in browser:**
Navigate to `http://127.0.0.1:8000/`.

---

## Project Structure

```text
Rubiccon-training-/
│
├── student_portal_project/ # Project settings and configuration
├── student_records/        # Core app (views, models, logic)
├── students/               # HTML templates and static files
├── db.sqlite3              # Database file
└── manage.py               # Django utility script

```

```

```
