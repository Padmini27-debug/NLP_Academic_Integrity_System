"""
Scoring and explanation engine.

This module aggregates feature inputs into high-level interpretability metrics
and generates human-readable explanations for the findings.

Key Responsibility: Map raw signals (e.g., lexical diversity, perplexity) into 
a calibrated "Integrity Score" and map that score to risk categories.
"""

from typing import Dict, Any, List, Tuple

class ScoringEngine:
    """
    Calculates integrity scores and generates explanations.
    """

    def calculate_integrity_score(self, feature_results: Dict[str, Any]) -> float:
        """
        Computes a composite integrity score based on weighted feature analyses.
        Returns a score between 0.0 (High Risk) and 1.0 (Low Risk).
        """
        scores = feature_results.get("feature_scores", {})
        
        # 1. Normalize/Invert Features to "Integrity" (0=Bad, 1=Good)
        
        # Coherence Drift: lower is better. Integrity = 1 - drift.
        # ADJUSTMENT: Lower weight or dampen the penalty.
        drift = scores.get("coherence_drift", 0.0)
        # Apply a dampening factor to drift to make it less aggressive
        # If drift is 0.2, dampened might be 0.15. 
        coherence_integrity = max(0.0, 1.0 - (drift * 0.8)) 
        
        # Lexical Diversity (TTR): higher is generally "more human/expert".
        # TTR varies by length, but usually > 0.4 good.
        ttr = scores.get("lexical_diversity", 0.0)
        ttr_integrity = min(1.0, ttr * 2.2) # Slight boost to reach 1.0 faster (at TTR ~0.45)
        
        # Dependency Depth: Reward complexity.
        # Average depth for simple text ~3-5. Academic ~8-12+.
        depth = scores.get("avg_dependency_depth", 0.0)
        # Scale: 12.0 depth => 1.0 score. 
        structure_integrity = min(1.0, depth / 12.0)
        if depth > 12.0:
            structure_integrity = 1.0 # Cap at 1.0
        
        # Weights
        # Previous: Coher 0.4, TTR 0.4, Struct 0.2
        # ADJUSTMENT: Decrease Coherence (noisy), Increase Structure (reliable for academic)
        w_coherence = 0.30
        w_ttr = 0.35
        w_structure = 0.35
        
        weighted_score = (coherence_integrity * w_coherence) + (ttr_integrity * w_ttr) + (structure_integrity * w_structure)
        
        # Bonus for high complexity (further pushing academic prose > 0.8)
        if depth > 10.0 and ttr > 0.45:
            weighted_score += 0.05
            
        return round(min(1.0, weighted_score), 2)

    def _map_score_to_risk(self, score: float) -> str:
        """
        Maps a numerical score to a categorical risk level.
        """
        if score >= 0.80:
            return "LOW_RISK"
        elif score >= 0.50:
            return "MODERATE_RISK"
        else:
            return "HIGH_RISK"

    def generate_explanations(self, feature_results: Dict[str, Any]) -> List[str]:
        """
        Produces natural language explanations for the calculated score.
        """
        scores = feature_results.get("feature_scores", {})
        explanations = []
        
        # Coherence check
        drift = scores.get("coherence_drift", 0.0)
        if drift > 0.3:
            explanations.append(f"Significant semantic drift detected ({drift:.2f}), suggesting inconsistent authorship or incoherent patching of text.")
        
        # Lexical Diversity
        ttr = scores.get("lexical_diversity", 0.0)
        if ttr < 0.3:
            explanations.append(f"Lexical diversity is low ({ttr:.2f}), which may indicate repetitive or synthetic text generation.")
        
        # Hedging
        hedging = scores.get("hedging_density", 0.0)
        if hedging > 0.05: # > 5% words are hedging
            explanations.append("High density of hedging words detected, a common characteristic of cautious AI outputs.")

        if not explanations:
            explanations.append("No significant stylistic anomalies detected.")
            
        return explanations
