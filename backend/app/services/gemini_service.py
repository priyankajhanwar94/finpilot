# Communicate with Gemini

from google import genai
from app.core.config import settings
from google.genai import types

client = genai.Client(
    api_key=settings["API_KEY"]
)
get_transactions_declaration = types.FunctionDeclaration(
    name="get_transactions",
    description="Fetch banking transactions using optional filters.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "status": types.Schema(
                type=types.Type.STRING,
                description="Transaction status, such as PENDING, SUCCESS or FAILED."
            ),
            "min_amount": types.Schema(
                type=types.Type.NUMBER,
                description="Minimum transaction amount."
            ),
            "limit": types.Schema(
                type=types.Type.INTEGER,
                description="Maximum number of transactions to return."
            )
        }
    )
)

tools = [
    types.Tool(
        function_declarations=[get_transactions_declaration]
    )
]
def generate_response(prompt: str) -> str:
    response = client.models.generate_content(
        model=settings["MODEL_NAME"],
        contents=prompt,
        config=types.GenerateContentConfig(
                tools=tools
                )
    )

    return response

def generate_final_response(prompt: str, initial_response, function_name: str, tool_result):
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
        config=types.GenerateContentConfig(
            tools=tools
        )
    )

    return response.text
