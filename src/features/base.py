"""
Feature extraction interface definition.

This module defines the contract that all feature extractors must adhere to.
It ensures that different types of features (stylometric, perplexity, etc.)
can be processed uniformly.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict

class FeatureExtractor(ABC):
    """
    Abstract base class for all feature extraction logic.
    """

    @abstractmethod
    def extract_features(self, text: str) -> Dict[str, Any]:
        """
        Extracts specific features from the provided text.

        Args:
            text (str): The preprocessed text to analyze.

        Returns:
            Dict[str, Any]: A dictionary of extracted features and their values.
        """
        pass
