
import streamlit as st
import pandas as pd
import plotly.express as px

from datetime import date, timedelta

from database import (
    init_db,
    add_application,
    get_applications,
    update_application_status,
    edit_application,
    delete_application
)

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="JobTrack | Application Tracker",
    page_icon="💼",
    layout="wide"
)

init_db()

STATUSES = [
    "Applied",
    "Assessment",
    "Interview",
    "Offered",
    "Rejected",
    "Withdrawn"
]

# ---------------- CUSTOM STYLING ----------------

st.markdown("""
<style>
    .main {
        background-color: #f8fafc;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    .main-title {
        font-size: 34px;
        font-weight: 800;
        color: #1e293b;
    }

    .subtitle {
        color: #64748b;
        font-size: 15px;
    }

    div[data-testid="stMetric"] {
        background: white;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
    }

    .stButton button {
        border-radius: 8px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- HELPER FUNCTIONS ----------------

def load_data():
    applications = get_applications()

    df = pd.DataFrame(applications)

    if not df.empty:
        df["application_date"] = pd.to_datetime(
            df["application_date"], errors="coerce"
        )

        df["follow_up_date"] = pd.to_datetime(
            df["follow_up_date"], errors="coerce"
        )

    return df


def show_header():
    st.markdown(
        '<div class="main-title">💼 JobTrack</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Your personal job application management dashboard'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()


df = load_data()


# ---------------- SIDEBAR ----------------

st.sidebar.title("💼 JobTrack")
st.sidebar.caption("Job Application Tracker")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Add Application",
        "Manage Applications",
        "Follow-ups"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Stay organized. Track applications. "
    "Move closer to your career goals."
)


# ==================================================
# DASHBOARD
# ==================================================

if page == "Dashboard":

    show_header()

    if df.empty:

        st.info(
            "Welcome to JobTrack! Add your first job application "
            "to start tracking your progress."
        )

        st.subheader("Getting Started")

        st.write("1. Add a company and job role.")
        st.write("2. Update your application status.")
        st.write("3. Track interviews and follow-up dates.")
        st.write("4. Monitor your progress here.")

    else:

        total = len(df)

        applied = int((df["status"] == "Applied").sum())
        assessments = int((df["status"] == "Assessment").sum())
        interviews = int((df["status"] == "Interview").sum())
        offers = int((df["status"] == "Offered").sum())
        rejected = int((df["status"] == "Rejected").sum())

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Applications", total)
        col2.metric("Interviews", interviews)
        col3.metric("Offers", offers)

        col4, col5, col6 = st.columns(3)

        col4.metric("Applied", applied)
        col5.metric("Assessments", assessments)
        col6.metric("Rejected", rejected)

        st.divider()

        st.subheader("📊 Application Analytics")

        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:

            status_counts = (
                df["status"]
                .value_counts()
                .reset_index()
            )

            status_counts.columns = ["Status", "Count"]

            fig = px.pie(
                status_counts,
                names="Status",
                values="Count",
                hole=0.45,
                title="Applications by Status"
            )

            st.plotly_chart(fig, use_container_width=True)

        with chart_col2:

            company_counts = (
                df["company"]
                .value_counts()
                .head(10)
                .reset_index()
            )

            company_counts.columns = ["Company", "Applications"]

            fig = px.bar(
                company_counts,
                x="Company",
                y="Applications",
                title="Applications by Company",
                color="Applications"
            )

            st.plotly_chart(fig, use_container_width=True)

        st.divider()

        st.subheader("📋 Recent Applications")

        recent = df.sort_values(
            "application_date",
            ascending=False
        ).head(5)

        st.dataframe(
            recent[
                [
                    "company",
                    "role",
                    "application_date",
                    "status"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )


# ==================================================
# ADD APPLICATION
# ==================================================

elif page == "Add Application":

    show_header()

    st.subheader("➕ Add New Job Application")

    with st.form("add_application_form"):

        col1, col2 = st.columns(2)

        with col1:

            company = st.text_input("Company Name *")

            role = st.text_input("Job Role *")

            location = st.text_input("Job Location")

            job_type = st.selectbox(
                "Job Type",
                [
                    "Internship",
                    "Full-time",
                    "Part-time",
                    "Remote",
                    "Contract"
                ]
            )

            salary = st.text_input(
                "Salary / Stipend",
                placeholder="Example: ₹20,000 per month"
            )

        with col2:

            application_date = st.date_input(
                "Application Date",
                value=date.today(),
                max_value=date.today()
            )

            status = st.selectbox(
                "Application Status",
                STATUSES
            )

            job_link = st.text_input(
                "Job Posting URL",
                placeholder="https://example.com/job"
            )

            set_follow_up = st.checkbox(
                "Set a follow-up date?"
            )

            follow_up_date = None

            if set_follow_up:

                follow_up_date = st.date_input(
                    "Follow-up Date",
                    value=date.today() + timedelta(days=7),
                    min_value=date.today()
                )

        notes = st.text_area(
            "Notes",
            placeholder="Add interview details, recruiter information, etc."
        )

        submitted = st.form_submit_button(
            "Save Application",
            use_container_width=True
        )

        if submitted:

            if not company.strip() or not role.strip():

                st.error(
                    "Please enter both company name and job role."
                )

            elif (
                follow_up_date is not None
                and follow_up_date < application_date
            ):

                st.error(
                    "Follow-up date cannot be earlier than application date."
                )

            else:

                add_application(
                    company.strip(),
                    role.strip(),
                    location.strip(),
                    job_type,
                    salary.strip(),
                    application_date.isoformat(),
                    status,
                    job_link.strip(),
                    notes.strip(),
                    follow_up_date.isoformat()
                    if follow_up_date else None
                )

                st.success(
                    f"Application to {company} added successfully!"
                )

                st.rerun()


# ==================================================
# MANAGE APPLICATIONS
# ==================================================

elif page == "Manage Applications":

    show_header()

    st.subheader("📝 Manage Your Applications")

    if df.empty:

        st.info("No applications found. Add your first application.")

    else:

        search = st.text_input(
            "🔍 Search by company or job role"
        )

        col1, col2 = st.columns(2)

        with col1:

            status_filter = st.selectbox(
                "Filter by Status",
                ["All"] + STATUSES
            )

        with col2:

            company_filter = st.selectbox(
                "Filter by Company",
                ["All"] + sorted(
                    df["company"].dropna().unique().tolist()
                )
            )

        filtered = df.copy()

        if search:

            filtered = filtered[
                filtered["company"].str.contains(
                    search, case=False, na=False
                )
                |
                filtered["role"].str.contains(
                    search, case=False, na=False
                )
            ]

        if status_filter != "All":

            filtered = filtered[
                filtered["status"] == status_filter
            ]

        if company_filter != "All":

            filtered = filtered[
                filtered["company"] == company_filter
            ]

        st.write(
            f"Showing **{len(filtered)}** application(s)"
        )

        display_columns = [
            "id",
            "company",
            "role",
            "location",
            "application_date",
            "status"
        ]

        st.dataframe(
            filtered[display_columns],
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("✏️ Edit Application")

        if not df.empty:

            application_options = {
                f"{row['company']} - {row['role']} (ID: {row['id']})":
                int(row["id"])
                for _, row in df.iterrows()
            }

            selected_label = st.selectbox(
                "Select an application to edit",
                list(application_options.keys())
            )

            selected_id = application_options[selected_label]

            selected_row = df[
                df["id"] == selected_id
            ].iloc[0]

            with st.form("edit_application_form"):

                col1, col2 = st.columns(2)

                with col1:

                    edit_company = st.text_input(
                        "Company",
                        value=selected_row["company"]
                    )

                    edit_role = st.text_input(
                        "Job Role",
                        value=selected_row["role"]
                    )

                    edit_location = st.text_input(
                        "Location",
                        value=selected_row["location"] or ""
                    )

                    edit_job_type = st.selectbox(
                        "Job Type",
                        [
                            "Internship",
                            "Full-time",
                            "Part-time",
                            "Remote",
                            "Contract"
                        ],
                        index=[
                            "Internship",
                            "Full-time",
                            "Part-time",
                            "Remote",
                            "Contract"
                        ].index(
                            selected_row["job_type"]
                            if selected_row["job_type"] in [
                                "Internship",
                                "Full-time",
                                "Part-time",
                                "Remote",
                                "Contract"
                            ]
                            else "Internship"
                        )
                    )

                    edit_salary = st.text_input(
                        "Salary",
                        value=selected_row["salary"] or ""
                    )

                with col2:

                    stored_date = selected_row["application_date"]

                    edit_date = st.date_input(
                        "Application Date",
                        value=stored_date.date()
                        if pd.notna(stored_date)
                        else date.today()
                    )

                    edit_status = st.selectbox(
                        "Status",
                        STATUSES,
                        index=STATUSES.index(
                            selected_row["status"]
                        )
                    )

                    edit_link = st.text_input(
                        "Job URL",
                        value=selected_row["job_link"] or ""
                    )

                    stored_follow_up = selected_row["follow_up_date"]

                    has_follow_up = st.checkbox(
                        "Set follow-up date",
                        value=pd.notna(stored_follow_up)
                    )

                    edit_follow_up = None

                    if has_follow_up:

                        default_follow_up = (
                            stored_follow_up.date()
                            if pd.notna(stored_follow_up)
                            else date.today() + timedelta(days=7)
                        )

                        edit_follow_up = st.date_input(
                            "Follow-up Date",
                            value=default_follow_up
                        )

                edit_notes = st.text_area(
                    "Notes",
                    value=selected_row["notes"] or ""
                )

                save_changes = st.form_submit_button(
                    "Save Changes",
                    use_container_width=True
                )

                if save_changes:

                    if not edit_company.strip() or not edit_role.strip():

                        st.error(
                            "Company and job role are required."
                        )

                    elif (
                        edit_follow_up is not None
                        and edit_follow_up < edit_date
                    ):

                        st.error(
                            "Follow-up date cannot be earlier than application date."
                        )

                    else:

                        edit_application(
                            selected_id,
                            edit_company.strip(),
                            edit_role.strip(),
                            edit_location.strip(),
                            edit_job_type,
                            edit_salary.strip(),
                            edit_date.isoformat(),
                            edit_status,
                            edit_link.strip(),
                            edit_notes.strip(),
                            edit_follow_up.isoformat()
                            if edit_follow_up else None
                        )

                        st.success("Application updated successfully!")
                        st.rerun()

        st.divider()

        st.subheader("🗑️ Delete Application")

        delete_label = st.selectbox(
            "Select application to delete",
            list(application_options.keys()),
            key="delete_application"
        )

        confirm_delete = st.checkbox(
            "I confirm that I want to delete this application."
        )

        if st.button("Delete Application", type="primary"):

            if confirm_delete:

                delete_application(
                    application_options[delete_label]
                )

                st.success("Application deleted successfully!")
                st.rerun()

            else:

                st.warning(
                    "Please confirm before deleting."
                )


# ==================================================
# FOLLOW-UP TRACKER
# ==================================================

elif page == "Follow-ups":

    show_header()

    st.subheader("📅 Follow-up Tracker")

    if df.empty:

        st.info("No applications available.")

    else:

        followups = df[
            df["follow_up_date"].notna()
        ].copy()

        if followups.empty:

            st.info(
                "No follow-up dates scheduled yet. "
                "Add one while creating or editing an application."
            )

        else:

            today = pd.Timestamp(date.today())

            upcoming = followups[
                followups["follow_up_date"] >= today
            ].sort_values("follow_up_date")

            overdue = followups[
                followups["follow_up_date"] < today
            ].sort_values("follow_up_date")

            col1, col2 = st.columns(2)

            col1.metric(
                "Upcoming Follow-ups",
                len(upcoming)
            )

            col2.metric(
                "Overdue Follow-ups",
                len(overdue)
            )

            st.divider()

            st.write("### ⏰ Upcoming Follow-ups")

            if upcoming.empty:

                st.success("No upcoming follow-ups.")

            else:

                st.dataframe(
                    upcoming[
                        [
                            "company",
                            "role",
                            "follow_up_date",
                            "status"
                        ]
                    ],
                    use_container_width=True,
                    hide_index=True
                )

            st.write("### ⚠️ Overdue Follow-ups")

            if overdue.empty:

                st.success("No overdue follow-ups.")

            else:

                st.dataframe(
                    overdue[
                        [
                            "company",
                            "role",
                            "follow_up_date",
                            "status"
                        ]
                    ],
                    use_container_width=True,
                    hide_index=True
                )


# ---------------- FOOTER ----------------

st.sidebar.divider()

st.sidebar.caption(
    "JobTrack | Built with Python, Streamlit & SQLite"
)
