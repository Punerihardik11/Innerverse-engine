"""
InnerMap Engine - Main Integration Layer

Orchestrates the complete processing pipeline:
Questions → Scoring → Profile Classification → Recommendations → Output

This is the main entry point for the system, combining all modules into
a clean, production-ready interface.
"""

from typing import Union, Dict, Any
from inner_core.questions import UserAnswers, validate_answers
from inner_core.scoring import DimensionScores, compute_dimension_scores
from inner_core.profile import UserProfile, build_user_profile
from inner_core.rules_engine import Recommendation, generate_recommendation
from inner_core.output_engine import generate_inner_map, refine_with_llm


# ============================================================================
# DEBUG OUTPUT STRUCTURE
# ============================================================================

class EngineDebugOutput(dict):
    """
    Contains all intermediate data from the pipeline for debugging/inspection.
    
    Fields:
        scores: DimensionScores - raw dimension outputs from scoring engine
        profile: UserProfile - classified profile with labels and descriptions
        recommendation: Recommendation - behavioral guidance and session recommendations
        output: str - final formatted user-facing output
    """
    pass


# ============================================================================
# ERROR HANDLING
# ============================================================================

class InnerMapEngineError(Exception):
    """Custom exception for InnerMap Engine errors."""
    pass


# ============================================================================
# MAIN ENGINE FUNCTION
# ============================================================================

def run_engine(
    answers: UserAnswers,
    use_llm: bool = False,
    debug: bool = False
) -> Union[str, EngineDebugOutput]:
    """
    Execute the complete InnerMap processing pipeline.
    
    This is the main entry point that orchestrates the entire system:
    1. Validates user answers (25-question assessment)
    2. Computes dimension scores (6 dimensions)
    3. Classifies user profile (5 profile categories)
    4. Generates recommendations (session suggestions + rhythm)
    5. Generates formatted output (user-facing InnerMap)
    6. Optionally refines output with LLM (improves language flow)
    
    Pipeline is robust with comprehensive error handling - if any step fails,
    a clean error message is returned rather than crashing.
    
    Args:
        answers: UserAnswers TypedDict with q1-q25 responses
            Must contain all 25 keys with correct enum values
        
        use_llm: bool, default False
            If True, attempts to refine output with OpenAI GPT-4-turbo
            Gracefully falls back to unrefined output if API unavailable
            Requires OPENAI_API_KEY environment variable for actual refinement
        
        debug: bool, default False
            If True, returns all intermediate pipeline data (dict)
            If False, returns only final formatted output (string)
            Useful for inspection and testing
    
    Returns:
        If debug=False (default):
            str: Final formatted InnerMap output ready for user display
        
        If debug=True:
            EngineDebugOutput (dict) with keys:
                - 'scores': DimensionScores (all 6 dimensions)
                - 'profile': UserProfile (5 classification categories)
                - 'recommendation': Recommendation (rhythm + sessions + priority)
                - 'output': Final formatted output string
    
    Examples:
        >>> # Standard usage - get final output
        >>> output = run_engine(user_answers)
        >>> print(output)  # Display to user
        
        >>> # With LLM refinement
        >>> refined_output = run_engine(user_answers, use_llm=True)
        
        >>> # Debug mode - inspect all intermediate data
        >>> debug_data = run_engine(user_answers, debug=True)
        >>> print(debug_data['scores'])
        >>> print(debug_data['profile'])
    
    Raises:
        InnerMapEngineError: If pipeline fails at any stage
            (includes validation errors, computation errors, etc.)
    """
    try:
        # ====================================================================
        # STEP 1: VALIDATE INPUT
        # ====================================================================
        try:
            validate_answers(answers)
        except (KeyError, ValueError, TypeError) as e:
            raise InnerMapEngineError(
                f"Invalid answers provided. All 25 questions must be answered with correct enum values. "
                f"Error: {str(e)}"
            )
        
        # ====================================================================
        # STEP 2: COMPUTE SCORES
        # ====================================================================
        try:
            scores = compute_dimension_scores(answers)
        except Exception as e:
            raise InnerMapEngineError(
                f"Failed to compute dimension scores. "
                f"Error: {str(e)}"
            )
        
        # ====================================================================
        # STEP 3: BUILD PROFILE
        # ====================================================================
        try:
            profile = build_user_profile(scores)
        except Exception as e:
            raise InnerMapEngineError(
                f"Failed to classify user profile. "
                f"Error: {str(e)}"
            )
        
        # ====================================================================
        # STEP 4: GENERATE RECOMMENDATION
        # ====================================================================
        try:
            recommendation = generate_recommendation(scores, profile)
        except Exception as e:
            raise InnerMapEngineError(
                f"Failed to generate recommendations. "
                f"Error: {str(e)}"
            )
        
        # ====================================================================
        # STEP 5: GENERATE OUTPUT
        # ====================================================================
        try:
            output = generate_inner_map(scores, profile, recommendation)
        except Exception as e:
            raise InnerMapEngineError(
                f"Failed to generate formatted output. "
                f"Error: {str(e)}"
            )
        
        # ====================================================================
        # STEP 6: OPTIONAL LLM REFINEMENT
        # ====================================================================
        if use_llm:
            try:
                output = refine_with_llm(output)
            except Exception as e:
                # LLM refinement is optional; log but don't fail
                # User gets unrefined but valid output
                pass
        
        # ====================================================================
        # RETURN RESULTS
        # ====================================================================
        if debug:
            # Return all intermediate data for inspection
            debug_output = EngineDebugOutput()
            debug_output['scores'] = scores
            debug_output['profile'] = profile
            debug_output['recommendation'] = recommendation
            debug_output['output'] = output
            return debug_output
        else:
            # Return only final formatted output for display
            return output
    
    except InnerMapEngineError:
        # Re-raise clean pipeline errors
        raise
    except Exception as e:
        # Catch any unexpected errors and wrap them
        raise InnerMapEngineError(
            f"Unexpected error in InnerMap Engine. "
            f"Error: {str(e)}"
        )


