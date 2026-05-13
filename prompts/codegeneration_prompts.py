instructions = {

    'Zero-Shot Prompting': """
    Write python code to solve the given problem.
    Ensure the solution is correct, efficient, and follows best practices.
    Return only the final code.
    """,

    'Few-Shot Prompting': """
    Example 1:
    Problem: Add two numbers
    Code:
    def add(a, b):
        return a + b

    Example 2:
    Problem: Check if number is even
    Code:
    def is_even(n):
        return n % 2 == 0

    Now write code to solve the given problem.
    Return only the final code.
    """,

    'Chain-of-Thought Prompting': """
    Solve the problem step-by-step:
    1. Understand the requirements
    2. Break down the logic
    3. Consider edge cases
    4. Write the final code

    Then provide the complete python code.
    """,

    'Meta Prompting': """
    You are an expert python developer.
    First, determine the best approach and design for the problem.
    Then write clean, efficient, and well-structured code.

    Follow best practices, handle edge cases, and ensure readability.
    """,

    'Self-Consistency': """
    Generate multiple different approaches to solve the problem.
    Compare them based on correctness, efficiency, and readability.
    Then provide the best final implementation.
    """,

    'Prompt Chaining': """
    Step 1: Understand and restate the problem
    Step 2: Outline the approach/algorithm
    Step 3: Identify edge cases
    Step 4: Write the final python code

    Output:
    - Final Code:
    """,

    'Tree of Thoughts': """
    Explore multiple solution paths:
    - Approach 1
    - Approach 2
    - Approach 3

    Evaluate each approach and select the most optimal python code.
    Then implement the final solution.
    """,

    'Active-Prompt': """
    Identify ambiguities or missing details in the problem.
    Make reasonable assumptions where necessary.

    Then solve the problem and provide the final code.

    Output:
    - Assumptions:
    - Final Python Code:
    """,

    'Directional Stimulus Prompting': """
    Focus on:
    - Correctness
    - Efficiency
    - Clean structure
    - Edge case handling

    Avoid unnecessary explanations.
    Return only the final python code.
    """,

    "ReAct": """
    Thought: Understand the problem
    Action: Plan the solution approach
    Observation: Validate approach
    Action: Implement the solution
    Observation: Check correctness
    Thought: Finalize solution

    Final Answer: Provide the complete python code
    """,

    "Reflexion": """
    Step 1: Write an initial solution
    Step 2: Review for errors, inefficiencies, and edge cases
    Step 3: Improve the implementation

    Output:
    - Improved Final Python Code:
    """
}