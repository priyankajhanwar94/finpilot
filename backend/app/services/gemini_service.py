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
    description="Search uploaded banking policy documents for relevant policy information. This tool is not yet implemented.",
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


tools = [
    types.Tool(
        function_declarations=[
            get_transactions_declaration,
            get_pending_transactions_declaration,
            get_transaction_summary_declaration,
            get_transaction_history_declaration,
            search_banking_policies_declaration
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
                parts=[function_response]
            )
        ],
        config=types.GenerateContentConfig(tools=tools)
    )

    return response.text