# LangChain Project Structure \- File Objectives

This document describes the purpose of every module and script inside the `src` directory. It serves as a roadmap for the complete LangChain learning journey.

---

# 01\_llms

### openai\_chat\_model.py

Demonstrates how to create and interact with OpenAI chat models using LangChain.

### gemini\_chat\_model.py

Demonstrates how to create and interact with Google's Gemini chat models using LangChain.

### anthropic\_chat\_model.py

Demonstrates how to use Anthropic Claude models through LangChain.

### local\_models.py

Shows how to work with locally hosted language models such as Ollama instead of cloud-based APIs.

### model\_parameters.py

Explains the commonly used LLM parameters such as Temperature, Max Tokens, Top-P, Frequency Penalty, Presence Penalty and Stop Sequences, along with their effect on model behavior.

---

# 02\_prompts

### src/02\_prompts/prompt\_template.py

Introduces PromptTemplate and demonstrates how to create reusable prompts with dynamic variables.

### src/02\_prompts/chat\_prompt\_template.py

Explains ChatPromptTemplate and how to structure prompts using System, Human and AI messages.

### src/02\_prompts/one\_shot\_prompt.py

Demonstrates One-Shot Prompting where the model is guided using a single example.

### src/02\_prompts/few\_shot\_prompt.py

Demonstrates Few-Shot Prompting by providing multiple examples before asking the model to perform a task.

### src/02\_prompts/chain\_of\_thought.py

Introduces Chain-of-Thought Prompting and explains how reasoning improves complex problem solving.

### src/02\_prompts/partial\_prompt.py

Shows how to partially fill prompt variables while leaving the remaining values dynamic.

### src/02\_prompts/messages\_placeholder.py

Demonstrates how to insert conversation history dynamically into ChatPromptTemplate.

---

# 03\_output\_parsers

### structured\_output.py

Introduces Structured Output and demonstrates how LLM responses can follow predefined schemas.

### pydantic\_parser.py

Shows how to validate and parse LLM outputs using Pydantic models.

### json\_output\_parser.py

Demonstrates how to generate and parse JSON responses from an LLM.

### csv\_output\_parser.py

Shows how structured tabular information can be generated and parsed as CSV.

### output\_fixing\_parser.py

Demonstrates how malformed model outputs can be automatically corrected before parsing.

---

# 04\_chains

### sequential\_chain.py

Demonstrates workflows where multiple LangChain components execute one after another.

### parallel\_chain.py

Shows how multiple tasks can execute simultaneously using parallel execution.

### router\_chain.py

Demonstrates how different inputs can be routed to different prompts or workflows.

### custom\_chain.py

Builds a custom multi-step workflow by combining multiple LangChain components together.

---

# 05\_memory

### chat\_history.py

Introduces chat message history and explains how conversation messages are stored.

### conversation\_buffer\_memory.py

Demonstrates memory that stores the complete conversation.

### conversation\_buffer\_window.py

Shows how only the most recent conversation messages are retained.

### conversation\_token\_buffer.py

Demonstrates token-based memory management where history is limited using token count instead of message count.

### conversation\_summary\_memory.py

Shows how older conversations are summarized to reduce token usage while preserving context.

---

# 06\_runnables

### runnable\_sequence.py

Introduces RunnableSequence for building sequential LangChain pipelines.

### runnable\_parallel.py

Demonstrates RunnableParallel for executing multiple branches simultaneously.

### runnable\_lambda.py

Shows how ordinary Python functions can become LangChain Runnables.

### runnable\_branch.py

Demonstrates conditional execution where different workflows run based on input conditions.

### runnable\_passthrough.py

Shows how original inputs can be passed through a pipeline while additional processing is performed.

---

# 07\_document\_loaders

src/07\_document\_loaders/directory\_loader.py

### text\_loader.py

Demonstrates loading plain text documents into LangChain.

### pdf\_loader.py

Shows how to read PDF documents for RAG applications.

### csv\_loader.py

Demonstrates loading structured CSV data.

### web\_loader.py

Shows how web pages can be loaded as LangChain documents.

### directory\_loader.py

Demonstrates loading multiple documents automatically from a directory.

---

# 08\_text\_splitters

### recursive\_splitter.py

Introduces RecursiveCharacterTextSplitter and explains why it is the most commonly used splitter.

### character\_splitter.py

Demonstrates character-based chunking.

### token\_splitter.py

Shows token-aware chunking based on LLM context windows.

### markdown\_splitter.py

Demonstrates splitting Markdown documents while preserving document structure.

---

src/09\_embeddings\_vectorstores/similarity\_search.py

# 09\_embeddings\_vectorstores

### embeddings.py

Introduces embeddings and demonstrates how text is converted into vector representations.

### chroma\_vectorstore.py

Shows how to create and query a Chroma vector database.

### faiss\_vectorstore.py

Demonstrates local vector storage and similarity search using FAISS.

### similarity\_search.py

Explains similarity search and demonstrates retrieving the most semantically relevant document chunks.

---

# 10\_retrievers

src/10\_retrievers/parent\_document\_retriever.py

### vector\_retriever.py

Introduces the basic vector store retriever used in most RAG applications.

### mmr\_retriever.py

Demonstrates Maximum Marginal Relevance retrieval for improving result diversity.

### multi\_query\_retriever.py

Shows how multiple automatically generated search queries improve document retrieval.

### contextual\_compression.py

Demonstrates reducing retrieved content by keeping only the most relevant information.

### parent\_document\_retriever.py

Shows how retrieval occurs on smaller chunks while returning larger parent documents for improved context.

---

# 11\_tool\_calling

### basic\_tool.py

Introduces the concept of tools and demonstrates creating simple callable tools.

### tool\_decorator.py

Shows how Python functions can be converted into LangChain tools using decorators.

### structured\_tool.py

Demonstrates creating tools with structured and validated input parameters.

### tool\_binding.py

Shows how tools are attached to an LLM so the model can decide when to invoke them.

---

# 12\_projects

### Project Folder

Contains complete end-to-end applications that combine multiple LangChain concepts learned throughout the course, such as chatbots, RAG systems, document question answering, and tool-calling assistants.