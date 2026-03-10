import streamlit as st
import pandas as pd
import datetime
import time


st.set_page_config(
    page_title="Student Workflow",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
    <style>
    .stProgress > div > div > div > div { background-color: #4CAF50; }
    .main-header { font-size: 2.5rem; color: #4B4B4B; font-weight: bold; }
    </style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2906/2906274.png", width=80) 
    st.title("Student Workflow ")
    
    page = st.radio(
        "Go to:",
        ["📊 Dashboard", "🛠️ Project Blueprint", "👥 Members", "ℹ️ About App"]
    )

    st.divider()
    focus_mode = st.toggle("Enable Focus Mode")
    if focus_mode:
        st.toast('Focus mode Activated! Notifiation muted.', icon='🤔')
        st.info("Focus mode is ON. Finish your coding!")

# Dashboard Page

if page == "📊 Dashboard":
    st.markdown('<p class="main-header"> Student Workflow Dashboard</p>', unsafe_allow_html=True)
    st.caption("Your central command for hackathons and group projects.")
    col1, col2, col3 = st.columns(3)


    with col1:
        st.metric(label="Hours Coded This Week", value="24 hrs", delta="4 hrs", delta_color="normal")
    with col2:
        st.metric(label="Bugs Smashed", value="15", delta="3", delta_color="normal")
    with col3:
        st.metric(label="Coffee Consumed", value="12 Cups", delta="-2 Cups", delta_color="inverse")
    
    st.subheader("Project Completion")
    st.progress(65, text="Projetc 1 Progress: 65%")

    st.divider()

    st.subheader("Wellness Check")
    stress_level = st.slider("How stressed are you feeling today?", 1, 10, 5)

    if stress_level >= 8:
        st.warning("Take a break, you have a high stress level, take some rest and drink water!")
        if st.button("Cooldown 🎶"):
            st.snow()
    elif stress_level <= 3:
        st.success("You are in the zone! Keep up the great work")

# Project Blueprint Page

elif page == "🛠️ Project Blueprint":
    st.title("🛠️ Project Blueprint")

    tab1, tab2 = st.tabs(["📝 Core Details", "🎨 Design & Assets"])

    with tab1:
        project_name = st.text_input("Project Name", placeholder="e.g., Auto-Grader 9000")

        description = st.text_area("Project Description", height=100, placeholder="What problem does this solve?")

        col_a, col_b = st.columns(2)
        with col_a:
            difficulty = st.selectbox("Estimated Difficulty", ["Beginner", "Intermediate", "Advanced", "Nightmare"])
        with col_b:
            deadline = st.date_input("Submission Deadline", datetime.date.today() + datetime.timedelta(days=7))

        tech_stack = st.multiselect(
            "Tech Stack",
            ["Python", "Streamlit", "Ubuntu WSL", "Git", "GitHub", "Pandas", "React", "Firebase"],
            default=["Python", "Streamlit", "Git"]
        )

        if st.button("Save Blueprint"):
            if project_name:
                st.success(f"Project '{project_name}' saved successfully!")
            else:
                st.error("Please enter your project information before saving.")

    with tab2:
        st.write("Configure the look and feel of your app.")
        brand_color = st.color_picker("Pick a Brand Color", "#00f900") 
        st.write(f"The chosen hex code is: `{brand_color}`")

        uploaded_file = st.file_uploader("Upload Wireframes or Logo (PNG/JPG)", type=['png', 'jpg'])
        if uploaded_file:
            st.info("File uploaded successfully into storage.")

# Member page

elif page == "👥 Members":
    st.title("👥 Members")
    st.write("Manage your group project/hackathons team members and assign tasks.")
    data = {
        "Name": ["You (Admin)", "Malupiton", "Cong"],
        "Role": ["Full-Stack", "Backend", "UI/UX"],
        "Tasks Completed": [12, 8, 15],
        "Active": [True, True, True]
    }
    df = pd.DataFrame(data)

    st.write("*(You can edit this table directly! Try changing a role or unchecking the Active box)*")
    edited_df = st.data_editor(df, num_rows="dynamic", use_container_width=True)

    st.divider()

    with st.popover("📩 Quick Invite New Member"):
        st.write("Send a quick invite link to a classmate.")
        email = st.text_input("Member's Email")
        if st.button("Send Invite"):
            st.toast(f"Invite sent to {email}!", icon="📧")
    
    st.divider()
    st.write("Rate your Member's help ")
    feedback = st.feedback("stars")
    if feedback is not None:
        st.toast(f"You rated member help {feedback + 1} stars!", icon="⭐")

# About page

elif page == "ℹ️ About App":
    st.title("About this App")

    with st.expander("📖 Read the App Details (Click to Expand)", expanded=True):
        st.markdown("""
        ### What the app does (Use-case)
        **Student Workflow** is a centralized productivity dashboard designed for hackathons and academic group projects. It allows users to track their coding wellness, plan out project blueprints (tech stack, deadlines, descriptions), and interactively manage their members.
        
        ### Who the target user is
        The target users are **Student Programmers**, **IT Students** , **Computer Science Majors**, and **Hackathon Participants**. 
        
        ### What inputs does the app collect?
        * **Boolean/Toggles:** Focus Mode toggles.
        * **Sliders:** User stress/wellness levels.
        * **Text & Selections:** Project names, descriptions, difficulty dropdowns, and multi-select tech stacks.
        * **Dates & Colors:** Project deadlines and UI brand colors.
        * **Files:** Image uploads for wireframes or Logo.
        * **Data Grids:** Directly editable tables for team members.
        
        ### What output does it show?
        * **Metrics:** Calculated displays of hours coded and bugs fixed.
        * **Progress Bars:** Visual representation of project completion.
        * **Notifications:** Toasts, success/error messages, and snow effects based on user interaction.
        * **Dynamic Tables:** Updated dataframes based on user edits.
        """)
    