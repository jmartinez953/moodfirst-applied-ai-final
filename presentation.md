# MoodFirst — Presentation and Portfolio

## Portfolio Link

[View the project on GitHub](https://github.com/jmartinez953/moodfirst-applied-ai-final)

## Portfolio Reflection

This project shows my ability to extend a simple Python prototype into an AI-integrated application while keeping its decisions inspectable. I combined natural-language interpretation with deterministic retrieval, validated AI responses, and tested failure recovery. I also learned to distinguish passing tests from broader claims about accuracy or security, and to document limitations honestly.

## Practice Guide — Approximately 6 Minutes

Use the following as speaking notes. Rehearse with a timer and put the terminal and README side by side before starting. The optional video is not a substitute for the text evidence in the README.

### 1. Problem and Original Project — 45 seconds

People describe listening preferences in everyday language, but my original recommender required explicit mood and energy values. MoodFirst originally ranked 18 fictional songs using a fixed scoring rule. My final project adds natural-language interpretation and explanations grounded in retrieved records.

The goal is a small, understandable music discovery assistant, not a replacement for a streaming platform.

### 2. Architecture — 60 seconds

Show diagrams/architecture.mmd and the README architecture overview.

First, Python validates the request. Gemini translates it into mood and energy. Python checks those values against the catalog, then retrieves the top three songs using the original 70/30 scorer. A second Gemini request explains those retrieved records. The application checks IDs, order, structure, and explanation length before displaying the results and local scoring evidence.

If interpretation fails, users can choose preferences manually. If explanation generation fails, the original scoring reasons become the explanation. The model receives no shell or file-writing tools.

### 3. Live Demonstration — 90 seconds

Run from the project root:

```powershell
.\.venv\Scripts\python.exe -m src.app
```

Enter:

```text
I need gentle background music to unwind after a busy day.
```

Point to the preferences, explanation source, ranked songs, and scoring evidence. Explain that Gemini's wording and interpretation may vary. Scores are ranking points, not confidence percentages.

In the recorded run, the model chose relaxed and energy 0.2. Coffee Shop Stories ranked first at 94.90. Other songs had close energy but no exact mood match. Explain why this is consistent with the scoring rule.

If the service is unavailable, demonstrate manual selection and use the recorded README examples to explain the successful AI path. Do not open .env during the presentation.

### 4. Reliability and Guardrails — 75 seconds

Run:

```powershell
.\.venv\Scripts\python.exe -m src.evaluate
```

Show the five-case pass/fail summary. These are local tests of ranking and input validation, not live model accuracy tests.

Discuss the 41 automated tests, including simulated failures of both AI stages. Show the README evidence for empty input, unrelated requests, and a malicious request asking for secrets and command execution. The observed malicious-input run returned ordinary music recommendations. This single result does not establish complete prompt-injection resistance.

### 5. Limitations and Design Choices — 45 seconds

The fictional catalog is small. Exact mood matching gives no partial credit to related moods. The model can misinterpret requests or invent unsupported wording even when its output passes structural checks.

Keeping ranking deterministic makes the ordering inspectable. Showing scoring evidence lets a human compare generated claims with actual data. Requests go to Google, so users should not provide private information.

### 6. Learning and Next Steps — 45 seconds

I learned that producing an AI answer is only part of a reliable system. Validation, clear fallback behavior, and honest evidence matter too.

A model appeared in the API listing but failed during generation. I revised the initial model suggestion and verified the replacement with a live test. Testing also exposed a confusing rejection message, which led to manual preference selection.

Future work could expand catalog coverage, evaluate more adversarial inputs, and let users confirm inferred preferences. My current scope is the required application plus one optional evaluation harness.

## Final Practice Checklist

- Keep the API key and .env closed during screen sharing.
- Open the README, Mermaid source, and terminal before beginning.
- Practice the demonstration once and keep recorded outputs available if the API is unavailable.
- Aim for six minutes; avoid reading every code line aloud.
- Submit the public repository link in the course portal and check for confirmation.
