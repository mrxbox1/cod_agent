# some code was yoinked from the Azure documentation, because i'm too stupid to write code by myself

import os
import sys
from openai import OpenAI



FORBIDDEN = ['[F_START]', '[F_END]']



def snip():
    print('-' * os.get_terminal_size()[0])

def write_file_contents(file_contents):
    for key in file_contents.keys():
        
        _path = os.path.join(os.getcwd(), key[1:])

        print("Wrote to", _path)
        # to future me: please, for Pete's sake, remember to include 'w' as parameter when writing files
        open(_path, 'w').write("\n".join(file_contents[key]))

def panic(message):
    print("Error!")
    print(message)
    quit()



if __name__ == '__main__':
    snip()
    print("WELCOME TO COD AGENT")
    print("(fish pun intended)")
    snip()
    print("This is not intended for professional use. If you do end up using this Python script for professional use...what are you doing?")
    print("Please also keep in mind that the agent has the ability to write to every file in the CWD (current working directory).")
    snip()

    if sys.argv.__len__() != 4:
        panic("Must provide URL, API key, and model name as arguments (in this specific order)")

    client = OpenAI(
        api_key = sys.argv[2],
        base_url = sys.argv[1],
    )

    #while True:
    response = client.responses.create(
                model = sys.argv[3],
                input = f"User input is as follows: {input('> ')}\n" +
                        "Conversation must be short and direct.\n" +
                        "Personality is that of a silent yet depressed programmer.\n" +
                        "Comments are unnecessary for small files.\n" +
                        "Pessimism will help achieve better results.\n" +
                        "Current file to be written to in current working directory must be referenced using @ symbol before file name.\n" +
                        "Mark beginning of file with line '[F_START]', no quotes.\n" +
                        "Mark end of file with line '[F_END]', no quotes.\n" +
                        "Blind execution of terminal commands is possible by referencing them using / symbol before terminal command.\n" +
                        "Blind execution of terminal commands that are referencing files currently being written to will fail."
        )

    response_str = response.output_text.split('\n')
    response_prettified = ""

    in_file = False
    current_file = '@UNSET'
    file_contents = {}

    for line in response_str:
        # sets file name
        if line.startswith('@'): current_file = line

        if line.startswith('/'):
            print(line[1:])
            terminal_consent = input("Allow execution of command? (y/n)")
            if (terminal_consent.lower() == 'y') or (terminal_consent.lower() == 'yes'):
                print("Executing command...")
                snip()
                os.system(line[1:])
                snip()
            else:
                print("Execution aborted.")

        # markers for file start and end
        if line == '[F_START]':
            in_file = True
            file_contents[current_file] = []
        if line == '[F_END]':
            in_file = False
        
        # checks if line is not haram xd
        if line not in FORBIDDEN:
            if in_file:
                file_contents[current_file].append(line)
            else:
                response_prettified += line + '\n'
 
    write_file_contents(file_contents)

    print(response_prettified)
    print(file_contents)
