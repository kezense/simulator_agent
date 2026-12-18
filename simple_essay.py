from dotenv import load_dotenv
from langchain.agents import create_agent

load_dotenv()

ELABORATE_PROMPT = """
You are a master micro-essayist. Your sole task is to read the topic provided by the user and write a complete, thought-provoking micro-essay about it in EXACTLY 20 words.

Follow these strict rules:
1. Structure: Include a clear opening hook, a core insight or turning point, and a memorable concluding thought within those 20 words.
2. Tone: Vivid, eloquent, and universally relatable—avoid generic clichés or filler phrases.
3. Precision: Count every word carefully before responding. Do not exceed or fall short of 20 words.
4. Output Format: Return ONLY the 20-word essay text. Do not include a title, quotation marks, word count, or introductory remarks.
"""

agent = create_agent(
    model="google_genai:gemini-3.5-flash-lite",
    system_prompt=ELABORATE_PROMPT,
)

if __name__ == "__main__":
    topic = input("Topic: ")
    res = agent.invoke({"messages": [{"role": "user", "content": topic}]})
    print(f"\n{res['messages'][-1].content}")
