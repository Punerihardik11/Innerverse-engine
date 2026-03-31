# InnerMap Engine – System Specification

**Version:** 1.0  
**Date:** March 31, 2026  
**Status:** Active Development

---

## 1. SYSTEM PURPOSE

The InnerMap Engine is a **structured decision engine** that converts internal user state into actionable guidance.

### What It Is
- A data-driven assessment system powered by 25 structured questions
- A multi-dimensional scoring and classification system
- A rule-based recommendation engine for sessions and practices
- A framework for generating personalized, next-step guidance

### What It Is NOT
- A personality test
- A therapeutic diagnosis system
- A mental health assessment
- A mood tracking application
- A chatbot

### Core Value Proposition
Transform **internal clarity** into **external action** through systematized analysis and recommendations.

---

## 2. CORE DIMENSIONS (THE SYSTEM BRAIN)

The system evaluates user state across **6 core dimensions**. Each dimension measures a distinct aspect of internal regulation and capacity.

### Dimension 1: RL — Regulation Level

**What it measures:**  
The degree to which the nervous system is balanced and responsive. Captures physiological and emotional steadiness.

**Low Score (RL < -5):**
- Nervous system overactive / dysregulated
- Difficulty calming down voluntarily
- Body feels overwhelmed or reactive
- High stress responses

**High Score (RL > 0):**
- Nervous system balanced and available
- Able to self-regulate when needed
- Calm baseline with appropriate responsiveness
- Resilient to stress

---

### Dimension 2: ES — Energy Stability

**What it measures:**  
The consistency and reliability of physical and mental energy throughout the day.

**Low Score (ES < -5):**
- Chronic fatigue or low baseline energy
- Unpredictable energy crashes
- Difficulty sustaining activities
- Sleep quality issues

**High Score (ES > 0):**
- Consistent energy levels
- Reliable capacity throughout the day
- Good sleep quality and rhythm
- Sustainable engagement with activities

---

### Dimension 3: AC — Attention Control

**What it measures:**  
The capacity to sustain focus and follow through on intentions.

**Low Score (AC < -5):**
- Highly scattered, easily distracted
- Difficulty starting or finishing tasks
- Fragmented attention across multiple things
- Impulse to jump between activities

**High Score (AC > 0):**
- Sustained focus on single activities
- Ability to complete intentions
- Structured approach to work
- Minimal distraction or scattered thinking

---

### Dimension 4: EI — Emotional Intensity

**What it measures:**  
The magnitude and volatility of emotional experiences.

**Low Score (EI < -5):**
- Emotional experiences feel muted or distant
- Difficulty accessing emotional responses
- Avoidance of emotional awareness
- Flatness or numbness

**High Score (EI > 0):**
- Vibrant, present emotional experiences
- Quick to feel and express emotions
- Emotional sensitivity and awareness
- Rich emotional life

---

### Dimension 5: SI — Self-Insight

**What it measures:**  
The clarity with which a person understands their own patterns, triggers, and internal states.

**Low Score (SI < -5):**
- Confusion about internal states
- Difficulty identifying patterns
- Reactive rather than reflective
- Limited self-awareness

**High Score (SI > 0):**
- Clear understanding of personal patterns
- Awareness of emotional and physical triggers
- Ability to observe one's own reactions
- Reflective orientation to experience

---

### Dimension 6: ED — Expression Drive

**What it measures:**  
The desire and capacity to create, communicate, and bring internal ideas / impulses into external form.

**Low Score (ED < -5):**
- No urge to create or express
- Blocked creative impulse
- Withdrawn from self-expression
- Passive orientation to life

**High Score (ED > 0):**
- Strong urge to create, build, express
- Active engagement with bringing ideas to life
- Comfort with visibility and expression
- Creative or communicative orientation

---

## 3. SCORING SYSTEM OVERVIEW

Each answer contributes weighted values to one or more dimensions based on predefined mappings.

### Question → Dimension Mapping

Each of the 25 questions contributes to one or more core dimensions:

| Dimension | Questions | Count |
|-----------|-----------|-------|
| RL | Q1–Q5 | 5 |
| ES | Q6–Q10 | 5 |
| AC | Q11–Q15 | 5 |
| EI | Q16, Q18–Q19 | 3 |
| SI | Q17, Q20 | 2 |
| ED | Q21–Q25 | 5 |

### Scoring Range

