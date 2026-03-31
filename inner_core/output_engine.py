"""
Output Engine - Final User-Facing Layer

Converts structured system data (scores, profile, recommendation) into
a clear, personalized, emotionally intelligent output.

This module generates the final "InnerMap" output that users see,
translating psychological insights into actionable guidance.

Supports optional LLM refinement for natural language polish.
"""

from inner_core.scoring import DimensionScores
from inner_core.profile import UserProfile
from inner_core.rules_engine import Recommendation


# ============================================================================
# THRESHOLDS FOR CONTENT VARIATION
# ============================================================================

SEVERE_DYSREGULATION = -5
MODERATE_DYSREGULATION = 0
HIGH_THRESHOLD = 5


# ============================================================================
# SNAPSHOT GENERATION
# ============================================================================

def generate_snapshot(scores: DimensionScores, profile: UserProfile) -> str:
    """
    Generate the InnerMap Snapshot section.
    
    Creates 3 data-driven insights about current state by combining
    score ranges with profile classifications.
    
    Args:
        scores: DimensionScores with all dimension values
        profile: UserProfile with classification strings
        
    Returns:
        Formatted snapshot section (3 bullet points)
    """
    insights = []
    
    # REGULATION INSIGHT
    RL = scores["RL"]
    if RL < SEVERE_DYSREGULATION:
        reg_insight = "Your system appears highly stimulated and struggles to settle; external support could help significantly."
    elif RL < MODERATE_DYSREGULATION:
        reg_insight = "Your regulation varies depending on circumstances; some environments feel more manageable than others."
    elif RL < HIGH_THRESHOLD:
        reg_insight = "Your system has good capacity to manage most situations; you can generally settle when needed."
    else:
        reg_insight = "Your regulation is strong; you recover well from challenges and maintain stable baseline."
    insights.append(reg_insight)
    
    # ENERGY INSIGHT
    ES = scores["ES"]
    if ES < SEVERE_DYSREGULATION:
        energy_insight = "Your energy tends to be limited, with fatigue as a primary factor affecting what you can do."
    elif ES < MODERATE_DYSREGULATION:
        energy_insight = "Your energy fluctuates; some days are strong, others feel depleted or unpredictable."
    elif ES < HIGH_THRESHOLD:
        energy_insight = "Your energy is reasonably consistent; you have reliable fuel for daily activities."
    else:
        energy_insight = "Your energy is stable and available; you can sustain effort across your day consistently."
    insights.append(energy_insight)
    
    # ATTENTION INSIGHT
    AC = scores["AC"]
    if AC < SEVERE_DYSREGULATION:
        attention_insight = "Your attention is highly scattered; sustained focus is very challenging and may require significant environmental support."
    elif AC < MODERATE_DYSREGULATION:
        attention_insight = "Your attention can focus when conditions are optimal, but consistency is difficult; you may start strong and lose momentum."
    elif AC < HIGH_THRESHOLD:
        attention_insight = "Your ability to focus is reliable; you can maintain attention on tasks you engage with."
    else:
        attention_insight = "Your attention capacity is strong; you sustain focus well and complete tasks consistently."
    insights.append(attention_insight)
    
    return "\n".join([f"• {insight}" for insight in insights])


# ============================================================================
# PATTERN GENERATION
# ============================================================================

