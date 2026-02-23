# Forensic Management System

A Flask-based web application for managing forensics cases, evidence, and officer activity. This system provides a secure environment for forensics departments to handle digital and physical investigations.

## 🚀 Features

- **Secure Authentication**: Register and login with hashed password security.
- **Case Dashboard**: Track case status, assigned officers, and incident locations.
- **Evidence Management**: Upload and manage digital evidence (photos, fingerprints) linked to cases.
- **Access Logs**: Automated auditing of system access (login/logout events).
- **Lab Information**: Portal for viewing laboratory status and details.
- **Officer Management**: Directory for managing officer profiles and assignments.

## 🛠️ Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd <project-folder>
   ```

2. **Set up a Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize the Database**:
   ```bash
   python app/init_db.py
   ```

5. **Run the Application**:
   ```bash
   python app/app.py
   ```

## 🏗️ Project Structure

```text
├── app/
│   ├── static/          # CSS and static assets
│   ├── templates/       # HTML templates (Jinja2)
│   ├── app.py           # Core application logic
│   ├── db.py            # Database connection module
│   ├── init_db.py       # Database initialization script
│   └── forensics.db     # Local SQLite database (auto-generated)
├── requirements.txt      # Project dependencies
├── .gitignore            # Files excluded from Git
└── README.md             # Project documentation
```

## 🛡️ Technologies Used

- **Backend**: Python, Flask
- **Database**: SQLite (SQL)
- **Security**: Werkzeug (Password Hashing)
- **Frontend**: HTML5, CSS3

## 📝 License

This project is open-source and available under the MIT License.
