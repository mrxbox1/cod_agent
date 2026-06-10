# some code was yoinked from the Azure documentation, because i'm too stupid to write code by myself

import os
import sys
from openai import OpenAI



FORBIDDEN = ['[F_START]', '[F_END]']



def snip():
    print('-' * os.get_terminal_size()[0])



if __name__ == '__main__':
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
                input = f"User input is as follows: {input('> ')}\nConversation must be short and direct.\nCurrent file to be written to must be referenced in format '@[FILE_NAME].[FILE_EXTENSION]', without quotes.\nMark beginning of file with line '[F_START]', no quotes.\nMark end of file with line '[F_END]', no quotes."
        )

    response_str = response.output_text.split('\n')
    response_prettified = ""

    in_file = False
    current_file = '@UNSET'
    file_contents = {}

    for line in response_str:
        if line.startswith('@'): current_file = line

        if line == '[F_START]':
            in_file = True
            file_contents[current_file] = []
        if line == '[F_END]':
            in_file = False
        
        if line not in FORBIDDEN:
            if in_file:
                file_contents[current_file].append(line)
            else:
                response_prettified += line + '\n'

    print(response_prettified)
    print(file_contents)