def generate_patterns(scores: DimensionScores) -> str:
    """
    Generate meaningful behavioral patterns from dimension combinations.
    
    Combines multiple dimensions to create insightful, specific patterns
    rather than generic descriptions.
    
    Args:
        scores: DimensionScores with all dimension values
        
    Returns:
        Formatted pattern section (3 bullet points)
    """
    patterns = []
    
    RL = scores["RL"]
    ES = scores["ES"]
    AC = scores["AC"]
    EI = scores["EI"]
    SI = scores["SI"]
    ED = scores["ED"]
    
    # PATTERN 1: Emotional Reactivity + Self-Insight
    if EI > 2 and SI < 0:
        pattern1 = "You feel intensely but may struggle to understand or process those emotions; this can lead to reactive responses."
    elif EI > 2 and SI >= 0:
        pattern1 = "You feel deeply and take time to reflect on your emotions; this provides valuable self-knowledge."
    elif EI <= 2 and SI < 0:
        pattern1 = "You protect yourself by stepping back from emotional intensity; understanding your own patterns is difficult."
    else:
        pattern1 = "You have a balanced relationship with your emotions; you feel without being overwhelmed and can reflect on what arises."
    patterns.append(pattern1)
    
    # PATTERN 2: Regulation + Expression Drive
    if RL < 0 and ED > 3:
        pattern2 = "You have a strong drive to create and express, but your system may not yet feel stable enough to fully support it."
    elif RL >= 0 and ED > 3:
        pattern2 = "You have both the internal capacity and the drive to express yourself; creativity flows naturally when you engage it."
    elif RL < 0 and ED <= 3:
        pattern2 = "Right now, your focus is on stabilizing; creative expression may feel low-priority or inaccessible."
    else:
        pattern2 = "You are in an exploratory phase regarding creativity and expression; you're discovering what forms matter to you."
    patterns.append(pattern2)
    
    # PATTERN 3: Attention + Energy Interaction
    if AC < 0 and ES < 0:
        pattern3 = "Both your attention and energy are challenged; completing tasks feels difficult, and you may need external structure or support."
    elif AC < 0 and ES >= 0:
        pattern3 = "Even with reasonable energy, maintaining focus is difficult; attention fragmentation is a primary limiter."
    elif AC >= 0 and ES < 0:
        pattern3 = "You can focus when you apply intention, but limited energy prevents sustained effort over time."
    else:
        pattern3 = "Both your attention and energy support your capacity; you can initiate and sustain effort on priorities."
    patterns.append(pattern3)
    
    return "\n".join([f"• {pattern}" for pattern in patterns])


# ============================================================================
# EXPRESSION PATHWAY GENERATION
# ============================================================================

def generate_expression_pathway(scores: DimensionScores, ED: int) -> str:
    """
    Generate an expression pathway suggestion (conditional on RL >= 0).
    
    Recommends specific forms of creative expression based on user's
    emotional and energy patterns.
    
    Args:
        scores: DimensionScores with all dimension values
        ED: Expression Drive score
        
    Returns:
        Formatted expression pathway suggestion, or empty string if not applicable
    """
    EI = scores["EI"]
    SI = scores["SI"]
    ES = scores["ES"]
    
    # If expression drive is low, no strong pathway suggested
    if ED <= 0:
        return ""
    
    # Match expression modality to emotional and energy profile
    if EI > 2 and SI >= 0:
        # Deep feelings + self-insight → reflective forms
        suggestion = "Writing or journaling may help you process and externalize the depth you feel."
    elif EI > 2 and SI < 0:
        # Intense feelings, unclear self → embodied forms
        suggestion = "Movement-based expression (dance, embodied practices) may help integrate intense emotions into action."
    elif ES > 0:
        # Good energy → active forms
        suggestion = "Artistic creation, music, or active projects may channel your energy into tangible outputs."
    else:
        # Low energy → gentle forms
        suggestion = "Gentle creative practices like journaling or quiet artistic work can honor your capacity while nurturing expression."
    
    return suggestion


# ============================================================================
# NEXT STEP ENHANCEMENT
# ============================================================================

def enhance_next_step(next_step: str, RL: int) -> str:
    """
    Enhance the recommendation's next_step with contextual reasoning.
    
    Adds brief explanation of why this step matters and what it supports.
    
    Args:
        next_step: The actionable next step from recommendation
        RL: Regulation Level score for context selection
        
    Returns:
        Enhanced next step with additional explanation
    """
    # Add contextual reasoning based on regulation level
    if RL < MODERATE_DYSREGULATION:
        context = "This helps your system shift from activation toward a more settled, regulated baseline."
    else:
        context = "This supports both your capacity and your growth in this direction."
    
    return f"{next_step}\n  {context}"


# ============================================================================
# RHYTHM FORMATTING
# ============================================================================

def format_rhythm_section(recommendation: Recommendation) -> str:
    """
    Format the Recommended Rhythm section.
    
    Args:
        recommendation: Recommendation with rhythm and sessions
        
    Returns:
        Formatted rhythm section with sessions (max 3 shown)
    """
    lines = [
        f"• {recommendation['rhythm']}",
        "• Suggested sessions:",
    ]
    
    # Show max 3 sessions with indentation
    sessions = recommendation['sessions'][:3]
    for session in sessions:
        lines.append(f"  * {session}")
    
    return "\n".join(lines)


# ============================================================================
# MAIN OUTPUT GENERATOR
# ============================================================================

