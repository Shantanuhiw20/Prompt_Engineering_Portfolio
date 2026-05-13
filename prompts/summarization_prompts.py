instructions = {
    'Zero-Shot Prompting': """
    Summarize the following text in a concise and clear manner while preserving the key points
    """,

    'Few-Shot Prompting': """
    Summarize the provided text and give out the results as shown in the examples below.
    Example 1:
    Text: Artificial intelligence is transforming industries by automating processes and improving decision-making.
    Summary: AI is revolutionizing industries through automation and better decisions.

    Example 2:
    Text: Climate change is causing rising temperatures, melting ice caps, and extreme weather events.
    Summary: Climate change leads to higher temperatures, melting ice, and extreme weather.
    """,

    'Chain-of-Thought Prompting': """
    Read the text carefully and think step-by-step:
    1. Identify the main idea.
    2. Extract key supporting points.
    3. Remove unnecessary details.
    4. Combine into a concise summary.
    One done give out the final summary.
    """,

    'Meta Prompting': """
    You are an expert summarization system.
    First, analyze what makes a good summary (clarity, brevity, completeness).
    Then apply those principles to summarize the following text.
    Give only the final summary
    """,

    'Self-Consistency': """
    Generate 3 different summaries of the text.
    Then compare them and produce the most consistent and accurate final summary.

    Step 1: Summary A
    Step 2: Summary B
    Step 3: Summary C
    Step 4: Final Consistent Summary
    """,

    'Prompt Chaining': """
    Step 1: Extract key points from the text.
    Step 2: Group related ideas.
    Step 3: Write a concise summary using those grouped ideas.

    Output:
    - Final Summary:
    """,

    'Tree of Thoughts': """
    Break down the text into multiple interpretation paths:
    - Path 1: Focus on main argument
    - Path 2: Focus on supporting details
    - Path 3: Focus on conclusions

    Evaluate each path and select the best combination to form a final summary.
    """,

    'Active-Prompt': """
    Analyze the text and identify uncertain or ambiguous parts.
    Ask clarifying questions internally, refine understanding, and then summarize.
    Give only the final summary.
    """,

    'Directional Stimulus Prompting': """
    Focus specifically on:
    - Main topic
    - Key arguments
    - Important outcomes

    Ignore minor details and distractions. Give the final Directed Summary.
    """,

    'Reflexion': """
    Step 1: Generate an initial summary.
    Step 2: Critically evaluate the summary for missing or incorrect information.
    Step 3: Improve the summary based on reflection.

    Give out the improved Final Summary:
    """
}