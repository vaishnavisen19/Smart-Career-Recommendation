# Smart Career Recommendation System

## Project Overview
Smart Career Recommendation System is a beginner-friendly career exploration website designed to help Class 10 students explore possible career options based on their interests, favourite subjects, and selected skills.

## Features
1. **Career Recommendations** – Suggests careers based on student preferences.
2. **Analytics Dashboard** – Displays career, interest, and skill analysis.
3. **Career Comparison** – Compares two careers based on subjects, interests, and skills.
4. **Skill Gap Analysis** – Shows overlapping skills and additional skills to explore.
5. **Career Learning Roadmap** – Provides suggested learning steps for different careers.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn (installed; not currently used in the recommendation engine)
- Streamlit
- CSV

## Project Structure

```text
Smart-Career-Recommendation/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   ├── careers.csv
│   ├── students.csv
│   ├── career_interests.png
│   └── career_skills.png
├── analysis/
│   └── career_analysis.py
└── recommendation/
    └── engine.py
```

## Installation and Setup

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment.

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

4. Install the dependencies.

```bash
python -m pip install -r requirements.txt
```

5. Run the application.

```bash
python -m streamlit run app.py
```

## Recommendation Method

The prototype uses a transparent, rule-based matching method. It compares student interests, favourite subjects, selected skills, and preferred stream with career information in the dataset.

The displayed match score is an overlap-based score. It is not a probability of career success or a scientifically validated aptitude assessment.

## Dataset

The project uses a small illustrative sample dataset. Its charts and recommendations should not be interpreted as actual labour-market statistics or definitive career guidance.

## Future Improvements
- Add a larger, verified career dataset.
- Improve recommendation testing.
- Add student-friendly career information.
- Develop more personalised learning suggestions.
- Evaluate recommendation quality using suitable real-world data.

## Disclaimer
This project is an educational prototype. Students should explore career options with support from parents, teachers, and qualified career counsellors. Subject combinations and eligibility should be checked with the relevant education board and institutions.