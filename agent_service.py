import os
from openai import OpenAI
import json
import tool_service
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

tools = [
    {
        "type": "function",
        "function": {
            "name": "tools_add_task",
            "description": "Add a new task",
            "parameters": {
                "type": "object",
                "properties": {
                    "code": {"type": "integer"},
                    "title": {"type": "string"},
                    "status": {"type": "string"},
                    "start_date": {"type": "string"},
                    "end_date": {"type": "string"}
                },
                "required": ["title"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "tools_update_task",
            "description": "Update an existing task",
             "parameters": {
                "type": "object",
                "properties": {
                    "code": {"type": "integer"},
                    "title": {"type": "string"},
                    "status": {"type": "string"},
                    "start_date": {"type": "string"},
                    "end_date": {"type": "string"}
                }
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "tools_get_tasks",
            "description": "Get tasks with optional filters",
             "parameters": {
                "type": "object",
                "properties": {
                    "code": {"type": "integer"},
                    "title": {"type": "string"},
                    "status": {"type": "string"},
                    "start_date": {"type": "string"},
                    "end_date": {"type": "string"}
                }
            }
        }
    },
{
        "type": "function",
        "function": {
            "name": "tools_delete_task",
            "description": "Delete an existing task",
             "parameters": {
                "type": "object",
                "properties": {
                    "code": {"type": "integer"},
                    "title": {"type": "string"},
                    "status": {"type": "string"},
                    "start_date": {"type": "string"},
                    "end_date": {"type": "string"}
                }
            }
        }
    }
   
]





def agent(query):
    response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a task management agent. Choose the correct function."},
        {"role": "user", "content": query}
    ],
    tools=tools,
    tool_choice="auto"
    )
    message = response.choices[0].message
    if(message.tool_calls):
        tool_call = message.tool_calls[0]
        function_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)

        result=""
        if function_name == "tools_add_task":
            result = tool_service.tools_add_task(arguments)
        elif function_name == "tools_update_task":
            task_code = arguments.get('code')
            if task_code is not None:
                result = tool_service.tools_update_task(task_code, arguments)
            else:
                result = "System Error: Missing task code. Ask the user to provide the task code."
        elif function_name == "tools_get_tasks":
            result = tool_service.tools_get_tasks(arguments)
        elif function_name == "tools_delete_task":
            task_code = arguments.get('code')
            if task_code is not None:
                result = tool_service.tools_delete_task(task_code)
            else:
                # במקום לקרוס, אנחנו מנחים את המודל לבקש ממך את הקוד
                result = "System Error: Missing task code. Tell the user you need the task code to delete it."


        final_response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Write a friendly response to the user"},
                {"role": "user", "content": query},
                {"role": "assistant", "content": f"Result: {result}"}
            ]
        )
        return final_response.choices[0].message.content
    else:
        return message.content
    