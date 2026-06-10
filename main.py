# some code was yoinked from the Azure documentation, because i'm too stupid to write code by myself

import os
import sys
from openai import OpenAI

def snip():
    print('-' * os.get_terminal_size()[0])

snip()
print("WELCOME TO COD AGENT")
print("(YES IT IS NAMED LIKE THAT ON PURPOSE PLEASE DEAL WITH IT)")
snip()


client = OpenAI(
    api_key = sys.argv[2],
    base_url = sys.argv[1],
)

#while True:
response = client.responses.create(
            model = "gpt-chat-latest",
            input = f"User input is as follows: {input('> ')}\nConversation must be short and direct.\nCurrent file to be written to must be referenced using '@[FILE_NAME]', without quotes.\nFile contents must be marked with '`' at beginning and end, without quotes."
    )


response_str = response.output_text.split('\n')
code_section = False
response_prettified = ""

for line in response_str:
    if line.startswith('`') or line.endswith('`'): 
        line = line.replace('`', '')
        code_section = not code_section

        if code_section:
            response_prettified += '--- FILE START ---\n'

    response_prettified += line + '\n'

    if not code_section:
        response_prettified += '--- FILE END ---\n'


print(response_prettified)
