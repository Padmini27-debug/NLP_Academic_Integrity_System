"""
Mode manager for the AAI system.

This module determines which analysis mode to run (Author-Aware or Author-Agnostic)
and orchestrates the execution of the selected mode.

Modes:
    - AUTHOR_AWARE: Used when sufficient reference material is available. 
      Compares target text against a known author profile.
    - AUTHOR_AGNOSTIC: Used when no reference material is available. 
      Analyzes internal consistency and general anomaly detection.
"""

from typing import Dict, Any, Optional, List

# Constants for Mode Names
AUTHOR_AWARE = "AUTHOR_AWARE"
AUTHOR_AGNOSTIC = "AUTHOR_AGNOSTIC"

class ModeManager:
    """
    Manages the selection and execution of integrity analysis modes.
    """

    def select_mode(self, 
                    target_text: str, 
                    reference_texts: Optional[List[str]] = None,
                    min_ref_length: int = 1000) -> str:
        """
        Determines the appropriate mode based on the availability and quality of reference material.

        Decision Logic:
        1. Checks if 'reference_texts' are provided.
        2. Validates if the total length of reference texts exceeds 'min_ref_length'.
        3. If checks pass -> Returns AUTHOR_AWARE.
        4. Otherwise -> Returns AUTHOR_AGNOSTIC.

        Args:
            target_text (str): The text to be analyzed.
            reference_texts (Optional[List[str]]): A list of potential reference documents.
            min_ref_length (int): The minimum character count required for a valid reference corpus.

        Returns:
            str: The selected mode identifier (AUTHOR_AWARE or AUTHOR_AGNOSTIC).
        """
        pass

    def explain_mode_decision(self, mode: str) -> str:
        """
        Provides a human-readable explanation for why a specific mode was selected.

        Transparency:
        - If Author-Aware: "Sufficient reference material provided (matches required constraints)."
        - If Author-Agnostic: "Insufficient reference material; defaulting to internal consistency checks."

        Args:
            mode (str): The selected mode.

        Returns:
            str: A descriptive reason for the mode selection.
        """
        if mode == AUTHOR_AWARE:
            return "Sufficient reference material provided (matches required constraints)."
        elif mode == AUTHOR_AGNOSTIC:
            return "Insufficient reference material; defaulting to internal consistency checks."
        else:
            return f"Unknown mode selected: {mode}. Unable to provide explanation."

    def execute_mode(self, 
                     mode: str, 
                     text: str, 
                     author_profile: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Executes the logic for the specified mode.

        Args:
            mode (str): The mode to execute.
            text (str): The text to analyze.
            author_profile (Optional[Dict[str, Any]]): The author profile (required for AUTHOR_AWARE mode).

        Returns:
            Dict[str, Any]: The results of the analysis, including raw feature scores and mode-specific metrics.
        """
        from src.features.registry import FeatureRegistry
        
        results = {
            "mode": mode,
            "feature_scores": {}
        }
        
        extractors = FeatureRegistry.get_all_extractors()
        
        for extractor in extractors:
            try:
                # Merge dictionaries
                features = extractor.extract_features(text)
                results["feature_scores"].update(features)
            except Exception as e:
                print(f"Error executing extractor {extractor}: {e}")
                
        # In AUTHOR_AWARE mode, we would compare these feature_scores against author_profile here.
        # For now, we return the raw scores as requested.
        
        return results
