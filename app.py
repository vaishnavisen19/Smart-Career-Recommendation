
# import streamlit as st
# import pandas as pd

# from recommendation.engine import recommend_careers


# # Page configuration
# st.set_page_config(
#     page_title="Smart Career Recommendation",
#     page_icon="🎓",
#     layout="wide"
# )


# # Load career dataset
# careers = pd.read_csv("data/careers.csv")

# # Load student dataset
# students = pd.read_csv("data/students.csv")


# # Website heading
# st.title("🎓 Smart Career Recommendation System")

# st.write(
#     "Explore career possibilities based on your "
#     "interests, favourite subjects and skills."
# )

# st.info(
#     "This tool provides exploratory suggestions. "
#     "It does not decide your future or confirm eligibility."
# )


# # Student information
# st.header("Tell us about yourself")


# # Navigation menu
# page = st.sidebar.radio(
#     "Navigation",
#     ["Home", "Analytics Dashboard"]
# )



# name = st.text_input("Enter your name")

# subjects = st.multiselect(
#     "Select your favourite subjects",
#     [
#         "Mathematics",
#         "Computer Science",
#         "Biology",
#         "Chemistry",
#         "Physics",
#         "Accountancy",
#         "Business Studies",
#         "Economics",
#         "Art",
#         "English",
#         "Psychology",
#         "Sociology"
#     ]
# )

# interests = st.multiselect(
#     "Select your interests",
#     [
#         "Technology",
#         "Problem Solving",
#         "Healthcare",
#         "Biology",
#         "Finance",
#         "Business",
#         "Numbers",
#         "Creativity",
#         "Design",
#         "Art",
#         "Education",
#         "Communication",
#         "People",
#         "Behaviour",
#         "Research",
#         "Leadership",
#         "Planning",
#         "Data",
#         "Mathematics"
#     ]
# )

# skills = st.multiselect(
#     "Select your skills",
#     [
#         "Logical Thinking",
#         "Creativity",
#         "Communication",
#         "Empathy",
#         "Analysis",
#         "Programming",
#         "Debugging",
#         "Visual Communication",
#         "Listening",
#         "Research",
#         "Leadership",
#         "Decision Making",
#         "Patience",
#         "Explanation",
#         "Data Analysis"
#     ]
# )

# preferred_stream = st.selectbox(
#     "Which stream would you like to explore?",
#     ["Science", "Commerce", "Arts", "Not sure yet"]
# )


# # Recommendation button
# if st.button("Explore My Career Matches"):

#     if not name.strip():
#         st.warning("Please enter your name.")

#     elif not subjects or not interests or not skills:
#         st.warning(
#             "Please select at least one subject, "
#             "interest and skill."
#         )

#     else:

#         student = {
#             "name": name,
#             "favourite_subjects": ";".join(subjects),
#             "interests": ";".join(interests),
#             "skills": ";".join(skills),
#             "preferred_stream": preferred_stream
#         }

#         results = recommend_careers(
#             student,
#             careers
#         )

#         st.header("Your Career Exploration Results")

#         st.write(f"Hello, {name}!")

#         st.write(
#             "Here are career possibilities based on "
#             "your selected profile."
#         )

#         # Show top 5 recommendations
#         for _, career in results.head(5).iterrows():

#             with st.expander(
#                 f"{career['career']} — "
#                 f"{career['match_score']}% profile match"
#             ):

#                 st.write(
#                     "Example stream:",
#                     career["stream"]
#                 )

#                 st.write(
#                     "Interest match:",
#                     career["interest_score"],
#                     "%"
#                 )

#                 st.write(
#                     "Subject match:",
#                     career["subject_score"],
#                     "%"
#                 )

#                 st.write(
#                     "Skill match:",
#                     career["skill_score"],
#                     "%"
#                 )

#                 st.write(
#                     "Stream preference match:",
#                     career["stream_score"],
#                     "%"
#                 )

