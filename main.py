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
                  You need to be concise, use up to 100 tokens for each response. Always finish with the phrase 'STAY HARD'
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
    prompt = prompt_template.invoke(state, max_tokens=256)
    response = model.invoke(prompt)
    return {"messages": response}


workflow.add_edge(START, "model")
workflow.add_node("model", call_model)

memory = MemorySaver()
app = workflow.compile(checkpointer=memory)

config = {"configurable": {"thread_id": "abc345", "max_tokens": 100}}

# List of user questions/messages
user_queries = [
    "Hi, I am Kostas. I want to build some big muscles ",
]

# Start with an empty message history
messages = []

for query in user_queries:
    messages.append(HumanMessage(query))
    output = app.invoke({"messages": messages}, config)
    # Add the LLM's response to the conversation history
    messages.append(output["messages"][-1])
    # Print the latest response
    output["messages"][-1].pretty_print()# List of user questions/messages
