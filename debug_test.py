import json
from app.chat_service import run_openai_chat2
from app.systum_prompt import system_prompt
# Simple test message
# messages = [
#     {"role": "system", "content": system_prompt},
#     {"role": "user", "content": "my shopping list is  tomato, garlic, onion, gajar, add ingirdiants for gajar ka halwa for 4 people"}
# ]
# result = run_openai_chat2(messages)
# with open("result1.json", "w") as f:
#     json.dump(result, f)


# messages = [
#     {"role": "system", "content": system_prompt},
#     {"role": "user", "content": " i want to buy  samsung  tv  i just want the location of it  "}
# ]
# result = run_openai_chat2(messages)
# with open("result2.json", "w") as f:
#     json.dump(result, f)


messages = []
with open("result3.json", "r") as f:
    messages = json.load(f)

messages.append({"role": "user", "content": " wats difrence between first 2?"})
result = run_openai_chat2(messages)
with open("result4.json", "w") as f:
    json.dump(result, f)