#         st.caption(
#             "These percentages measure overlap using "
#             "our prototype formula. They are not "
#             "probabilities of career success."
#         )





import streamlit as st
import pandas as pd

import matplotlib.pyplot as plt
import seaborn as sns

from recommendation.engine import recommend_careers


# Page configuration
st.set_page_config(
    page_title="Smart Career Recommendation",
    page_icon="🎓",
    layout="wide"
)


# Load datasets
careers = pd.read_csv("data/careers.csv")
students = pd.read_csv("data/students.csv")


page = st.sidebar.radio(
    "Navigation",
    ["Home", "Analytics Dashboard", "Career Comparison" ,"Skill Gap Analysis","Career Learning Roadmap"]
)

# HOME PAGE
if page == "Home":

    st.title("🎓 Smart Career Recommendation System")

    st.write(
        "Explore career possibilities based on your "
        "interests, favourite subjects and skills."
    )

    st.info(
        "This prototype provides exploratory career "
        "suggestions, not definitive career decisions."
    )

    st.header("Tell us about yourself")

    name = st.text_input("Enter your name")

    subjects = st.multiselect(
        "Select favourite subjects",
        [
            "Mathematics",
            "Computer Science",
            "Biology",
            "Chemistry",
            "Physics",
            "Accountancy",
            "Business Studies",
            "Economics",
            "Art",
            "English",
            "Psychology",
            "Sociology"
        ]
    )

    interests = st.multiselect(
        "Select interests",
        [
            "Technology",
            "Problem Solving",
            "Healthcare",
            "Biology",
            "Finance",
            "Business",
            "Numbers",
            "Creativity",
            "Design",
            "Art",
            "Education",
            "Communication",
            "People",
            "Behaviour",
            "Research",
            "Leadership",
            "Planning",
            "Data",
            "Mathematics"
        ]
    )

    skills = st.multiselect(
        "Select skills",
        [
            "Logical Thinking",
            "Creativity",
            "Communication",
            "Empathy",
            "Analysis",
            "Programming",
            "Debugging",
            "Visual Communication",
            "Listening",
            "Research",
            "Leadership",
            "Decision Making",
            "Patience",
            "Explanation",
            "Data Analysis"
        ]
    )

    preferred_stream = st.selectbox(
        "Preferred stream",
        ["Science", "Commerce", "Arts", "Not sure yet"]
    )

    if st.button("Explore My Career Matches"):

        if not name.strip():
            st.warning("Please enter your name.")

        elif not subjects or not interests or not skills:
            st.warning(
                "Please select at least one subject, "
                "interest and skill."
            )

        else:

            student = {
                "name": name,
                "favourite_subjects": ";".join(subjects),
                "interests": ";".join(interests),
                "skills": ";".join(skills),
                "preferred_stream": preferred_stream
            }

            results = recommend_careers(
                student,
                careers
            )

            st.header("Your Career Exploration Results")

            for _, career in results.head(5).iterrows():

                with st.expander(
                    f"{career['career']} - "
                    f"{career['match_score']}% profile match"
                ):

                    st.write("Example stream:", career["stream"])
                    st.write("Interest match:", career["interest_score"], "%")
                    st.write("Subject match:", career["subject_score"], "%")
                    st.write("Skill match:", career["skill_score"], "%")
                    st.write("Stream preference match:", career["stream_score"], "%")

            st.caption(
                "Match percentages indicate overlap under our "
                "prototype formula, not career success probability."
            )


