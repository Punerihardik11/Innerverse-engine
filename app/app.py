import sys
import os
import datetime
import time
import streamlit as st
from streamlit.components.v1 import html

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import streamlit as st
from inner_core.engine import run_engine
from typing import Any

# Inject custom CSS for premium green-based design system
def inject_custom_css():
    custom_css = """
    <style>
        /* Base dark theme */
        body {
            background-color: #121212;
            color: #E4E4E4;
        }

        /* Green accent buttons */
        .stButton > button {
            background-color: #1DB954;
            color: white;
            border-radius: 8px;
            border: none;
            font-weight: bold;
        }
        .stButton > button:hover {
            background-color: #14532D;
            color: white;
        }

        /* Section headers with green highlights */
        .stMarkdown h2 {
            color: #1DB954;
            border-bottom: 2px solid #14532D;
            padding-bottom: 4px;
        }

        /* Cards with subtle green borders */
        .stMarkdown div {
            border: 1px solid #14532D;
            border-radius: 8px;
            padding: 10px;
            margin-bottom: 10px;
            background: linear-gradient(135deg, #121212, #14532D);
        }

        /* Highlighted text */
        .highlight {
            color: #1DB954;
            font-weight: bold;
        }

        /* Rounded containers */
        .stMarkdown p {
            border-radius: 8px;
            padding: 8px;
            background-color: rgba(20, 83, 45, 0.1);
        }
    </style>
    """
    html(custom_css)

# Call the function to inject CSS
inject_custom_css()

# Apply a custom premium UI theme using CSS injection
def apply_custom_theme():
    """
    Apply a custom premium UI theme using CSS injection.
    """
    st.markdown(
        """
        <style>
            /* Global app background */
            .stApp {
                background-color: #0B0F1A;
                color: #E5E7EB;
            }

            /* Headings */
            h1, h2, h3 {
                color: #22C55E;
            }

            /* Buttons */
            .stButton > button {
                background-color: #14532D;
                color: white;
                border-radius: 10px;
                border: none;
                font-weight: bold;
                transition: background-color 0.3s, color 0.3s;
            }
            .stButton > button:hover {
                background-color: #1DB954;
                color: black;
            }

            /* Sliders */
            .stSlider > div > div > div {
                background-color: #22C55E;
            }
        </style>
        """,
        unsafe_allow_html=True
    )

# Call the function to apply the custom theme
apply_custom_theme()

def render_title_and_description() -> None:
    """
    Renders the title and description of the application.
    """
    st.title("🧠 Innerverse Engine")
    st.subheader("Your Guided Journey to Transformation")
    st.write(
        "Welcome to the Innerverse Engine! Let's explore your current state and uncover a personalized path forward."
    )

def input_step() -> None:
    """
    Render the input step where users provide their stress, energy, and clarity levels.
    """
    st.header("Step 1: Input Your Current State")
    st.write("Use the sliders below to rate your current state.")

    with st.form("input_form"):
        stress = st.slider("Stress Level", 1, 10, 5, help="Rate your current stress level (1 = very low, 10 = very high)")
        energy = st.slider("Energy Level", 1, 10, 5, help="Rate your current energy level (1 = very low, 10 = very high)")
        clarity = st.slider("Clarity Level", 1, 10, 5, help="Rate your current mental clarity (1 = very low, 10 = very high)")

        if st.form_submit_button("Start My Journey"):
            st.session_state.stress = stress
            st.session_state.energy = energy
            st.session_state.clarity = clarity
            st.session_state.step = "analysis"
            st.rerun()

def analysis_step() -> None:
    """
    Render the analysis step where emotional insights are displayed.
    """
    st.header("Step 2: Emotional Insights")
    st.write("Analyzing your inputs...")

    try:
        with st.spinner("Processing your data..."):
            result = run_engine(st.session_state.stress, st.session_state.energy, st.session_state.clarity)
            st.session_state.result = result

        st.info(result["user_type"])

        if st.button("Continue"):
            st.session_state.step = "recommendation"
            st.rerun()
    except Exception as e:
        st.error("An error occurred during analysis. Please try again.")

def recommendation_step() -> None:
    """
    Render the recommendation step where the user sees their stage and next steps.
    """
    st.header("Step 3: Your Personalized Recommendation")
    result = st.session_state.result

    st.warning(result["stage"])
    st.success(result["recommendation"])

    if st.button("View Session Plan"):
        st.session_state.step = "action"
        st.rerun()

