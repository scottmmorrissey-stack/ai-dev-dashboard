import streamlit as st
import json
import os

# Set up page configuration for mobile layout
st.set_page_config(page_title="AI Dev Dashboard", page_icon="🚀", layout="centered")

# --- DATA STORAGE HELPER ---
DATA_FILE = "project_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# Initialize project notes and new projects
user_data = load_data()

# --- INITIAL PROJECTS LIST ---
# Note: Replace the "slack" placeholders with your actual Slack channel deep links if desired
initial_projects = [
    {
        "name": "Hoodrate",
        "cursor": "https://cursor.com/agents",
        "github": "https://github.com/scottmmorrissey-stack/hoodrate",
        "vercel_dash": "https://vercel.com/scottmmorrissey-stacks-projects?repo=https%3A%2F%2Fgithub.com%2Fscottmmorrissey-stack%2Fhoodrate",
        "vercel_test": "https://hoodrate.vercel.app/",
        "gcp": "https://console.firebase.google.com/project/gmp-demo-project-874516560/overview",
        "slack": "slack://open" 
    },
    {
        "name": "Wellness Wizard",
        "cursor": "https://cursor.com/agents",
        "github": "https://github.com/scottmmorrissey-stack/Wellness-Wizard",
        "vercel_dash": "https://vercel.com/scottmmorrissey-stacks-projects/wellness-wizard",
        "vercel_test": "https://wellness-wizard-azure.vercel.app/",
        "gcp": "https://console.firebase.google.com/",
        "slack": "slack://open"
    },
    {
        "name": "Vagus Visualization",
        "cursor": "https://cursor.com/agents",
        "github": "https://github.com/scottmmorrissey-stack/vagusvisualization",
        "vercel_dash": "https://vercel.com/scottmmorrissey-stacks-projects/vagusvisualization",
        "vercel_test": "https://vagusvisualization.vercel.app/",
        "gcp": "https://console.firebase.google.com/",
        "slack": "slack://open"
    },
    {
        "name": "Quick Shot",
        "cursor": "https://cursor.com/agents",
        "github": "",
        "vercel_dash": "",
        "vercel_test": "",
        "gcp": "https://console.firebase.google.com/",
        "slack": "slack://open"
    },
    {
        "name": "GP Companion",
        "cursor": "https://cursor.com/agents",
        "github": "https://github.com/scottmmorrissey-stack/gpcompanion",
        "vercel_dash": "https://vercel.com/scottmmorrissey-stacks-projects/gpcompanion",
        "vercel_test": "https://gpcompanion.vercel.app/",
        "gcp": "https://console.firebase.google.com/",
        "slack": "slack://open"
    }
]

# Combine initial projects with any custom added projects from the sidebar
all_projects = initial_projects.copy()
if "custom_projects" in user_data:
    all_projects.extend(user_data["custom_projects"])

# --- APP HEADER ---
st.title("📱 AI Cloud Dev Hub")
st.write("Manage, test, and track your AI projects from your phone.")
st.markdown("---")

# --- SIDEBAR: ADD / UPDATE PROJECTS ---
st.sidebar.header("➕ Add / Update Project")
with st.sidebar.form("new_project_form", clear_on_submit=True):
    new_name = st.text_input("Project Name")
    new_cursor = st.text_input("Cursor Link", value="https://cursor.com/agents")
    new_github = st.text_input("GitHub Repo Link")
    new_vercel_dash = st.text_input("Vercel Dashboard Link")
    new_vercel_test = st.text_input("Vercel Test Link")
    new_gcp = st.text_input("Google Cloud / Firebase Link", value="https://console.firebase.google.com/")
    new_slack = st.text_input("Slack Channel Deep Link (slack://...)", value="slack://open")
    
    submit_btn = st.form_submit_button("Save Project")
    
    if submit_btn and new_name:
        if "custom_projects" not in user_data:
            user_data["custom_projects"] = []
        
        user_data["custom_projects"].append({
            "name": new_name,
            "cursor": new_cursor,
            "github": new_github,
            "vercel_dash": new_vercel_dash,
            "vercel_test": new_vercel_test,
            "gcp": new_gcp,
            "slack": new_slack
        })
        save_data(user_data)
        st.sidebar.success(f"Added {new_name}!")
        st.rerun()

# --- MAIN INTERFACE: PROJECT TABS ---
project_names = [p["name"] for p in all_projects]
selected_project_name = st.selectbox("Select Project to View:", project_names)

# Find the active project data
proj = next(item for item in all_projects if item["name"] == selected_project_name)

st.subheader(f"🏗️ {proj['name']}")

# Quick Action Links
col1, col2 = st.columns(2)
with col1:
    if proj["github"]:
        st.link_button("🐙 GitHub Repo", proj["github"], use_container_width=True)
    else:
        st.button("🐙 GitHub (Not Started)", disabled=True, use_container_width=True)
        
    st.link_button("🤖 Cursor Agents", proj["cursor"], use_container_width=True)

with col2:
    if proj["vercel_dash"]:
        st.link_button("📐 Vercel Dash", proj["vercel_dash"], use_container_width=True)
    else:
        st.button("📐 Vercel (Not Started)", disabled=True, use_container_width=True)
        
    st.link_button("🔥 Google Cloud/Firebase", proj["gcp"], use_container_width=True)

# Notifications & Live Test Row
st.markdown("### 🧪 Testing & Chat")
col_test, col_slack = st.columns(2)
with col_test:
    if proj["vercel_test"]:
        st.link_button("🌍 Open Test App", proj["vercel_test"], type="primary", use_container_width=True)
    else:
        st.button("🌍 No Test App Yet", disabled=True, use_container_width=True)
with col_slack:
    st.link_button("💬 Open Slack Channel", proj["slack"], use_container_width=True)

# Text entry for next steps
st.markdown("### 📝 Next Steps & To-Do")
notes_key = f"note_{proj['name']}"
current_note = user_data.get(notes_key, "")

updated_note = st.text_area("What are the next moves for this project?", value=current_note, height=120)

if st.button("💾 Save Next Steps", use_container_width=True):
    user_data[notes_key] = updated_note
    save_data(user_data)
    st.success("Progress saved successfully!")