"""
Stylometry Feature Extractor.

This module implements basic stylistic feature extraction using NLTK.
Features extracted:
- Average Sentence Length (ASL)
- Lexical Diversity (Type-Token Ratio)
- Punctuation Frequency (Commas/Semicolons per 100 words)
"""

import nltk
from typing import Dict, Any, List
from .base import FeatureExtractor

# Ensure nltk data is downloaded (this might need to be handled during setup in a real deploy)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

class StylometryExtractor(FeatureExtractor):
    """
    Extracts stylometric features from text.
    """

    def extract_features(self, text: str) -> Dict[str, Any]:
        """
        Extracts specific features from the provided text.

        Args:
            text (str): The preprocessed text to analyze.

        Returns:
            Dict[str, Any]: A dictionary of extracted features and their values.
        """
        if not text or not text.strip():
            return {
                "average_sentence_length": 0.0,
                "lexical_diversity": 0.0,
                "punctuation_frequency": 0.0
            }

        try:
            # Tokenization
            sentences = nltk.sent_tokenize(text)
            words = nltk.word_tokenize(text)
            
            # Filter for pure words (exclude punctuation) for TTR and ASL calculations if strictly desired,
            # but usually for raw ASL, all tokens in sentence are counted. 
            # For TTR, we definitely want actual words.
            word_tokens = [w for w in words if w.isalnum()]
            
            num_sentences = len(sentences)
            num_words = len(word_tokens) if word_tokens else len(words) # Fallback if no alnum
            
            # 1. Average Sentence Length (ASL)
            # Total tokens / Total sentences
            # Note: Using len(words) (all tokens) vs num_sentences is standard for rough ASL.
            asl = len(words) / num_sentences if num_sentences > 0 else 0.0

            # 2. Lexical Diversity (Type-Token Ratio)
            # Unique Words / Total Words
            unique_words = set(w.lower() for w in word_tokens)
            ttr = len(unique_words) / len(word_tokens) if len(word_tokens) > 0 else 0.0

            # 3. Punctuation Frequency
            # (Count of commas and semicolons / Total Words) * 100
            # Note: Denominator is usually total tokens or total words. Using total words (word_tokens) is safer for style density.
            punct_count = text.count(',') + text.count(';')
            # Guard against division by zero if no numeric/alpha words found
            denom = len(word_tokens) if len(word_tokens) > 0 else len(words)
            punct_freq = (punct_count / denom) * 100 if denom > 0 else 0.0

            return {
                "average_sentence_length": round(asl, 2),
                "lexical_diversity": round(ttr, 4),
                "punctuation_frequency": round(punct_freq, 2)
            }

        except Exception as e:
            # Graceful error handling for unexpected tokenization issues
            print(f"Error extracting stylometry features: {e}")
            return {
                "average_sentence_length": 0.0,
                "lexical_diversity": 0.0,
                "punctuation_frequency": 0.0
            }