def action_step() -> None:
    """
    Render the action step where detailed session guidance is provided.
    """
    st.header("Step 4: Your Session Plan")
    st.write("Here’s your detailed session plan to move forward:")

    result = st.session_state.result

    # Why this session?
    st.subheader("Why this session?")

    # Generate dynamic explanation based on inputs
    explanation = []
    if st.session_state.stress > 6:
        explanation.append("Your high stress levels indicate nervous system overload, which can benefit from calming practices.")
    if st.session_state.energy < 4:
        explanation.append("Your low energy suggests fatigue and the need for activation to restore vitality.")
    if st.session_state.clarity < 4:
        explanation.append("Your low clarity points to mental confusion, so grounding and focus are essential.")

    # Combine signals into a cohesive explanation
    if explanation:
        st.write(" ".join(explanation))
    else:
        st.write("Your balanced state suggests a session to maintain and enhance your well-being.")

    # Expected Outcome
    st.subheader("Expected Outcome")
    st.write(
        "After completing this session, you can expect to feel more relaxed, focused, and energized."
    )

    # Steps
    st.subheader("Steps")
    st.markdown(
        "1. Find a quiet and comfortable space.\n"
        "2. Start with 5 minutes of deep breathing exercises.\n"
        "3. Follow the guided mindfulness practice for 10 minutes.\n"
        "4. Reflect on your thoughts and emotions for 5 minutes."
    )

    # Start Session Button with Guided Experience
    if st.button("Start Session"):
        session_flow = [
            "Find a comfortable position and close your eyes.",
            "Take a deep breath in...",
            "Hold your breath for 4 seconds...",
            "Now slowly release your breath...",
            "Breathe in deeply again...",
            "Hold it...",
            "And release...",
            "Focus on the rhythm of your breathing.",
            "Feel your body relax with each breath.",
            "When you're ready, slowly open your eyes."
        ]

        placeholder = st.empty()
        for step in session_flow:
            placeholder.write(step)
            time.sleep(3)  # Pause for 3 seconds between steps
        placeholder.write("Session complete. Take a moment to reflect on how you feel.")

        # Save session to history
        if "history" not in st.session_state:
            st.session_state.history = []

        st.session_state.history.append({
            "stress": st.session_state.stress,
            "energy": st.session_state.energy,
            "clarity": st.session_state.clarity,
            "session": result["recommendation"],
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

    # Reflection Section
    st.subheader("Reflection")
    reflection = st.text_area(
        "How do you feel after completing the session?",
        placeholder="Write your thoughts here..."
    )

    if reflection:
        # Analyze reflection for keywords
        feedback = ""
        if any(word in reflection.lower() for word in ["calm", "relaxed", "peaceful"]):
            feedback = "It’s wonderful to hear that you’re feeling calm and relaxed. Keep nurturing this state of mind!"
        elif any(word in reflection.lower() for word in ["stressed", "anxious", "overwhelmed"]):
            feedback = "It seems like there’s still some tension. Consider revisiting the session or trying another calming practice."
        else:
            feedback = "Thank you for sharing your thoughts. Every step you take is progress!"

        st.write(feedback)

    # Display History
    st.subheader("🌟 Your Journey So Far")
    if "history" in st.session_state and st.session_state.history:
        history = st.session_state.history[-3:]
        for i, entry in enumerate(reversed(history), start=1):
            st.markdown(
                f"**Session {len(st.session_state.history) - i + 1}:**\n"
                f"- **Stress:** {entry['stress']}\n"
                f"- **Energy:** {entry['energy']}\n"
                f"- **Clarity:** {entry['clarity']}\n"
                f"- **Recommended Session:** {entry['session']}\n"
                f"- **Date:** {entry['timestamp']}\n"
            )
            st.write("---")

        # Optional: Show trend
        if len(st.session_state.history) > 1:
            stress_trend = [h["stress"] for h in st.session_state.history]
            if stress_trend[-1] < stress_trend[0]:
                st.success("🌈 You're improving! Your stress levels are decreasing over time. Keep it up!")
            elif stress_trend[-1] > stress_trend[0]:
                st.warning("⚠️ Stay consistent. Your stress levels have increased recently. Consider more calming sessions.")
    else:
        st.write("No history yet. Start your journey today!")

    if st.button("Back"):
        st.session_state.step = "recommendation"
        st.rerun()

def main() -> None:
    """
    Main function to render the Streamlit UI for the Innerverse Engine.
    """
    if "step" not in st.session_state:
        st.session_state.step = "input"

    render_title_and_description()

    if st.session_state.step == "input":
        input_step()
    elif st.session_state.step == "analysis":
        analysis_step()
    elif st.session_state.step == "recommendation":
        recommendation_step()
    elif st.session_state.step == "action":
        action_step()

if __name__ == "__main__":
    main()