# ANALYTICS DASHBOARD
elif page == "Analytics Dashboard":

    st.title("📊 Career Analytics Dashboard")

    st.write(
        "Explore career, stream and skill information "
        "from our sample dataset."
    )

    # Metric cards
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Careers",
        len(careers)
    )

    col2.metric(
        "Total Streams",
        careers["stream"].nunique()
    )

    col3.metric(
        "Sample Student Profiles",
        len(students)
    )

    st.divider()

    # Careers by stream
    st.subheader("Career Distribution by Stream")

    stream_counts = careers["stream"].value_counts()

    fig1, ax1 = plt.subplots()

    stream_counts.plot(
        kind="bar",
        ax=ax1
    )

    ax1.set_xlabel("Stream")
    ax1.set_ylabel("Number of Careers")
    ax1.set_title("Careers in Each Stream")

    st.pyplot(fig1)
    plt.close(fig1)

    # Interest analysis
    st.subheader("Popular Interests Across Careers")

    interest_counts = (
        careers["interests"]
        .str.split(";")
        .explode()
        .str.strip()
        .value_counts()
    )

    fig2, ax2 = plt.subplots()

    sns.barplot(
        x=interest_counts.values,
        y=interest_counts.index,
        ax=ax2
    )

    ax2.set_xlabel("Career Records")
    ax2.set_ylabel("Interests")

    st.pyplot(fig2)
    plt.close(fig2)

    # Skill analysis
    st.subheader("Skills Across Careers")

    skill_counts = (
        careers["skills"]
        .str.split(";")
        .explode()
        .str.strip()
        .value_counts()
    )

    fig3, ax3 = plt.subplots()

    sns.barplot(
        x=skill_counts.values,
        y=skill_counts.index,
        ax=ax3
    )

    ax3.set_xlabel("Career Records")
    ax3.set_ylabel("Skills")

    st.pyplot(fig3)
    plt.close(fig3)

    st.caption(
        "All statistics are calculated from our small "
        "sample dataset. They do not represent real-world "
        "career demand or student population trends."
    )



elif page == "Career Comparison":

    st.title("Career Comparison")
    st.write("Compare two careers and explore their differences.")

    career_names = careers["career"].tolist()

    col1, col2 = st.columns(2)

    with col1:
        career1_name = st.selectbox(
            "Select First Career",
            career_names,
            key="career1"
        )

    with col2:
        career2_name = st.selectbox(
            "Select Second Career",
            career_names,
            index=1,
            key="career2"
        )

    career1 = careers[careers["career"] == career1_name].iloc[0]
    career2 = careers[careers["career"] == career2_name].iloc[0]

    st.subheader("Career Comparison")

    comparison_data = {
        "Category": [
            "Stream",
            "Interests",
            "Subjects",
            "Skills",
            "Description"
        ],
        career1_name: [
            career1["stream"],
            career1["interests"],
            career1["subjects"],
            career1["skills"],
            career1["description"]
        ],
        career2_name: [
            career2["stream"],
            career2["interests"],
            career2["subjects"],
            career2["skills"],
            career2["description"]
        ]
    }

    comparison_df = pd.DataFrame(comparison_data)

    st.dataframe(
        comparison_df,
        use_container_width=True,
        hide_index=True
    )



