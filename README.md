
# 🎓 EduPulse – Student Performance Dashboard

EduPulse is an interactive student performance analytics dashboard built using Python, Streamlit, Pandas, and Plotly. It helps analyze student academic performance, attendance, subject-wise marks, and individual student progress through interactive visualizations.

## ✨ Features

- Interactive student performance dashboard.
- Overall academic performance statistics.
- Student attendance monitoring.
- Department-wise student analysis.
- Subject-wise marks comparison.
- Individual student performance profiles.
- Dynamic filters for student records.
- Interactive charts and visualizations.
- CSV export of filtered student records.
- Performance grading and attendance classification.
- Responsive and modern user interface.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend logic |
| Streamlit | Dashboard development |
| Pandas | Data processing |
| Plotly | Interactive visualizations |
| CSV | Dataset storage |

## 📁 Project Structure

```text
EduPulse-Dashboard/
│
├── app.py
├── student_marks.csv
├── students.csv
├── requirements.txt
├── logo.png
│
├── assets/
│   ├── logo.png
│   └── logo_modern.png
│
└── .streamlit/
    └── config.toml
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/prain-singh/EduPulse-Dashboard.git
```

### 2. Navigate to the project directory

```bash
cd EduPulse-Dashboard
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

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
streamlit run app.py
```

Open your browser:

```text
http://localhost:8501
```

## 📊 Dashboard Modules

### 1. Performance Overview
- Total number of students.
- Average academic marks.
- Average attendance.
- Top-performing students.
- Department distribution.
- Attendance versus academic performance.

### 2. Subject Analytics
- Subject-wise average marks.
- Highest marks in each subject.
- Comparative performance analysis.

### 3. Student Profile
- Individual student performance.
- Subject-wise marks.
- Overall grade.
- Attendance status.
- Comparison with class averages.

### 4. Records Explorer
- View student records.
- Apply dynamic filters.
- Export filtered records into CSV format.

## 🧮 Grading System

| Average Marks | Grade |
|---|---|
| 90 and above | A+ (Outstanding) |
| 80–89 | A (Excellent) |
| 70–79 | B (Good) |
| 60–69 | C (Average) |
| Below 60 | Needs Support |

## 📅 Attendance Classification

| Attendance | Status |
|---|---|
| 90% and above | Excellent |
| 75%–89% | Good |
| Below 75% | At Risk |

## 📂 Dataset

The dashboard uses `student_marks.csv` as its primary dataset.

The dataset contains:
- Student Name
- Department
- Attendance
- Mathematics Marks
- Science Marks
- English Marks
- Social Studies Marks
- Language Marks

## 📦 Requirements

```text
streamlit
pandas
plotly
```

## 🚀 Future Enhancements

- Database integration.
- Student and administrator authentication.
- Predictive student performance analytics.
- Automated attendance alerts.
- Semester-wise performance tracking.
- PDF report generation.

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Commit your changes.
5. Submit a pull request.

## 📄 License

No license has currently been specified for this project.

---

**Developed using Python, Streamlit, Pandas, and Plotly.**
