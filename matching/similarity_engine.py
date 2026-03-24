# matching/similarity_engine.py

from matching.lexical_matcher import compare_files_lexically
from matching.semantic_matcher import compute_semantic_similarity

def compute_combined_similarity(code1: str, code2: str, lexical_weight: float = 0.5) -> dict:
    """
    Computes the combined similarity score and returns a detailed breakdown.

    Args:
        code1 (str): First source code file path.
        code2 (str): Second source code file path.
        lexical_weight (float): Weight for lexical score. (0 to 1)

    Returns:
        dict: Breakdown containing combined, lexical, and semantic scores (0 to 100)
    """
    lexical_score = compare_files_lexically(code1, code2)
    semantic_score = compute_semantic_similarity(code1, code2)

    combined_score = (lexical_score * lexical_weight) + (semantic_score * (1 - lexical_weight))
    
    # FIX: Wrap the outputs in float() to strip away any NumPy float32/float64 types
    # so that Flask's jsonify can successfully parse them.
    return {
        "combined": float(round(combined_score, 2)),
        "lexical": float(lexical_score),
        "semantic": float(semantic_score)
    }