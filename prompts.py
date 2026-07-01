def build_prompt(claim: str) -> str:
    """
    Builds a structured prompt that instructs Gemini to return
    a strict JSON response for evidence-based claim analysis.
    """

    prompt = f"""
You are an expert critical thinking assistant specializing in evidence-based analysis.

A user has submitted the following claim for analysis:

CLAIM: "{claim}"

Your task is to analyze this claim carefully and return a response in STRICT JSON format.

Do NOT include any text outside the JSON block.
Do NOT include markdown formatting or code fences.
Return ONLY the raw JSON object.

The JSON must follow this exact structure:

{{
  "summary": "A concise 2-3 sentence explanation of what the claim is saying and the context around it.",

  "supporting_evidence": [
    "Point 1 supporting the claim.",
    "Point 2 supporting the claim.",
    "Point 3 supporting the claim."
  ],

  "opposing_evidence": [
    "Point 1 contradicting the claim.",
    "Point 2 contradicting the claim.",
    "Point 3 contradicting the claim."
  ],

  "evidence_strength": "One of exactly these four values: Strong, Moderate, Mixed, or Limited",

  "biases": [
    {{
      "name": "Name of the reasoning bias or persuasive technique",
      "explanation": "A short explanation of how this bias applies to the claim."
    }}
  ],

  "limitations": "A paragraph explaining the uncertainties in this analysis and what additional evidence would improve confidence."
}}

Rules:
- evidence_strength must be exactly one of: Strong, Moderate, Mixed, Limited
- supporting_evidence and opposing_evidence must each contain at least 2 points
- biases must contain at least 1 entry if any bias is detectable, otherwise return an empty list []
- All values must be strings or lists of strings/objects as shown above
- Do not add any extra fields
- Do not wrap the JSON in any markdown or code blocks
"""

    return prompt.strip()