# some code was yoinked from the Azure documentation, because i'm too stupid to write code by myself

import os
from openai import OpenAI

print('-' * os.get_terminal_size()[0])

print("WELCOME TO COD AGENT")
print("(YES IT IS NAMED LIKE THAT ON PURPOSE PLEASE DEAL WITH IT)")


client = OpenAI(
    api_key = input(),
    base_url = "https://hakenfoundryproject-resource.services.ai.azure.com/api/projects/hakenfoundryproject/openai/v1/responses",
)

#while True:
response = client.responses.create(
            model = "gpt-chat-latest",
            input = "Testing..."
    )
print(response)
