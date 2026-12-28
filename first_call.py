import anthropic
from dotenv import load_dotenv

load_dotenv() # reads .env into the environment
client = anthropic.Anthropic() #uses ANTHROPIC_API_KEY

message = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=2048,
    messages=[{"role":"user","content":"What is an API Key? One Sentence."}],
)

print(message.content[0].text)
print("stop_reason:", message.stop_reason)
print("usage:", message.usage.input_tokens, "in,", message.usage.output_tokens, "out")
print("id:", message.id)