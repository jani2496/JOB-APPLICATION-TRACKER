# 💼 JobTrack – Job Application Tracker

JobTrack is a Python-based job application tracking web application built using Streamlit and SQLite. It helps users organize job applications, monitor application progress, manage interviews, and track follow-up dates through an interactive dashboard.

## 🚀 Features

### 📊 Interactive Dashboard
- Track total job applications.
- Monitor interviews, offers, assessments, and rejections.
- Visualize application statuses using interactive charts.
- View recently added applications.

### 📝 Application Management
- Add new job applications.
- Store company names, job roles, locations, and salary details.
- Search applications by company or job role.
- Filter applications by company and status.
- Edit existing application details.
- Update application statuses.
- Delete applications.

### 📅 Follow-up Tracker
- Schedule follow-up dates.
- View upcoming follow-ups.
- Identify overdue follow-ups.
- Monitor follow-up progress.

### 💾 Database Management
- SQLite database integration.
- Persistent local data storage.
- Organized database operations.

## 🛠️ Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- Plotly

## 📁 Project Structure

```text
JOB-APPLICATION-TRACKER/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── database/
    └── job_applications.db (generated locally)
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/jani2496/JOB-APPLICATION-TRACKER.git
```

### 2. Navigate to the project directory

```bash
cd JOB-APPLICATION-TRACKER
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

**Windows:**

```powershell
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your default web browser.

## 🎯 Project Objective

The objective of JobTrack is to simplify job application management by providing a centralized platform for organizing applications, tracking recruitment progress, and managing follow-up schedules.

## 🔮 Future Enhancements

- Resume management and storage.
- Email reminders for interviews and follow-ups.
- Calendar integration.
- Advanced analytics and reports.
- User authentication.
- Cloud database integration.

## 👩‍💻 Author

**Sanika Jani**

- GitHub: [@jani2496](https://github.com/jani2496)

## ⭐ Support

If you find this project useful, consider giving it a star!