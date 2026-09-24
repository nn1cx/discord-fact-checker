from xai_sdk import Client
from xai_sdk.chat import user
import keys

key = keys.ai_key()
client = Client(api_key=key)


async def factChecker(message):
    chat = client.chat.create(
        model="grok-4"

        )

    if (message == "$factcheck"):
        return "There is nothing to fact-check. Please type '$factcheck' and type the info you want to fact-check."
    else:
        newMessage = message[len("$factcheck"):].strip()
        print("Fact-checking '" + newMessage + "'...")
        chat.append(user("Fact-check this info, disregarding '$factcheck'. Keep your response under 2000 characters. Only respond to things after this sentence. " + message))

        response = chat.sample()
        print("Fact-check completed.")
        return response.content