# ============================================================================
# CONVENIENCE FUNCTION: WITH DEBUG DATA
# ============================================================================

def run_engine_verbose(
    answers: UserAnswers,
    use_llm: bool = False
) -> tuple[str, Dict[str, Any]]:
    """
    Run engine and return both output and debug data.
    
    Convenience wrapper that runs engine in debug mode and returns
    a tuple of (output, debug_dict) so you have both the final output
    and all intermediate data.
    
    Args:
        answers: UserAnswers with q1-q25 responses
        use_llm: bool, whether to refine with LLM
    
    Returns:
        Tuple of:
            - output (str): Final formatted InnerMap
            - debug_data (dict): Scores, profile, recommendation
    
    Example:
        >>> output, debug = run_engine_verbose(answers)
        >>> print(output)
        >>> print(f"RL Score: {debug['scores']['RL']}")
    """
    debug_output = run_engine(answers, use_llm=use_llm, debug=True)
    output_str = debug_output['output']
    return output_str, dict(debug_output)


# ============================================================================
# CONVENIENCE FUNCTION: WITH ERROR MESSAGE
# ============================================================================

def run_engine_safe(
    answers: UserAnswers,
    use_llm: bool = False,
    debug: bool = False
) -> Union[str, EngineDebugOutput, None]:
    """
    Run engine with error handling - returns None instead of raising.
    
    Wrapper around run_engine that catches InnerMapEngineError and
    prints user-friendly message instead of raising exception.
    
    Args:
        answers: UserAnswers with q1-q25 responses
        use_llm: bool, whether to refine with LLM
        debug: bool, whether to return debug data
    
    Returns:
        Final output (str), debug output (dict), or None if error
        Prints error message to console on failure
    
    Example:
        >>> output = run_engine_safe(answers)
        >>> if output:
        >>>     print(output)
        >>> else:
        >>>     print("Assessment processing failed")
    """
    try:
        return run_engine(answers, use_llm=use_llm, debug=debug)
    except InnerMapEngineError as e:
        print(f"\n❌ InnerMap Assessment Error:\n{str(e)}\n")
        return None
    except Exception as e:
        print(f"\n❌ Unexpected Error:\n{str(e)}\n")
        return None