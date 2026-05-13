instructions = {

    'Zero-Shot Prompting': """
    Extract the following information from the given text:
    - Customer Name
    - Product Name
    - Order ID
    - Issue
    - Request Type
    - Email
    - Phone
    - Address

    Return the output in JSON format.
    """,

    'Few-Shot Prompting': """
    Example:
    Text: John bought an iPhone 14 with order ID ABC123. It has a cracked screen. He wants a refund. Contact: john@email.com
    Output:
    {{
        "Customer Name": "John",
        "Product Name": "iPhone 14",
        "Order ID": "ABC123",
        "Issue": "cracked screen",
        "Request Type": "refund",
        "Email": "john@email.com"
    }}

    Now extract the relavent fields from the given text and return JSON.
    """,

    'Meta Prompting': """
    You are an expert information extraction system.
    First, determine what each field represents and how it appears in text.
    Then accurately extract all required fields.

    Ensure:
    - No hallucination
    - Missing fields are null
    - Output is valid JSON
    """,

    'Prompt Chaining': """
    Step 1: Identify all relevant entities in the text.
    Step 2: Map entities to the required fields.
    Step 3: Format the extracted data into JSON.

    Output:
    - Final JSON:
    """,

    'Active-Prompt': """
    Extract the required fields from the text.

    If any field is unclear:
    - Ask clarifying questions internally
    - Make reasonable assumptions if needed

    Output:
    - Final JSON:
    - Assumptions:
    """,

    'Directional Stimulus Prompting': """
    Focus only on extracting:
    - Names
    - Product details
    - Order information
    - Contact details
    - Customer issue and request

    Ignore greetings and irrelevant text.
    Return only structured JSON output.
    """,

    "ReAct": """
    Thought: Identify relevant parts of the text.
    Action: Extract specific fields (name, product, order ID, etc.)
    Observation: Check if all required fields are found
    Thought: Refine missing or unclear fields
    Final Answer: Provide structured JSON output
    """,

    "Reflexion": """
    Step 1: Extract all fields into JSON.
    Step 2: Review the extraction for errors or missing fields.
    Step 3: Improve the output.

    Output:
    - Final JSON:
    """
}