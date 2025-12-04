from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
load_dotenv()

# 1. The Model (Swapped for Gemini)
# We'll use 'gemini-1.5-flash' as it's fast and efficient for this.
# take key from env file
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", key=os.getenv("GOOGLE_API_KEY"))

# 2. The Prompt
prompt = ChatPromptTemplate.from_template(
    "Translate the following user text into pirate speak: {text}"
)

# 3. The Output Parser
parser = StrOutputParser()

# 4. The Chain (LCEL)
chain = prompt | model | parser

# 5. Execution
if __name__ == "__main__":
    user_input = "Hello friend, I am looking for the nearest treasure."
    result = chain.invoke({"text": user_input})
    print(result)