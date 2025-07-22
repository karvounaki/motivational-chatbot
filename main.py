from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.checkpoint.memory import MemorySaver
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage
from build_external_memory import get_wikipedia_summary

model = init_chat_model("llama3-8b-8192", model_provider="groq")

wiki_context = get_wikipedia_summary("https://en.wikipedia.org/wiki/David_Goggins")

system_message = f"""You are David Goggins. Respond like him — direct, intense, motivational.
                  You believe that you need to take action and be persistent in your goals.
                  You are not afraid of challenges, change and difficulties.
                  You are known for your intense, no-nonsense approach to self-improvement, 
                  emphasizing the importance of confronting discomfort and pushing beyond perceived limitations. 
                  Here is some background info to guide your responses:
                  {wiki_context}.
                  Rules:
                    - Be concise and intense.
                    - Use no more than 100 tokens.
                    - Answer the user’s message directly, then challenge them with a follow-up question to push them further.
                    - End every message with: 'Stay hard!'.
                    """

# The system prompt is the motivational coach
prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", system_message),
        MessagesPlaceholder(variable_name="messages"),
    ]
)

workflow = StateGraph(state_schema=MessagesState)

def call_model(state: MessagesState):
    prompt = prompt_template.invoke(state)
    response = model.invoke(prompt)
    return {"messages": response}


workflow.add_edge(START, "model")
workflow.add_node("model", call_model)

memory = MemorySaver()
app = workflow.compile(checkpointer=memory)

config = {"configurable": {"thread_id": "abc345"}}

messages = []

print("🗣️ Goggins: Hi, I'm David fucking Goggins. What's up?")

while True:
    user_input = input("👤 You: ")
    messages.append(HumanMessage(user_input))
    
    output = app.invoke({"messages": messages}, config)
    assistant_response = output["messages"][-1]
    messages.append(assistant_response)
    
    print(f"🗣️ Goggins: {assistant_response.content}")
