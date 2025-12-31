from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama
from langchain_classic.memory import ConversationBufferWindowMemory
from langchain_classic.chains import LLMChain


import streamlit as st

#Prompt Template

prompt = ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistant. Please respond to user queries."),
        ("user","Question:{question}")
    ]
)

#streamlit framework

st.title("Simple Chatbot")
input_text = st.text_input("Search the topic you want! ")

#ollama : mistral llm
llm = Ollama(model="mistral")
output_parser = StrOutputParser()

if "memory" not in st.session_state:
    st.session_state.memory = ConversationBufferWindowMemory(return_messages=True)
memory = st.session_state.memory
chain = LLMChain(llm=llm,prompt=prompt, memory=memory)


if input_text:
    raw_ouput = chain.run({"question":input_text})
    final_output = output_parser.parse(raw_ouput)
    st.write(final_output)

    st.write("------ Chat History -------")
    for h in memory.buffer:
        st.write(f"{h.type} : {h.content}")
    