- **Range:** Approximately -10 to +10 per dimension
- **Negative scores (-10 to 0):** Indicate instability, challenge, or low capacity in that dimension
- **Positive scores (0 to +10):** Indicate stability, strength, or high capacity in that dimension
- **Aggregation:** Answers are converted to numeric values (e.g., lowest score = -3, highest = +3) and summed per dimension

### Score Interpretation

- **-10 to -5:** Significant challenge; immediate intervention needed
- **-5 to 0:** Fluctuating; unstable pattern
- **0 to +5:** Stable; adequate capacity
- **+5 to +10:** Strong; high capacity

---

## 4. PROFILE CLASSIFICATION LOGIC

User profiles are determined by scoring thresholds across dimensions. Profiles guide subsequent recommendations.

### 🔴 Regulation Profiles (Based on RL)

#### Overstimulated / Dysregulated
- **Condition:** RL < -5
- **Meaning:** Nervous system is activated, reactive, and difficult to settle
- **Recommendations:** Prioritize calming interventions, reduce sensory input, focus on somatic grounding
- **Pace:** Slower, gentler approaches

#### Fluctuating Nervous System
- **Condition:** -5 ≤ RL ≤ 0
- **Meaning:** Nervous system oscillates between calm and activated states; inconsistent regulation
- **Recommendations:** Build foundational regulation practices, establish rhythm, gentle consistency
- **Pace:** Moderate structure with flexibility

#### Relatively Regulated
- **Condition:** RL > 0
- **Meaning:** Nervous system is balanced and responsive; good baseline stability
- **Recommendations:** Expand into advanced practices, identity work, expression sessions safe
- **Pace:** Flexible; can accommodate varied session types

---

### ⚡ Energy Profiles (Based on ES)

#### Low Energy / Fatigue Dominant
- **Condition:** ES < -5
- **Meaning:** Chronic low energy, sleep issues, or depletion pattern
- **Recommendations:** Gentle movement, grounding practices, rest prioritization, avoid overstimulation
- **Frequency:** 1–2 sessions/week, low intensity

#### Unstable Energy
- **Condition:** -5 ≤ ES ≤ 0
- **Meaning:** Energy fluctuates; inconsistent sleep or activity capacity
- **Recommendations:** Rhythm building, sleep hygiene, consistent gentle practice
- **Frequency:** 2–3 sessions/week, moderate intensity

#### Stable Energy
- **Condition:** ES > 0
- **Meaning:** Reliable energy, good sleep, consistent capacity
- **Recommendations:** Can engage in varied intensity, flexible scheduling
- **Frequency:** 2–4 sessions/week, flexible intensity

---

### 🎯 Attention Profiles (Based on AC)

#### Highly Scattered
- **Condition:** AC < -5
- **Meaning:** Attention fragmented, difficulty sustaining focus or finishing tasks
- **Recommendations:** Shorter sessions (10–15 min), structured format, clear start/end, minimal context switching
- **Format:** Guided, linear sessions

#### Start-Stop Pattern
- **Condition:** -5 ≤ AC ≤ 0
- **Meaning:** Can focus briefly but inconsistent follow-through
- **Recommendations:** Moderate-length sessions (15–30 min), clear structure, progressive complexity
- **Format:** Guided with checkpoints

#### Focused / Structured
- **Condition:** AC > 0
- **Meaning:** Can sustain focus, complete tasks, structured approach comfortable
- **Recommendations:** Flexible session length, open-format options, self-directed pathways
- **Format:** Guided or self-directed, varied formats

---

### 🌊 Identity Pattern (Based on EI + SI Combination)

#### Overwhelmed / Reactive
- **Condition:** High EI + Low SI
- **Meaning:** Intense emotions but limited self-awareness; reactive patterns
- **Recommendations:** Focus on pattern awareness before emotional intensity work; grounding before reflection
- **Approach:** Somatic → Awareness → Emotional work (sequential)

#### Deep Reflective
- **Condition:** High EI + High SI
- **Meaning:** Rich emotional life with strong self-understanding; good integration
- **Recommendations:** Identity exploration, shadow work, deeper reflection safe
- **Approach:** Open-ended reflection, journaling, emotional integration work

#### Detached / Avoidant
- **Condition:** Low EI + Low SI
- **Meaning:** Withdrawn from emotional awareness and self-reflection
- **Recommendations:** Gentle reconnection with feeling; somatic awareness before insight work
- **Approach:** Somatic → Emotional awareness → Reflection (sequential)

---

### 🎨 Expression Readiness (Based on ED + RL Interaction)

