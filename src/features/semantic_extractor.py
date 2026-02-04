"""
Semantic Feature Extractor.

Analyzes coherence drift using Sentence Transformers.
Features:
- Coherence Drift (1 - Cosine Similarity between first and second half)
"""

from typing import Dict, Any
from .base import FeatureExtractor

try:
    from sentence_transformers import SentenceTransformer, util
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False

class SemanticExtractor(FeatureExtractor):
    def __init__(self):
        self.model = None
        if TRANSFORMERS_AVAILABLE:
            try:
                self.model = SentenceTransformer('all-MiniLM-L6-v2')
            except Exception as e:
                print(f"Warning: Failed to load SentenceTransformer: {e}")
                self.model = None

    def extract_features(self, text: str) -> Dict[str, Any]:
        features = {
            "coherence_drift": 0.0 # 0.0 means perfect coherence (no drift)
        }

        if not text or not text.strip():
            return features

        if not self.model:
            print("Warning: SemanticExtractor running in fallback mode.")
            return features

        # Split text logic (simplified by character count for speed, ideally by sentences)
        mid_point = len(text) // 2
        first_half = text[:mid_point]
        second_half = text[mid_point:]
        
        if not first_half or not second_half:
            return features

        embeddings1 = self.model.encode(first_half, convert_to_tensor=True)
        embeddings2 = self.model.encode(second_half, convert_to_tensor=True)
        
        # Compute cosine similarity
        similarity = util.pytorch_cos_sim(embeddings1, embeddings2).item()
        
        # Drift = 1 - Consistency
        # Typically similarity is -1 to 1. We assume 0-1 for coherence.
        # If < 0, it's very drift-heavy.
        features["coherence_drift"] = max(0.0, 1.0 - similarity)
        
        return features
