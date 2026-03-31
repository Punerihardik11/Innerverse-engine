"""
Innerverse Engine - Step-Based Guided Assessment UI

A professional, guided Streamlit interface for the InnerMap assessment.
Leads users through one section at a time, creating a calm journey of self-discovery.
"""

import sys
import os
import time
import streamlit as st

# Add parent directory to path for imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from inner_core.engine import run_engine, InnerMapEngineError
from inner_core.questions import get_all_questions, ANSWER_TYPES


# ============================================================================
# TYPEWRITER EFFECT ENGINE
# ============================================================================

def typewriter(text, speed=0.02, container=None):
    """
    Progressive text rendering with typewriter effect.
    Creates perception of intelligent generation.
    """
    if container is None:
        container = st.empty()
    
    typed = ""
    for char in text:
        typed += char
        container.markdown(typed)
        time.sleep(speed)
    
    return container


# ============================================================================
# PAGE CONFIG & STYLING
# ============================================================================

st.set_page_config(
    page_title="Innerverse Engine - Guided Assessment",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# High-contrast dark theme for readability
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0f172a;
    }
    
    h1, h2, h3, h4, h5, h6 {
        color: #ffffff !important;
    }
    
    p, span, label, .stCaption {
        color: #e5e7eb !important;
    }
    
    div[data-testid="stRadio"] label {
        font-size: 16px !important;
        color: #ffffff !important;
        opacity: 1 !important;
    }
    
    .stButton > button {
        color: white !important;
        background-color: #065f46 !important;
        border-radius: 8px !important;
        height: 48px !important;
        font-size: 16px !important;
    }
    
    .stButton > button:hover {
        background-color: #047857 !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================================
# SESSION STATE INITIALIZATION
# ============================================================================

# Page control: "questions", "generating", or "result"
if "page" not in st.session_state:
    st.session_state.page = "questions"

# Step control (within questions page)
if "step" not in st.session_state:
    st.session_state.step = 0

# Answers storage
if "answers" not in st.session_state:
    st.session_state.answers = {}

# Result output (computed during generating state)
if "result_output" not in st.session_state:
    st.session_state.result_output = None


# ============================================================================
# GET CURRENT PAGE (LOCAL VARIABLE FOR STRICT ISOLATION)
# ============================================================================
# This ensures we use the same page value throughout the script
# and prevents any code from executing outside page conditions
page = st.session_state.page


# ============================================================================
# ROOT CONTAINER - Physical screen replacement
# ============================================================================
# This container is cleared when transitioning between pages
# Ensures old UI is completely removed (no overlap possible)
root = st.empty()


# ============================================================================
# LOAD QUESTIONS
# ============================================================================

questions_data = get_all_questions()
sections = list(questions_data.items())
total_steps = len(sections)

# Count total questions
TOTAL_QUESTIONS = sum(len(questions) for _, questions in sections)


# ============================================================================
# MAIN APP CONTROL - PAGE-BASED ROUTING (STRICTLY ISOLATED)
# ============================================================================
# CRITICAL: All rendering code is STRICTLY gated by page conditions
# No code outside these blocks will execute
# Each st.rerun() completely re-executes the script
# The `page` variable determines which block runs

# DEBUG: Uncomment to verify page isolation
# st.write(f"DEBUG: Current page = {page}")


if page == "questions":
    with root.container():
        # ===== QUESTIONS PAGE (ONLY) =====
        # Intro screen (step 0)
        if st.session_state.step == 0:
            col1, col2, col3 = st.columns([0.5, 2, 0.5])
            
            with col2:
                st.title("🧠 Innerverse Engine")
                st.subheader("Your Guided Journey to Self-Discovery")
                
                st.write(
                    "This assessment will help you understand your current state across "
                    "six key dimensions of wellbeing. We'll guide you through five sections, "
                    "one at a time. There are no right or wrong answers—just honest reflections "
                    "about how you experience your life right now."
                )
                
                st.markdown("")
                
                # Premium "Before you begin" card with inline styles
                st.markdown(
                    '<div style="background: linear-gradient(135deg, rgba(15, 23, 42, 0.7) 0%, rgba(20, 35, 60, 0.8) 100%); border: 1.5px solid rgba(16, 185, 129, 0.4); border-radius: 16px; padding: 32px; margin: 24px 0; backdrop-filter: blur(12px); transition: all 0.3s ease; box-shadow: 0 0 30px rgba(16, 185, 129, 0.1), inset 0 1px 0 rgba(255, 255, 255, 0.05);"><div style="font-size: 22px; font-weight: 700; color: #10b981; margin-bottom: 28px; letter-spacing: 0.4px;">🌿 Before you begin</div><div style="margin-bottom: 24px;"><div style="color: #34d399; font-weight: 700; font-size: 14px; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 8px; opacity: 0.95;">Purpose</div><div style="color: #d1d5db; font-size: 14px; line-height: 1.7; opacity: 0.9;">This assessment helps you understand your current internal state across energy, focus, emotions, and expression. It\'s designed to give you clarity about where you are right now.</div></div><div style="margin-bottom: 24px;"><div style="color: #34d399; font-weight: 700; font-size: 14px; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 8px; opacity: 0.95;">Clarity</div><div style="color: #d1d5db; font-size: 14px; line-height: 1.7; opacity: 0.9;">There are no right or wrong answers — just honest reflections based on your current experience.</div></div><div style="margin-bottom: 24px;"><div style="color: #34d399; font-weight: 700; font-size: 14px; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 8px; opacity: 0.95;">How to answer</div><div style="color: #d1d5db; font-size: 14px; line-height: 1.7; opacity: 0.9;">Respond based on how you\'ve been feeling recently, not what you think is "correct". Your honest perspective is what matters.</div></div><div><div style="color: #34d399; font-weight: 700; font-size: 14px; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 8px; opacity: 0.95;">Your result</div><div style="color: #d1d5db; font-size: 14px; line-height: 1.7; opacity: 0.9;">You\'ll receive a personalized InnerMap to guide your next steps with clarity and insight.</div></div></div>',
                    unsafe_allow_html=True
                )
                
                st.markdown("")
                
                if st.button("Begin Assessment ➡", use_container_width=True):
                    st.session_state.step = 1
                    st.rerun()
            
            # Footer
            st.markdown("---")
            st.caption(
                "🌿 Innerverse Engine | Your personal pathway to self-discovery | "
                "Privacy-first • No data stored • No tracking"
            )
        
        # Assessment sections (steps 1-5)
        elif 1 <= st.session_state.step <= total_steps:
            # Micro-interaction: reflection prompt & small delay
            st.markdown(" ")
            st.caption("✨ Take a moment to reflect...")
            time.sleep(0.15)
            
            # Progress bar
            progress = st.session_state.step / total_steps
            st.progress(progress)
            
            # Step counter
            st.caption(f"Section {st.session_state.step} of {total_steps}")
            
            # Get current section
            section_name, questions_list = sections[st.session_state.step - 1]
            
            # Center content
            col1, col2, col3 = st.columns([0.5, 2, 0.5])
            
            with col2:
                # Section title
                st.markdown(f"# {section_name}")
                st.write("Answer honestly – there are no right or wrong answers.")
                
                st.markdown(" ")
                
                # Render questions using radio buttons
                for question in questions_list:
                    question_id = question["id"]
                    question_text = question["question"]
                    options = question["options"]
                    
                    # Retrieve previous answer if exists
                    previous_answer = st.session_state.answers.get(question_id)
                    initial_index = None
                    if previous_answer:
                        try:
                            initial_index = options.index(previous_answer)
                        except (ValueError, AttributeError):
                            initial_index = None
                    
                    st.markdown(f"### {question_text}")
                    
                    selected = st.radio(
                        label=f"{question_id}-hidden",
                        options=options,
                        index=initial_index,
                        key=f"radio_{question_id}",
                        label_visibility="collapsed"
                    )
                    
                    # Store answer
                    if selected:
                        st.session_state.answers[question_id] = selected
                    
                    st.markdown("---")
                
                st.markdown("")  # Spacing
                
                # Check if all questions in current section are answered
                all_answered = all(
                    q["id"] in st.session_state.answers and st.session_state.answers[q["id"]]
                    for q in questions_list
                )
                
                # Show helpful guidance if not all questions answered
                if not all_answered:
                    st.caption("👉 Select an option for each question to continue")
                    st.markdown(" ")
                
                # Navigation buttons
                col_left, col_right = st.columns(2)
                
                with col_left:
                    if st.session_state.step > 1:
                        if st.button("⬅ Back", use_container_width=True):
                            st.session_state.step -= 1
                            st.rerun()
                
                with col_right:
                    if st.session_state.step < total_steps:
                        if st.button("Next ➡", use_container_width=True, disabled=not all_answered):
                            # Transition feedback
                            with st.spinner("Processing your response..."):
                                time.sleep(0.3)
                            st.session_state.step += 1
                            st.rerun()
                    else:
                        # Last section - show submit button
                        if st.button("✨ Generate InnerMap", use_container_width=True, disabled=not all_answered):
                            if not all_answered:
                                st.warning("Please answer all questions in this section.")
                            elif len(st.session_state.answers) < TOTAL_QUESTIONS:
                                st.warning(f"Please complete all {TOTAL_QUESTIONS} questions.")
                            else:
                                # Transition to generating page
                                root.empty()  # Clear old UI before transition
                                st.session_state.page = "generating"
                                st.rerun()


elif page == "generating":
    with root.container():
        # ===== GENERATING PAGE (ONLY) =====
        # Display beautiful loading screen
        st.markdown(
            """
            <style>
            .center-box {
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                height: 70vh;
                text-align: center;
            }
            
            .gen-title {
                font-size: 42px;
                font-weight: 700;
                color: #ffffff;
                margin-bottom: 30px;
                letter-spacing: 0.5px;
            }
            
            .dots::after {
                content: '';
                animation: dots 1.5s steps(4, end) infinite;
            }
            
            @keyframes dots {
                0% { content: ''; }
                25% { content: '.'; }
                50% { content: '..'; }
                75% { content: '...'; }
                100% { content: ''; }
            }
            
            .pulse-circle {
                width: 80px;
                height: 80px;
                border-radius: 50%;
                background: linear-gradient(135deg, #10b981, #059669);
                margin: 30px auto;
                animation: pulse-anim 2s infinite;
            }
            
            @keyframes pulse-anim {
                0% { transform: scale(0.8); opacity: 0.6; box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7); }
                50% { transform: scale(1.1); opacity: 0.3; box-shadow: 0 0 0 20px rgba(16, 185, 129, 0); }
                100% { transform: scale(0.8); opacity: 0.6; box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }
            }
            
            .status-text {
                font-size: 16px;
                color: #e5e7eb;
                margin-top: 20px;
                letter-spacing: 1px;
            }
            </style>
            
            <div class="center-box">
                <div class="gen-title">🌿 Generating Your InnerMap</div>
                <div class="pulse-circle"></div>
                <div class="status-text">Analyzing your responses<span class="dots">.</span></div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Compute results from engine
        try:
            # Convert string answers back to enum members
            answers_to_send = {}
            for q_id, answer_value in st.session_state.answers.items():
                if q_id in ANSWER_TYPES:
                    enum_class = ANSWER_TYPES[q_id]
                    # Find the enum member with matching value
                    for member in enum_class:
                        if member.value == answer_value:
                            answers_to_send[q_id] = member
                            break
            
            # Run engine
            output = run_engine(answers_to_send, use_llm=False)
            st.session_state.result_output = output
            
        except InnerMapEngineError as e:
            st.error(f"❌ Assessment Error: {str(e)}")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
        
        # Wait to show the generating screen (makes it feel intentional)
        time.sleep(6)
        
        # Transition to result page
        root.empty()  # Clear old UI before transition
        st.session_state.page = "result"
        st.rerun()


elif page == "result":
    with root.container():
        # ===== RESULT PAGE (ONLY) =====
        col1, col2, col3 = st.columns([0.5, 2, 0.5])
        
        with col2:
            st.title("🌿 Your InnerMap")
            st.markdown(" ")
            
            # Premium guidance message with fade-in animation
            st.markdown(
                """
                <style>
                @keyframes fadeInDown {
                    0% {
                        opacity: 0;
                        transform: translateY(-8px);
                    }
                    100% {
                        opacity: 1;
                        transform: translateY(0);
                    }
                }
                
                .guidance-box {
                    background: linear-gradient(135deg, rgba(16, 185, 129, 0.08) 0%, rgba(59, 130, 246, 0.08) 100%);
                    border: 1px solid rgba(16, 185, 129, 0.25);
                    border-radius: 12px;
                    padding: 16px 18px;
                    margin-bottom: 24px;
                    animation: fadeInDown 0.6s ease-out;
                    backdrop-filter: blur(8px);
                }
                
                .guidance-text {
                    color: #e5e7eb;
                    font-size: 15px;
                    line-height: 1.6;
                    font-weight: 500;
                    letter-spacing: 0.3px;
                }
                
                .guidance-icon {
                    margin-right: 8px;
                }
                </style>
                
                <div class="guidance-box">
                    <div class="guidance-text">
                        <span class="guidance-icon">✨</span>
                        Your personalized InnerMap is ready below. Take your time to explore your dimensions of wellbeing and discover your unique pathway to growth.
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            st.markdown("---")
            
            # Progressive section reveal - split output into logical chunks
            if st.session_state.result_output:
                sections_list = st.session_state.result_output.split("\n\n")
                
                result_container = st.container()
                
                for i, section in enumerate(sections_list):
                    if section.strip():
                        # Typewriter effect for each section
                        with result_container:
                            typewriter(section, speed=0.015)
                            
                        # Breathing room between sections
                        with result_container:
                            st.markdown(" ")
                        
                        # Subtle pause between sections for thoughtful reveal
                        if i < len(sections_list) - 1:
                            time.sleep(0.3)
            
            st.markdown("---")
            st.markdown(" ")
            
            # Action buttons
            col_left, col_right = st.columns(2)
            
            with col_left:
                if st.button("🔄 Start Again", use_container_width=True):
                    # Reset to questions page
                    root.empty()  # Clear old UI before transition
                    st.session_state.page = "questions"
                    st.session_state.step = 0
                    st.session_state.answers = {}
                    st.session_state.result_output = None
                    st.rerun()
            
            with col_right:
                st.button("💾 Save Results", use_container_width=True)
                st.caption("(Coming soon)")
