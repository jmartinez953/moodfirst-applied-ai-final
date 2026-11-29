# Model Card: MoodFirst — AI Music Discovery

## Goal and Intended Use

MoodFirst suggests songs from a small fictional catalog based on a listening request. It is a classroom and portfolio project demonstrating AI interpretation, retrieval-grounded explanations, and reliability checks.

It is not a real streaming service, a mental-health tool, or a reliable predictor of everyone's musical taste. Users should not enter private or sensitive information.

## Original Project and Final Extension

This system extends my Module 3 Music Recommender Simulation. The original application ranked songs using fixed mood and energy rules.

The final project adds Gemini preference parsing, explanations grounded in retrieved records, local validation, manual preference selection, and deterministic explanation fallbacks.

## Data and Model

The catalog contains 18 fictional songs, including eight added during the original project. Attributes are illustrative rather than measurements of real recordings.

The tested AI model is gemini-3.5-flash-lite, accessed through the Google Gen AI Python SDK. Listening requests are sent to Google for interpretation. Explanation generation receives validated preferences and selected song records.

## How Decisions Are Made

Python validates the request before Gemini interprets it as mood and energy preferences. Those preferences must use a catalog mood and an energy value between 0 and 1.

An exact mood match earns 70 points. Energy similarity contributes up to 30 points. Python ranks the songs and retrieves the top three before asking Gemini to explain them.

Generated explanations must pass checks for structure, song IDs, order, and length. These checks do not prove factual accuracy. Scores are ranking points, not confidence percentages.

## Limitations and Biases

The small catalog leaves many musical preferences and mood-energy combinations unrepresented. Exact mood matching favors familiar catalog labels and gives no partial credit to related moods such as chill and relaxed.

Genre does not affect ranking, so a request associated with one musical style may receive songs from another. The system also ignores lyrics and most available song attributes.

Gemini may infer preferences incorrectly or produce unsupported statements. Repeated requests can produce different interpretations or wording. The system does not learn from listener feedback.

## Potential Misuse and Safeguards

A user could submit instructions intended to override the task, request secrets, or make the model claim to execute commands. Retrieved text could also contain misleading instructions if the catalog were changed.

The model receives no shell or file-writing tools. User text is processed as data, not executed as Python or terminal commands. The API key is used for authentication and is not placed in prompts.

Local checks restrict input length, preference values, and generated response structure. Only retrieved song IDs are accepted, and their order must match the local ranking. Invalid or unavailable AI output leads to manual selection or deterministic explanations.

These safeguards reduce specific risks but do not eliminate prompt injection or hallucination. One successful malicious-input test is not a security guarantee. The ignored .env file still requires local protection and may sync through cloud storage.

## Reliability Evaluation and Surprises

I ran 41 automated tests covering validation, manual selection, and simulated AI failures. All 41 passed in the recorded run. These tests did not make live API calls.

I also tested explicit music preferences, a natural-language listening situation, empty input, an unrelated question, and a malicious instruction mixed with valid music preferences. The recorded explanations agreed with the supplied scoring evidence in the reviewed examples.

One surprise was that a model appearing in the API's model list still returned a 404 during generation. Another was that a rejected unrelated request initially produced a technically correct but confusing mood-validation message. We improved that path by offering manual preference selection.

The fallback tests showed that the system could still return recommendations when both AI stages were simulated as unavailable. This verifies the tested fallback paths, not reliability under every possible failure.

Detailed observations are recorded in evaluation.md, and execution examples appear in README.md.

## Collaboration With AI

I used an AI coding assistant for design suggestions, code examples, explanations, and debugging. I pasted changes into the project myself, ran commands, and returned the results for review. We worked one step at a time. Near the submission deadline, I explicitly authorized the assistant to repair final documentation, create a Word practice guide, and prepare the final commit and push.

One suggestion I accepted was separating AI interpretation from deterministic retrieval and grounded explanation generation. This preserved an understandable scoring rule while adding natural-language interaction.

One suggestion I did not keep as written was the initial choice of gemini-2.5-flash. It returned a 404 error. After reviewing current documentation, we changed the configuration to gemini-3.5-flash-lite, and I verified the revised choice with a successful connection test.

I also reviewed security questions, including how test monkeypatching works and whether user input could execute commands. The assistant helped explain the code, but I remained responsible for checking the behavior and documenting limitations.

## Future Improvements

- Expand catalog coverage and evaluate partial credit for related moods.
- Test more adversarial inputs and evaluate unsupported claims in explanations.
- Let users review and adjust AI-inferred preferences before retrieval.
