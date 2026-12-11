
import pandas as pd

def convert_to_set(value):
    """Convert semicolon-separated text into a set."""
    if pd.isna(value) or not str(value).strip():
        return set()

    return {
        item.strip().lower()
        for item in str(value).split(";")
        if item.strip()
    }

def calculate_match(student_values, career_values):
    """Calculate percentage overlap using Jaccard similarity."""

    student_set = convert_to_set(student_values)
    career_set = convert_to_set(career_values)

    if not student_set or not career_set:
        return 0

    common = student_set.intersection(career_set)
    combined = student_set.union(career_set)

    return (len(common) / len(combined)) * 100

def recommend_careers(student, careers_df):

    results = []

    for _, career in careers_df.iterrows():

        interest_score = calculate_match(
            student["interests"],
            career["interests"]
        )

        subject_score = calculate_match(
            student["favourite_subjects"],
            career["subjects"]
        )

        skill_score = calculate_match(
            student["skills"],
            career["skills"]
        )

        stream_score = (
            100 if str(student["preferred_stream"]).strip().lower()
            == str(career["stream"]).strip().lower()
            else 0
        )

        final_score = (
            interest_score * 0.40
            + subject_score * 0.30
            + skill_score * 0.20
            + stream_score * 0.10
        )

        results.append({
            "career": career["career"],
            "stream": career["stream"],
            "interest_score": round(interest_score, 2),
            "subject_score": round(subject_score, 2),
            "skill_score": round(skill_score, 2),
            "stream_score": stream_score,
            "match_score": round(final_score, 2)
        })

    results_df = pd.DataFrame(results)

    return results_df.sort_values(
        by="match_score",
        ascending=False
    )

# # Run a sample recommendation for Aarav
# if __name__ == "__main__":

    students = pd.read_csv("data/students.csv")
    careers = pd.read_csv("data/careers.csv")

    student = students[students["student_id"] == 101].iloc[0]

    recommendations = recommend_careers(student, careers)

    print("\nCareer recommendations for", student["name"])
    print(
        recommendations.head(5).to_string(index=False)
    )



    # Testing recommendation engine

def test_recommendation_engine():

    careers_df = pd.read_csv("data/careers.csv")

    student = {
        "name": "Test Student",
        "favourite_subjects": "Mathematics;Computer Science",
        "interests": "Technology;Problem Solving",
        "skills": "Logical Thinking;Creativity",
        "preferred_stream": "Science"
    }

    results = recommend_careers(student, careers_df)

    # Test 1: Recommendations should not be empty
    assert not results.empty, "No recommendations found!"

    # Test 2: Results should contain career names
    assert "career" in results.columns, "Career column missing!"

    # Test 3: Scores should be between 0 and 100
    assert results["match_score"].between(0, 100).all(), \
        "Invalid recommendation score!"

    # Test 4: Results should be sorted from highest to lowest
    assert results["match_score"].is_monotonic_decreasing, \
        "Recommendations are not sorted!"

    print("All recommendation tests passed!")


if __name__ == "__main__":
    test_recommendation_engine()