def generate_inner_map(
    scores: DimensionScores,
    profile: UserProfile,
    recommendation: Recommendation
) -> str:
    """
    Generate the complete InnerMap output.
    
    This is the final user-facing output that translates all system data
    into a clear, personalized, emotionally intelligent output.
    
    Structure:
    1. 🌿 InnerMap Snapshot - current state insights
    2. 🔁 Recommended Rhythm - frequency and session types
    3. 🧠 Your Pattern - meaningful behavioral patterns
    4. 🎯 Next Step - clear starting action
    5. 🎨 Expression Pathway - creative suggestion (if RL >= 0)
    
    Args:
        scores: DimensionScores from scoring engine
        profile: UserProfile from profile classification
        recommendation: Recommendation from rules engine
        
    Returns:
        Complete formatted InnerMap output as string
    """
    RL = scores["RL"]
    ED = scores["ED"]
    
    sections = []
    
    # SECTION 1: SNAPSHOT
    sections.append("🌿 InnerMap Snapshot")
    sections.append("Your current state shows:")
    sections.append(generate_snapshot(scores, profile))
    sections.append("")
    
    # SECTION 2: RHYTHM
    sections.append("🔁 Recommended Rhythm")
    sections.append(format_rhythm_section(recommendation))
    sections.append("")
    
    # SECTION 3: PATTERNS
    sections.append("🧠 Your Pattern")
    sections.append("You tend to:")
    sections.append(generate_patterns(scores))
    sections.append("")
    
    # SECTION 4: NEXT STEP
    sections.append("🎯 Next Step")
    sections.append(f"• {enhance_next_step(recommendation['next_step'], RL)}")
    sections.append("")
    
    # SECTION 5: EXPRESSION PATHWAY (conditional)
    if RL >= MODERATE_DYSREGULATION:
        expression = generate_expression_pathway(scores, ED)
        if expression:
            sections.append("🎨 Expression Pathway")
            sections.append(f"• {expression}")
    
    return "\n".join(sections)


# ============================================================================
# LLM REFINEMENT (OPTIONAL)
# ============================================================================

def refine_with_llm(raw_output: str) -> str:
    """
    Optionally refine InnerMap output using an LLM for better flow and clarity.
    
    Uses OpenAI API to improve language naturalness while preserving:
    - Exact structure (emoji headers, bullets, sections)
    - All content (no additions or removals)
    - Meaning and tone
    
    This is purely optional and gracefully fails back to raw output.
    
    Args:
        raw_output: The structured InnerMap output as generated
        
    Returns:
        Refined output if LLM succeeds, raw_output if not available/fails
    """
    try:
        import os
        from openai import OpenAI
        
        # Check for API key - fail gracefully if not configured
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            # Silent fallback: no API key configured
            return raw_output
        
        # Initialize client
        client = OpenAI(api_key=api_key)
        
        # Refinement prompt
        refinement_prompt = """Rewrite the following InnerMap output to improve clarity and flow while preserving all structure and meaning.

Requirements:
- Do NOT change the bullet structure (• symbols, indentation, line breaks)
- Do NOT change or move any emoji headers (🌿, 🔁, 🧠, 🎯, 🎨)
- Do NOT remove any sections or content
- Do NOT add new content
- Do NOT add new lines or change line count (only refine existing text)
- Improve language naturalness, clarity, and emotional tone
- Modern, warm, grounded voice

InnerMap Output:
""" + raw_output
        
        # Call OpenAI API with clear constraints
        response = client.chat.completions.create(
            model="gpt-4-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert at refining psychological wellness text. Improve clarity and flow while strictly preserving structure, meaning, and all content."
                },
                {
                    "role": "user",
                    "content": refinement_prompt
                }
            ],
            temperature=0.7,  # Slight variation for natural language
            max_tokens=1500,
        )
        
        # Extract and return refined output
        refined = response.choices[0].message.content.strip()
        
        # Sanity check: ensure emoji headers are still present
        required_emojis = ["🌿", "🔁", "🧠", "🎯"]
        if all(emoji in refined for emoji in required_emojis):
            return refined
        else:
            # LLM response doesn't preserve structure, fallback
            return raw_output
            
    except ImportError:
        # OpenAI library not installed, return raw
        return raw_output
    except Exception as e:
        # Any LLM error (API rate limit, timeout, auth, etc.) → graceful fallback
        # Log error silently in production; users get output either way
        return raw_output