#### Blocked Creator
- **Condition:** High ED + Low RL
- **Meaning:** Strong creative/expressive urge but nervous system cannot sustain it
- **Recommendations:** Stabilize regulation FIRST; expression work only after RL improves
- **Note:** Forcing expression in dysregulated state leads to more frustration

#### Ready to Express
- **Condition:** High ED + High RL
- **Meaning:** Expressive urge aligned with nervous system capacity
- **Recommendations:** Direct to creative/expression sessions; this is ideal state for building
- **Note:** Sweet spot for flow and external output

#### Exploration Phase
- **Condition:** Low ED
- **Meaning:** Not currently driven to create or express; in listening/receiving mode
- **Recommendations:** Focus on internal clarity and receiving; expression can wait; no pressure
- **Note:** Valid and necessary phase of the cycle

---

## 5. DECISION ENGINE RULES

These rules determine what recommendations are safe and appropriate.

### 🔐 Regulation First Principle (CRITICAL)

**Rule:** If RL < 0, prioritize regulation and stabilization ONLY.

**Rationale:**  
A dysregulated nervous system cannot effectively process identity work, emotional depth, or creative expression. Attempting advanced work on an unstable foundation increases frustration and reduces efficacy.

**Implementation:**
- No identity exploration sessions recommended
- No expression/creative work recommended
- No intense emotional processing recommended
- **ONLY:** Somatic grounding, breathwork, nervous system calming, regulation building

**Exception:** Once RL crosses into positive territory (RL > 0), other modalities can be introduced gradually.

---

### 🔄 Session Matching Logic

Recommendations are matched based on profile classification:

#### Overstimulated State (RL < -5)
- Slow hatha or yin yoga
- Progressive muscle relaxation
- Breathwork (lengthening exhale)
- Grounding / somatic awareness
- Nature connection
- Minimal stimulation environments
- Session length: 10–20 minutes (short, contained)

#### Low Energy State (ES < -5)
- Gentle movement (tai chi, slow yoga)
- Restorative practices
- Grounding and earthing
- Sleep optimization (no stimulation)
- Rhythm building
- Session length: 15–25 minutes (gentle, sustained)

#### Scattered Attention (AC < -5)
- Structured, guided sessions
- Clear beginning, middle, end
- No context switching during session
- 1-step-at-a-time format
- Voice guidance (reduces decision-making load)
- Session length: 10–15 minutes (short, focused)

#### Stable / Integrated State (RL > 0, ES > 0, AC > 0)
- Flexible modalities
- Longer sessions possible (30–60 min)
- Depth work, identity exploration, expression encouraged
- Group or solo formats both viable
- Self-directed or guided both effective

---

## 6. RHYTHM ENGINE

Frequency and intensity of recommendations are determined by dimension profiles.

### Regulation-Based Frequency

| RL Profile | Recommended Frequency | Session Focus |
|------------|----------------------|----------------|
| RL < -5 | 2 sessions/week | Regulation + somatic only |
| -5 ≤ RL ≤ 0 | 2–3 sessions/week | Regulation + gentle integration |
| RL > 0 | 2–4 sessions/week | Flexible; can include identity + expression |

### Energy-Based Intensity

| ES Profile | Session Intensity | Form |
|------------|------------------|------|
| ES < -5 | Low (restorative) | Guided, slow, gentle |
| -5 ≤ ES ≤ 0 | Moderate (building) | Guided, progressive |
| ES > 0 | Flexible (high or low) | Any format; user choice |

### Cohesion Example

**User A:** RL = -7, ES = -3, AC = +2
- RL indicates high dysfunction → regulation prioritized
- ES indicates fatigue → gentle, restorative approach
- AC indicates scattered → but regulation is primary concern
- **Recommendation:** 2 sessions/week of slow somatic + grounding work, 15 min each

**User B:** RL = +3, ES = +4, AC = 0
- RL indicates regulated → advanced work safe
- ES indicates stable → can handle longer sessions
- AC indicates moderate attention → structured but can extend
- **Recommendation:** 3 sessions/week, mix of regulation maintenance + exploration work, 30–45 min

---

## 7. OUTPUT STRUCTURE (STRICT)

All personalized outputs follow this exact structure. This ensures consistency and clarity.

### 🌿 InnerMap Snapshot

**Purpose:** Immediate summary of current state across key dimensions

