# Academic Authorship Integrity (AAI) Project

## Vision
The Academic Authorship Integrity (AAI) system is designed to support academic integrity by identifying potential discrepancies in authorship style. Unlike traditional plagiarism detectors that look for text matching, AAI analyzes stylistic patterns, linguistic features, and consistency to determine if a document aligns with an author's established voice.

## Modes of Operation
The system operates in two distinct modes:

1.  **Author-Aware Mode**:
    - **Goal**: Verification.
    - **Method**: Compares the target document against a known profile of the author's previous work.
    - **Use Case**: Verifying that a new thesis matches the style of the student's previous papers.

2.  **Author-Agnostic Mode**:
    - **Goal**: Anomaly Detection.
    - **Method**: Analyzes the document for internal consistency (e.g., sudden shifts in vocabulary or complexity) and general markers of synthetic generation.
    - **Use Case**: screening a paper where no prior author data is available.

## Ethical Framework
**Crucial Note**: This system generates **Risk Indicators**, not definitive accusations.

-   **Framing**: All outputs are presented as probabilities or stylistic observations (e.g., "Style mismatch detected in Section 3") rather than judgments (e.g., "This section was ghostwritten").
-   **Safeguards**: Built-in filters actively check for and mitigate biases against non-native English speakers and diverse writing styles.
-   **Human-in-the-Loop**: The system is a decision-support tool for academic reviewers, not an automated judge.
