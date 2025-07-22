from langchain.chat_models import init_chat_model

model = init_chat_model("llama3-8b-8192", model_provider="groq")

from langchain_core.messages import HumanMessage

response = model.invoke([HumanMessage(content="Hi! I'm Bob")])

#print the response
print(response)

response2 = model.invoke([HumanMessage(content="What's my name?")])

print(response2)