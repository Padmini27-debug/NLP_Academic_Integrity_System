"""
Structural Feature Extractor.

Analyzes linguistic structure using spaCy.
Features:
- Passive Voice Ratio
- Average Dependency Depth
- Hedging Density
"""

import re
from typing import Dict, Any, List
from .base import FeatureExtractor

# Robust import for privacy/environment constraints
try:
    import spacy
    SPACY_AVAILABLE = True
except ImportError:
    SPACY_AVAILABLE = False

class StructureExtractor(FeatureExtractor):
    def __init__(self):
        self.nlp = None
        if SPACY_AVAILABLE:
            try:
                if not spacy.util.is_package("en_core_web_sm"):
                    spacy.cli.download("en_core_web_sm")
                self.nlp = spacy.load("en_core_web_sm")
            except Exception as e:
                print(f"Warning: Failed to load spaCy model: {e}")
                self.nlp = None
    
    def extract_features(self, text: str) -> Dict[str, Any]:
        features = {
            "passive_voice_ratio": 0.0,
            "avg_dependency_depth": 0.0,
            "hedging_density": 0.0
        }
        
        if not text or not text.strip():
            return features

        # Fallback if spaCy is not available
        if not self.nlp:
            print("Warning: StructureExtractor running in fallback mode (no spaCy).")
            # Simple hedging check via regex
            hedging_words = ["suggests", "might", "possibly", "perhaps", "could", "may", "indicates"]
            count = sum(1 for word in text.split() if word.lower() in hedging_words)
            features["hedging_density"] = count / len(text.split()) if text.split() else 0.0
            return features

        doc = self.nlp(text)
        
        # 1. Passive Voice Ratio
        # Count sentences with 'auxpass' dependency
        passive_sentences = 0
        total_sentences = len(list(doc.sents))
        
        for sent in doc.sents:
            if any(token.dep_ == "auxpass" for token in sent):
                passive_sentences += 1
        
        features["passive_voice_ratio"] = passive_sentences / total_sentences if total_sentences > 0 else 0.0

        # 2. Avg Dependency Depth (Approximation)
        # Calculate max depth for each sentence and average it
        depths = []
        for sent in doc.sents:
            # Root is depth 0
            sent_depths = [0]
            for token in sent:
                depth = 0
                current = token
                while current.head != current:
                    depth += 1
                    current = current.head
                sent_depths.append(depth)
            depths.append(max(sent_depths))
            
        features["avg_dependency_depth"] = sum(depths) / len(depths) if depths else 0.0

        # 3. Hedging Density
        hedging_words = {"suggests", "might", "possibly", "perhaps", "could", "may", "indicates", "appears", "seems"}
        hedging_count = sum(1 for token in doc if token.text.lower() in hedging_words)
        features["hedging_density"] = hedging_count / len(doc) if len(doc) > 0 else 0.0

        return features