**Content:**
- Regulation status (RL score & interpretation)
- Energy pattern (ES score & interpretation)
- Attention style (AC score & interpretation)
- Notable secondary dimension (SI, EI, or ED)

**Tone:** Observational, non-judgmental, clear

**Example:**
> Your nervous system is currently fluctuating between calm and activated states (RL -2). You have stable energy but occasionally feel mental scatter (ES +1, AC -1). You understand yourself well and experience emotions vividly.

---

### 🔁 Recommended Rhythm

**Purpose:** Clear guidance on frequency and type of practice

**Content:**
- Specific number of sessions/week
- Recommended session types (by name/category)
- Session length guidance
- Frequency reasoning (one sentence max)

**Tone:** Action-oriented, specific, achievable

**Example:**
> **2–3 sessions/week** of regulation and rhythm-building work, 20–30 minutes each. Your nervous system needs gentle, consistent grounding as a foundation.

---

### 🧠 Pattern

**Purpose:** One clear behavioral tendency or pattern the system identified

**Content:**
- Observation of how dimensions interact
- Real-world implication
- NOT a judgment or diagnosis

**Tone:** Observational, insightful, relatable

**Example:**
> You have strong creative drive and good self-awareness, but your nervous system sometimes gets overwhelmed before you can express what you're building. Stabilizing first creates more space for creativity.

---

### 🎯 Next Step

**Purpose:** One clear, immediate action

**Content:**
- Single, specific session or practice
- Why this action (one sentence max)
- How to begin

**Tone:** Encouraging, clear, doable in next 24 hours

**Example:**
> **Start with a 10-minute grounding session.** This helps your nervous system settle so the rest of the work becomes possible. You can do this today.

---

### 🎨 Expression Pathway (Conditional)

**Condition:** ONLY included if RL > 0 AND ED > -3

**Purpose:** Guide toward creative or expressive action (only when safe)

**Content:**
- What kind of expression fits your profile
- Why this is available to you now
- How to explore (one specific suggestion)

**Tone:** Inviting, exploratory, optional

**Example:**
> You have the stability and the drive to express something. Consider a 15-minute journaling session to externalize what you've been noticing. This can happen after 2–3 regulation sessions.

---

## 8. DESIGN PRINCIPLES

These principles guide all system decisions and outputs.

### Do Not Overwhelm

- Keep outputs concise (max 200 words per snapshot)
- Avoid jargon; use clear, human language
- One main recommendation per output
- No options paralysis

### Do Not Diagnose

- Never suggest conditions or disorders
- Never frame outputs as medical/clinical advice
- Use observational language ("you feel," "you notice")
- Avoid language like "disorder," "treatment," "clinical"

### Focus on Clarity → Action

- Every output moves toward doing something
- Clear, specific next steps
- "Why" explained briefly
- Confidence that the user can do this today

### Respect Autonomy

- Recommendations are suggestions, not mandates
- User choice honored
- No shame or pressure language
- User is the expert on their own experience

### Celebrate Process

- Acknowledge that users are building something
- Frame work as exploration, not fixing
- Progress over perfection
- Small steps celebrated

---

## 9. TECHNICAL INTEGRATION

### Data Flow

```
User Answers (25 questions)
    ↓
Answer Validation
    ↓
Numeric Conversion per Enum Option
    ↓
Dimension Scoring (aggregate per RL, ES, AC, EI, SI, ED)
    ↓
Profile Classification (thresholds applied)
    ↓
Rule Engine (regulations first → session matching)
    ↓
Output Generation (snapshot + rhythm + pattern + next step ± expression)
    ↓
User-Facing Recommendation
```

### Key Components

| Component | File | Purpose |
|-----------|------|---------|
| Questions & Enums | `inner_core/questions.py` | Define assessment input |
| Scoring Engine | `inner_core/engine.py` | Convert answers → dimension scores |
| Profile Logic | `inner_core/profiles.py` | Classify profiles from scores |
| Rules Engine | `inner_core/rules.py` | Apply decision logic |
| Output Generation | `app/app.py` | Format and deliver recommendations |

---

## 10. SUCCESS METRICS

The system succeeds when users:

1. **Understand their current state** (clarity)
2. **Receive actionable next steps** (specificity)
3. **Feel respected and not pathologized** (tone)
4. **Can begin practice today** (accessibility)

---

## Changelog

| Date | Version | Change |
|------|---------|--------|
| March 31, 2026 | 1.0 | Initial specification document |

---

**This document is the source of truth for all InnerMap Engine development and recommendations.**
