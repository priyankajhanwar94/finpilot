from google import genai
from google.genai import types
from app.core.config import settings

client = genai.Client(api_key=settings["API_KEY"])


# 1. Get transactions
get_transactions_declaration = types.FunctionDeclaration(
    name="get_transactions",
    description="Fetch transactions with optional status and minimum amount filters.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "status": types.Schema(type=types.Type.STRING),
            "min_amount": types.Schema(type=types.Type.NUMBER),
            "limit": types.Schema(type=types.Type.INTEGER)
        }
    )
)


# 2. Get pending transactions
get_pending_transactions_declaration = types.FunctionDeclaration(
    name="get_pending_transactions",
    description="Fetch only pending transactions, optionally filtered by minimum amount.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "min_amount": types.Schema(type=types.Type.NUMBER),
            "limit": types.Schema(type=types.Type.INTEGER)
        }
    )
)


# 3. Get transaction summary
get_transaction_summary_declaration = types.FunctionDeclaration(
    name="get_transaction_summary",
    description="Return transaction counts and total amounts grouped by status.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={}
    )
)


# 4. Get transaction history
get_transaction_history_declaration = types.FunctionDeclaration(
    name="get_transaction_history",
    description="Fetch transaction history for a specific bank account, newest first.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "account_id": types.Schema(
                type=types.Type.STRING,
                description="The account ID whose transaction history is requested."
            )
        },
        required=["account_id"]
    )
)


# 5. Search banking policies — retrieval will be implemented during RAG.
search_banking_policies_declaration = types.FunctionDeclaration(
    name="search_banking_policies",
    description=(
        "Search uploaded banking policy documents and return relevant "
        "evidence with document names, versions, effective dates, "
        "page numbers and citation metadata."
    ),
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "question": types.Schema(
                type=types.Type.STRING,
                description="The policy-related question to search for."
            )
        },
        required=["question"]
    )
)


investigate_delayed_payments_declaration = types.FunctionDeclaration(
    name="investigate_delayed_payments",
    description=(
        "Investigate currently PENDING transactions whose creation time "
        "is older than the specified number of hours and whose amount "
        "meets the minimum threshold. Returns the total matching count, "
        "total amount, and oldest matching transactions. "
        "Note: age is calculated from transaction creation time, "
        "not from the time its status changed to PENDING."
    ),
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "min_amount": types.Schema(
                type=types.Type.NUMBER,
                description="Minimum transaction amount in INR."
            ),
            "hours_pending": types.Schema(
                type=types.Type.INTEGER,
                description="Minimum transaction age in hours."
            ),
            "limit": types.Schema(
                type=types.Type.INTEGER,
                description="Maximum number of transaction details to return. Defaults to 20."
            )
        },
        required=["min_amount", "hours_pending"]
    )
)

tools = [
    types.Tool(
        function_declarations=[
            get_transactions_declaration,
            get_pending_transactions_declaration,
            get_transaction_summary_declaration,
            get_transaction_history_declaration,
            search_banking_policies_declaration,
            investigate_delayed_payments_declaration
        ]
    )
]


def generate_response(prompt: str):
    response = client.models.generate_content(
        model=settings["MODEL_NAME"],
        contents=prompt,
        config=types.GenerateContentConfig(tools=tools)
    )
    return response



def generate_final_response(
    prompt: str,
    initial_response,
    function_name: str,
    tool_result
):
    function_response = types.Part.from_function_response(
        name=function_name,
        response={"result": tool_result}
    )

    grounding_instruction = """
    1. Answer policy questions using only the retrieved evidence.
    2. Do not invent policy rules, dates, thresholds or procedures.
    3. Cite the document name, version and page number for factual claims.
    4. If evidence is insufficient, explicitly say so.
    5. Clearly distinguish retrieved facts from interpretation.
    6. Never guess citation details.
    7. The requested tool has already been executed.
       Do not request another tool call. Generate the final answer.
    """

    response = client.models.generate_content(
        model=settings["MODEL_NAME"],
        contents=[
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=prompt)]
            ),
            initial_response.candidates[0].content,
            types.Content(
                role="user",
                parts=[
                    function_response,
                    types.Part.from_text(text=grounding_instruction)
                ]
            )
        ]
    )

    print("Gemini final response:", response)
    print("Gemini response text:", response.text)

    return response.text
