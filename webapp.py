import streamlit as st
from power_apps_agent.engine import PowerAppsAIEngine

# Page configuration
st.set_page_config(
    page_title="Power Apps AI Agent",
    page_icon="⚡",
    layout="wide"
)

# Initialize Engine
@st.cache_resource
def get_engine():
    try:
        return PowerAppsAIEngine()
    except Exception as e:
        st.error(f"Error initializing AI Engine: {e}")
        return None

engine = get_engine()

# Title and Description
st.title("⚡ Power Apps Day-to-Day AI Assistant")
st.markdown("""
This AI agent helps you with daily Power Apps tasks like generating formulas, 
troubleshooting errors, and providing best practices.
""")

# Sidebar for navigation
st.sidebar.title("Navigation")
app_mode = st.sidebar.selectbox("Choose a Task", 
    ["Formula Generation", "Formula Explanation", "Error Troubleshooting", "Best Practices"])

if engine:
    if app_mode == "Formula Generation":
        st.header("📝 Generate Power Fx Formula")
        task = st.text_area("Describe what you want the formula to do:", 
                            placeholder="e.g., Filter a gallery named 'Orders' where the status is 'Shipped'")
        if st.button("Generate Formula"):
            if task:
                with st.spinner("Generating..."):
                    result = engine.generate_formula(task)
                    st.success("Generated Result:")
                    st.markdown(result)
            else:
                st.warning("Please enter a task description.")

    elif app_mode == "Formula Explanation":
        st.header("🔍 Explain Power Fx Formula")
        formula = st.text_area("Paste your Power Fx formula here:", 
                               placeholder="Lookup(Accounts, AccountID = ThisItem.AccountID).AccountName")
        if st.button("Explain Formula"):
            if formula:
                with st.spinner("Analyzing..."):
                    result = engine.explain_formula(formula)
                    st.info("Explanation:")
                    st.markdown(result)
            else:
                st.warning("Please enter a formula.")

    elif app_mode == "Error Troubleshooting":
        st.header("🛠️ Troubleshoot Power Apps Error")
        error = st.text_area("Paste the error message or describe the issue:", 
                             placeholder="The requested resource was not found")
        if st.button("Get Help"):
            if error:
                with st.spinner("Troubleshooting..."):
                    result = engine.troubleshoot_error(error)
                    st.error("Suggested Fix:")
                    st.markdown(result)
            else:
                st.warning("Please enter an error message.")

    elif app_mode == "Best Practices":
        st.header("💡 Best Practices Advice")
        scenario = st.text_area("Describe the scenario you need advice on:", 
                                placeholder="How to make my app responsive for mobile and tablet?")
        if st.button("Get Advice"):
            if scenario:
                with st.spinner("Fetching advice..."):
                    result = engine.get_advice(scenario)
                    st.markdown(result)
            else:
                st.warning("Please enter a scenario.")
else:
    st.error("API Key missing or invalid. Please check your .env file.")

# Footer
st.sidebar.markdown("---")
st.sidebar.write("Developed for Power Apps Developers")