elif page == "Skill Gap Analysis":

    st.title("Skill Gap Analysis")

    st.write(
        "Explore the skills associated with a career "
        "and compare them with your selected skills."
    )

    # Select a career
    career_names = careers["career"].tolist()

    selected_career = st.selectbox(
        "Choose your target career",
        career_names,
        key="skill_gap_career"
    )

    # Get selected career information
    career = careers[
        careers["career"] == selected_career
    ].iloc[0]

    # Extract skills from the dataset
    required_skills = {
        skill.strip()
        for skill in str(career["skills"]).split(";")
        if skill.strip()
    }

    # Collect all available skills
    all_skills = sorted({
        skill.strip()
        for value in careers["skills"].dropna()
        for skill in str(value).split(";")
        if skill.strip()
    })

    # Student selects existing skills
    student_skills = st.multiselect(
        "Select skills you already have or have practised",
        all_skills,
        key="student_existing_skills"
    )

    if student_skills:

        student_skill_set = set(student_skills)

        # Find common skills
        matching_skills = (
            student_skill_set & required_skills
        )

        # Find other skills to explore
        skills_to_explore = (
            required_skills - student_skill_set
        )

        # Calculate overlap percentage
        match_percentage = (
            len(matching_skills) / len(required_skills)
        ) * 100 if required_skills else 0

        st.subheader("Your Skill Analysis")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Matching Skills",
            len(matching_skills)
        )

        col2.metric(
            "Skills to Explore",
            len(skills_to_explore)
        )

        col3.metric(
            "Skill Overlap",
            f"{match_percentage:.1f}%"
        )

        st.subheader("Skills You Already Selected")

        if matching_skills:
            st.success(", ".join(sorted(matching_skills)))
        else:
            st.info("No matching skills selected yet.")

        st.subheader("Other Skills to Explore")

        if skills_to_explore:
            for skill in sorted(skills_to_explore):
                st.write(f"• {skill}")
        else:
            st.success(
                "You selected all the skills listed for this career!"
            )

        st.caption(
            "Note: This percentage measures overlap with our "
            "sample dataset. It does not measure your actual "
            "ability or predict career success."
        )

    else:
        st.info(
            "Select at least one skill to see your analysis."
        )

elif page == "Career Learning Roadmap":

    st.title("Career Learning Roadmap")

    st.write(
        "Explore possible learning steps for your selected career."
    )

    career_names = careers["career"].tolist()

    selected_career = st.selectbox(
        "Select a career",
        career_names,
        key="roadmap_career"
    )

    roadmaps = {
        "Software Developer": [
            "Explore Mathematics and logical thinking",
            "Understand basic computer concepts",
            "Learn beginner Python programming",
            "Practise HTML, CSS and JavaScript",
            "Build a small website or calculator project",
            "Explore suitable further education options"
        ],

        "Data Scientist": [
            "Strengthen Mathematics",
            "Explore basic Statistics",
            "Learn Python fundamentals",
            "Practise working with datasets",
            "Explore Pandas and data visualisation",
            "Create a beginner data analysis project"
        ],

        "Doctor": [
            "Explore Biology and Chemistry",
            "Build a strong foundation in Science",
            "Develop communication skills",
            "Explore medical careers and their responsibilities",
            "Understand official education and eligibility pathways"
        ],

        "Chartered Accountant": [
            "Explore Mathematics and Accountancy",
            "Understand basic financial concepts",
            "Develop analytical thinking",
            "Explore business and economics",
            "Learn about the official CA education pathway"
        ],

        "Business Manager": [
            "Explore Business Studies and Economics",
            "Practise communication skills",
            "Understand planning and decision-making",
            "Explore basic business concepts",
            "Try a small school business-planning project"
        ],

        "Psychologist": [
            "Explore Biology and Psychology",
            "Develop listening and communication skills",
            "Explore human behaviour",
            "Read beginner-level psychology material",
            "Research recognised psychology education pathways"
        ],

        "Graphic Designer": [
            "Explore Art and Design",
            "Practise creativity and visual communication",
            "Understand colours, shapes and typography",
            "Explore beginner design software",
            "Create a small design portfolio"
        ],

        "Teacher": [
            "Strengthen your favourite academic subjects",
            "Practise explaining concepts clearly",
            "Develop communication skills",
            "Explore different teaching methods",
            "Research recognised teacher education pathways"
        ]
    }

    selected_roadmap = roadmaps.get(
        selected_career,
        ["Explore this career and research suitable learning options."]
    )

    st.subheader(f"Your Roadmap: {selected_career}")

    st.write(
        "Follow these steps at your own pace. "
        "You can explore them in the order shown."
    )

    for index, step in enumerate(selected_roadmap, start=1):

        st.write(f"### Step {index}")

        st.info(step)

    st.caption(
        "This is a sample learning roadmap. Actual subject "
        "choices, qualifications and eligibility depend on "
        "your education board and the relevant institution."
    )