"""
Feature extractor registry.

This module provides a mechanism to register and retrieve available feature
extractors. It allows for modular addition of new features without modifying
core logic.
"""

from typing import Dict, Type, List
from .base import FeatureExtractor

class FeatureRegistry:
    """
    Registry to manage and retrieve feature extractor classes.
    """
    _registry: Dict[str, Type[FeatureExtractor]] = {}

    @classmethod
    def register(cls, name: str) -> callable:
        """
        Decorator to register a feature extractor class.

        Args:
            name (str): The unique identifier for the feature extractor.
        """
        def wrapper(extractor_class: Type[FeatureExtractor]):
            cls._registry[name] = extractor_class
            return extractor_class
        return wrapper

    @classmethod
    def get_extractor(cls, name: str) -> Type[FeatureExtractor]:
        """
        Retrieves a registered feature extractor by name.

        Args:
            name (str): The name of the extractor to retrieve.

        Returns:
            Type[FeatureExtractor]: The extractor class.

        Raises:
            KeyError: If the extractor is not found.
        """
        return cls._registry[name]

    @staticmethod
    def get_all_extractors() -> List[FeatureExtractor]:
        """
        Returns a list of instantiated extractors for the pipeline.
        
        Returns:
            List[FeatureExtractor]: Active feature extractors.
        """
        # Local imports to avoid circular dependencies if any, 
        # and to ensure the classes are loaded.
        from .stylometry_extractor import StylometryExtractor
        from .structure_extractor import StructureExtractor
        from .semantic_extractor import SemanticExtractor
        
        return [
            StylometryExtractor(),
            StructureExtractor(),
            SemanticExtractor()
        ]
