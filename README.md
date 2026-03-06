# EduFlow-Check — Attendance System

EduFlow-Check is a modern, high-performance web application designed to automate attendance tracking in training centers. It uses Flask for the backend and SQLite for data persistence.

## 🚀 Features

- **Real-time Dashboard**: Instantly view the list of present students.
- **Manual Check-in**: Intuitive interface to register a student manually via a form.
- **Quick Check-in (URL)**: Dynamic route `/check-in/<name>` for ultra-fast registration.
- **SQLite Persistence**: Data is saved locally in `instance/presences.db`.
- **Premium Design**: "Editorial/Fashion" aesthetic with a steel blue dark theme and bold typography (Barlow Condensed).
- **Error Handling**: Custom 404 error page.

## 🛠️ Installation

1. Navigate to the project directory:
   ```bash
   cd "systeme de pointage"
   ```

2. Create a virtual environment:
   ```bash
   python3 -m venv venv
   ```

3. Activate the virtual environment:
   - On macOS/Linux: `source venv/bin/activate`
   - On Windows: `venv\Scripts\activate`

4. Install dependencies:
   ```bash
   pip install Flask Flask-SQLAlchemy
   ```

## 🏁 How to Run

To start the development server:
```bash
python app.py
```
The application will be accessible at: [http://127.0.0.1:5000](http://127.0.0.1:5000)

## 📁 Project Structure

```text
.
├── app.py              # Main Flask application & DB Models
├── instance/           # Folder containing the SQLite DB (presences.db)
├── static/
│   └── style.css       # CSS Design (Steel Blue Theme)
├── templates/          # Jinja2 Templates
│   ├── base.html       # Global structure (Inheritance)
│   ├── index.html      # Home page (Attendance List)
│   ├── formulaire.html # Check-in page (Form)
│   └── 404.html        # Error page
└── README.md           # Project documentation
```

---
*Developed as part of the Flask Mini-Project.*
