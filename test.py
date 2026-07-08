from agent_service import agent

# בדיקה פשוטה - הוספת משימה
query = "Add a new task called 'לסיים פרויקט' with status open and end date 2026-02-20"

response = agent(query)
print(response)
