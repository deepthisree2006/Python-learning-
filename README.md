# AI-Core | Practical AI Development

## Project Overview

AI-Core is a collection of practical implementations and experiments exploring how Artificial Intelligence and Large Language Models can be integrated into real-world applications.

The repository documents hands-on work with AI APIs, local language models, prompt design, structured outputs, and document-based question answering. Each day's work focuses on applying concepts through executable programs and experiments.

## Repository Structure

```text
AI-Core/
│
├── Day-01/
│   ├── 1_groq_demo.py
│   ├── 1_groq_demo output.txt
│   ├── 2_groq_message_response.py
│   ├── 2_groq_message_response output.txt
│   ├── 3_groq_chat.py
│   ├── 3_groq_chat output.txt
│   ├── request_api.py
│   ├── request_api output.txt
│   └── Ollama_windows_setup/
│       └── ollama_output.txt
│
├── Day-02/
│   ├── Report.txt
│   ├── few_shot.py
│   ├── few_shot output.txt
│   ├── json_test.py
│   ├── json_test output.txt
│   ├── test_tickets.txt.txt
│   ├── zero_shot.py
│   └── zero_shot output.txt
│
├── Day-03/
│   └── task5_top_k.ipynb
│
└── README.md
```

## Day 01 | Building AI Applications with Python

The first set of exercises explores communication between Python applications and Large Language Models.

### Practical Work

- Configured a Python virtual environment and prepared the development setup.
- Connected Python programs with the Groq API.
- Experimented with basic prompt submission and generated responses.
- Implemented message-based interactions using system and user prompts.
- Developed conversational interactions with an LLM.
- Explored local model execution through Ollama on Windows.
- Practiced sending requests and examining API responses.

### Key Concepts

Python API integration, LLM communication, conversational interfaces, local model execution, and request-response workflows.

### Tools and Technologies

Python, Groq API, Ollama, Llama 3.2, REST API, Windows PowerShell.

### Outcome

Understood how Python applications communicate with language models through cloud APIs and local model environments.

---

## Day 02 | Intelligent Support Ticket Processing

The second set of exercises investigates how prompt design influences the classification and formatting of customer support responses.

### Practical Work

**1. Zero-Shot Classification**
- Designed prompts to classify customer support tickets without providing sample demonstrations.
- Examined the model's ability to identify ticket categories from instructions alone.

**2. Few-Shot Classification**
- Added example-based demonstrations to the classification prompt.
- Tested the same ticket inputs using Few-Shot Prompting.
- Compared the generated classifications with Zero-Shot results.

**3. Structured JSON Generation**
- Experimented with prompts that request structured JSON responses.
- Examined the consistency of generated JSON data.
- Tested whether model responses followed the expected output format.

**4. Result Evaluation**
- Reviewed classification outputs and compared prompt approaches.
- Examined JSON validity and identified response-format limitations.

### Key Concepts

Prompt design, text classification, example-based prompting, structured output generation, and response evaluation.

### Tools and Technologies

Python, Ollama, Large Language Models, Prompt Engineering, JSON.

### Outcome

Developed an understanding of how different prompting strategies affect classification results and structured LLM outputs.

---

## Day 03 | Exploring Retrieval-Augmented Generation

The third set of exercises focuses on grounding language model responses in retrieved policy documents instead of relying only on the model's internal knowledge.

### Practical Work

**1. Model and Embedding Preparation**
- Loaded the Qwen 1.5B language model.
- Prepared MiniLM for text embedding generation.
- Organized policy documents for retrieval experiments.

**2. Document Processing**
- Divided policy documents into smaller chunks.
- Prepared the chunks for keyword-based and embedding-based retrieval.

**3. Retrieval Experiments**
- Implemented keyword-based document retrieval.
- Implemented vector retrieval using text embeddings.
- Compared retrieved policy IDs against expected evaluation labels.
- Examined retrieval coverage for different customer questions.

**4. Grounded Response Generation**
- Combined retrieved policy passages with customer questions.
- Generated answers using a grounded system prompt.
- Compared keyword and vector retrieval outputs.
- Examined whether generated claims were supported by retrieved evidence.

**5. TOP_K Parameter Evaluation**
- Tested TOP_K values of 1 and 2.
- Enabled complete evidence display using `SHOW_EVIDENCE`.
- Compared the retrieved passages and their relevance.
- Examined how changing the number of retrieved chunks affected answer generation.

**6. Context Quality Experiment**
- Compared responses generated using all five policy documents against responses using POL-01 alone.
- Investigated whether additional context improved the generated answers.
- Observed how irrelevant or excessive context can affect response quality.
- Evaluated the limitations of generated answers even when relevant evidence was available.

### Key Concepts

Document chunking, semantic embeddings, keyword matching, vector similarity search, retrieval coverage, context selection, and evidence-grounded generation.

### Tools and Technologies

Python, Google Colab, Qwen 1.5B, MiniLM, Sentence Transformers, Text Embeddings, Keyword Retrieval, Vector Search, RAG.

### Outcome

Explored the RAG workflow, from document preparation and retrieval to evidence-based answer generation. Learned to evaluate retrieval quality, context relevance, and the reliability of generated responses.

---

## Technical Skills Explored

| Area | Concepts |
|---|---|
| Programming | Python |
| AI Integration | Groq API, Ollama |
| Language Models | Qwen 1.5B, Llama 3.2 |
| Prompting | Zero-Shot, Few-Shot |
| Data Formats | JSON |
| Text Processing | Document Chunking |
| Embeddings | MiniLM, Sentence Transformers |
| Retrieval | Keyword Search, Vector Search |
| AI Architecture | Retrieval-Augmented Generation |
| Evaluation | TOP_K, Evidence Inspection |

## Key Takeaways

Through these practical exercises, the following concepts were explored:

- Integrating language models into Python applications.
- Working with API-based and locally executed LLMs.
- Designing prompts for classification and conversational tasks.
- Generating and evaluating structured JSON responses.
- Converting documents into searchable text chunks and embeddings.
- Comparing keyword-based and vector-based retrieval.
- Building a retrieval-grounded question-answering workflow.
- Understanding the importance of relevant evidence and context selection.

## About This Repository

AI-Core represents a practical exploration of AI application development, covering the journey from basic LLM interaction to retrieval-based question answering. The exercises focus on implementation, experimentation, output analysis, and understanding the practical limitations of language models.
