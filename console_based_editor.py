import re


'''? command / help information: 1command, 1 function'''
def display_info():
    '''Display information about commands available in the editor.
    No input required.
    No output.
    '''
    print(
        '? - display this help info\n'
        '. - toggle row cusor on and off\n'
        'h - move cursor left\n'
        'l - move_up_down - move cursor right\n'
        '^ - move cursor to beginning of the line\n'
        '$ - move cursor to end of the line\n'
        'w - move cursor to beginning of next word\n'
        'b - move cursor to beginning of current or previous word\n'
        'e - move cursor to end of the word\n'
        'i - insert <text> before cursor\n'
        'a - append <text> after cursor\n'
        'I - insert <text> from beginning\n'
        'A - append <text> at the end\n'
        'x - delete character at cursor\n'
        'X - delete character before cursor\n'
        'dw - delete to start of next word\n'
        'de - delete to end of next word\n'
        'db - delete to start of current or previous word\n'
        'dc - delete whitespaces or entire word at cursor\n'
        'sw - swap word at cursor with next word\n'
        'sb - swap word at cursor with previous word\n'
        '; - toggle line cursor on and off\n'
        'j - move cursor up\n'
        'k - move cursor down\n'
        'o - insert empty line below\n'
        'O - insert empty line above\n'
        'dd - delete line\n'
        'K - move line dowm\n'
        'J - move line up\n'
        'Line_No. - jump to specific line, first character\n'
        'v - view editor content\n'
        'q - quit program'
    )


'''Row and line printers: N/A command, 2 functions'''
def row_printer(content, row_cursor, row_pointer):
    '''Print editor content with or without cursor.
    Input editor content, a boolean value indicating whether the cursor is on or off and cursor position.
    Output editor content with cursor printed according to its status
    '''
    if row_cursor == True:
        return content[: row_pointer] + "\033[42m" + content[row_pointer : row_pointer + 1] + "\033[0m" + content[row_pointer + 1 :]
    else:
        return content

def line_printer(content, line_cursor, line_pointer, row_cursor, row_pointer):
    '''Print editor content with or without cursor.
    Input editor content, a boolean value indicating whether the cursor is on or off and cursor position.
    Output editor content with cursor printed according to its status
    '''
    for idx in range(len(content)):
            if idx == line_pointer and line_cursor == True:
                print("*" + row_printer(content[idx], row_cursor, row_pointer))
            elif idx == line_pointer and line_cursor == False:
                print(" " + row_printer(content[idx], row_cursor, row_pointer))
            else:
                print(" " + content[idx])


'''h,l,^,$,w,b commands / Row_cursor motion: 6 commands, 6 functions, 1 dictionary data base'''
def move_left(content, pointer):
    '''Move cursor one step to the left.
    Input editor content and cursor position. Return new cursor position.
    '''
    if pointer > 0:
        pointer -= 1
    return pointer

def move_right(content, pointer):
    '''Move cursor one step to the right.
    Input editor content and cursor position. Return new cursor position.
    '''
    if pointer < len(content) - 1:
        pointer += 1
    return pointer

def move_beginning_line(content, pointer):
    '''Move cursor to the beginning of the line.
    Input editor content and cursor position. Return new cursor position.
    '''
    if pointer >= 1:
        pointer = 0
    return pointer

def move_end_line(content, pointer):
    '''Move cursor to the end of the line.
    Input editor content and cursor position. Return new cursor position.
    ''' 
    return len(content) - 1

def move_beginning_nextword(content, pointer):
    '''Move cursor to the beginning of the next word or the end of the line if there is no next word.
    Input editor content and cursor position. Return new cursor position.
    '''
    match = re.search(r' +(\S)', content[pointer :])
    if match:
        return pointer + match.end() - 1
    else:
        return move_end_line(content, pointer)

def move_beginning_previous(content, pointer):
    '''Move cursor to the beginning of the current or previous word. 
    Move cursor to the beginning of the line if there is no previous word.
    Input editor content and cursor position. Return new cursor position.
    '''
    match = re.search(r'\S+', ''.join(reversed(content[: pointer])))
    if match:
        return pointer - match.end()
    else:
        return move_beginning_line(content, pointer)

def move_end_word(content, pointer):
    '''Move cursor to the end of the current or next word. 
    Move cursor to the end of the line if there is no next word.
    Input editor content and cursor position. Return new cursor position.
    '''
    match = re.search(r'\S+', content[pointer + 1 :])
    if match:
        return pointer + match.end()
    else:
        return move_end_line(content, pointer)

cursor_motion_commands = {
                "h": move_left,
                "l": move_right,
                "^": move_beginning_line,
                "$": move_end_line,
                "w": move_beginning_nextword,
                "b": move_beginning_previous,
                "e": move_end_word,
                }


'''i, a, I, A commands / Insert text: 4 commands, 2 functions '''
def text_insert_commands(content, pointer, command):
    '''Matching insert/append commands to the respective ranges where text should be inserted.
    Input editor content, cursor position and command name. 
    Return list containing range of characters where text should be inserted and whether cursor should be moved to the end of the inserted text.
    '''
    match command:
        case "i":
            if pointer == -1:
                pointer=0
            return  [pointer, False] 
        case "a":
            return  [pointer+1, True]
        case "I":
            return  [0, False]
        case "A":
            return  [len(content), True]

def insert_append_words(content, pointer, text, ranges):
    '''Insert/Append words into the editor content.
    Input editor content, cursor position, text to be inserted and range of characters where text should be inserted. 
    Return updated editor content and new cursor position.
    '''
    if ranges[1]:
        pointer = len(content[: ranges[0]] + text)-1
    return content[: ranges[0]] + text + content[ranges[0]:], pointer


'''x, X, dw, de, db, dc commands / Delete text: 6 commands, 4 functions'''
def delete_commands(content,pointer,command):
    '''Matching delete commands to the respective ranges to be deleted.
    Input editor content, cursor position and command name. 
    Return list containing range of characters to be deleted.
    '''
    match command:
        case "x":
                return [pointer, pointer + 1]
        case "X": 
            if pointer == 0:
                return  [pointer, pointer]
            else:
                return [pointer - 1, pointer]
        case "dw":
                return delete_next_word(content, pointer)
        case "de":
                return [pointer, move_end_word(content, pointer) + 1]
        case "db":
                return [move_beginning_previous(content, pointer), pointer + 1]
        case "dc":
                return delete_whitespace_word(content, pointer)

def delete_next_word(content, pointer):
    '''Finding the ranges to be deleted in the case of deleting next word.
    Input editor content and cursor position. Return list containing range of characters to be deleted.
    '''
    match = move_beginning_nextword(content, pointer)
    if content[match] != " " and content[match - 1] == " " and match > pointer:
        return [pointer, match]
    else:
        return [pointer, match+1]
       
def delete_whitespace_word(content, pointer):
    '''Finding the ranges to be deleted in the case of deleting whitespaces or entire word.
    Input editor content and cursor position. Return list containing range of characters to be deleted.
    '''
    if content[pointer] == " ":
        match1 = re.search(r' +$', content[: pointer+1])
        match2 = re.search(r'^ +', content[pointer:])
        return [match1.start(), pointer + match2.end()]
    else:
        match1 = re.search(r'\S+$', content[: pointer+1])
        match2 = re.search(r'^\S+', content[pointer:])
        return[match1.start(), pointer + match2.end()]

def delete_content(content, ranges):
    '''Delete the given range of characters from the editor content.
    Input editor content and range of characters to be deleted. Return updated editor content and new cursor position.
    '''
    if ranges[1] == len(content):
        pointer = ranges[0] - 1
    else:
        pointer = ranges[0]
    return content[: ranges[0]] + content[ranges[1] :], pointer


"sw,sb commands / swap words: 2 commands, 2 functions, 1 dictionary data base"
def swap_next_word(content, pointer):
    '''Swap the currernt word with the next word.
    Input editor content and cursor position. Return updated editor content and new cursor position.
    '''
    if content[pointer] != " ":
        ranges = delete_whitespace_word(content, pointer)
        range1 = move_beginning_nextword(content, pointer)
        range2 = move_end_word(content, ranges[1])
        if content[range1] != " " and content[range1 - 1] == " ":
            content = content[: ranges[0]] + content[range1 : range2 + 1] + content[ranges[1] : range1] + content[ranges[0] : ranges[1]] + content[range2 + 1 :]
            pointer = len(content[ranges[1] : range2 + 1]) + pointer
    return content, pointer

def swap_previous_word(content, pointer):
    '''Swap the currernt word with the previous word.
    Input editor content and cursor position. Return updated editor content and new cursor position.
    '''
    if content[pointer] != " ":
        ranges = delete_whitespace_word(content, pointer)
        range1 = move_beginning_previous(content, ranges[0])
        range2 = delete_whitespace_word(content, range1)[1]-1
        if range2 < ranges[0] and content[range2] != " " and content[range2 + 1] == " ":
            content = content[: range1] + content[ranges[0] : ranges[1]] + content[range2 + 1 : ranges[0]] + content[range1 : range2 + 1] + content[ranges[1] :]
            pointer = pointer-len(content[range1 : ranges[0]])
    return content, pointer

swap_word_commands = {
                "sw": swap_next_word,
                "sb": swap_previous_word,
                }


'''j, k, o, O, dd, K, J, Line_No. commands / multi-line commands: 8 commands, 7 functions'''
def multi_line_commands(content, line_pointer, row_pointer, command):
    match command:
        case "j":
            return move_up_down(content, line_pointer, row_pointer, move_left)
        case "k":
            return move_up_down(content, line_pointer, row_pointer, move_right)
        case "o":
            return insert_empty_line(content, line_pointer, move_right)
        case "O":
            return insert_empty_line(content, line_pointer, move_left)
        case "dd":
            return delete_line(content, line_pointer, row_pointer)
        case "K":
            return swap_line_down(content, line_pointer, row_pointer)
        case "J":
            return swap_line_up(content, line_pointer, row_pointer)
        case _:
            return move_to_specific_line(content, int(command))

def move_up_down(content, line_pointer, row_pointer, up_or_down):
    '''Move cursor to the line above or below.
    Input row cursor position, line cursor position and up_or_down fucntion. Return new cursor positions.
    '''
    new_line_pointer=up_or_down(content, line_pointer)
    if row_pointer == -1:
        row_pointer = 0
    if len(content[new_line_pointer])-1 < row_pointer:
        row_pointer = len(content[new_line_pointer])-1
    return content, new_line_pointer, row_pointer

def insert_empty_line(content, line_pointer, above_or_below):
    '''Insert an empty line before or after the current line.
    Input editor content, cursor position and up_or_below function.
    Return updated editor content and new cursor position.
    '''
    if above_or_below == move_left:
        content.insert(line_pointer, "")   
    else:
        content.insert(line_pointer + 1, "")
        line_pointer += 1
    return content, line_pointer, -1

def delete_line(content, line_pointer, row_pointer):
    '''Delete the current line from the editor content.
    Input editor content and cursor position. Return updated editor content and new cursor position.
    '''
    if line_pointer == len(content) - 1:
        content, line_pointer, row_pointer = move_up_down(content, line_pointer, row_pointer, move_left)
        if len(content) == 1:
            content = [""]
            row_pointer = -1
        return content[: line_pointer + 1], line_pointer, row_pointer
    else:
        content, no_use_line_pointer, row_pointer = move_up_down(content, line_pointer, row_pointer, move_right)
        return content[: line_pointer] + content[line_pointer + 1:], line_pointer, row_pointer

def swap_line_down(content, line_pointer, row_pointer):
    '''Swap the current line with the line below it.
    Input editor content and cursor position. Return updated editor content and new cursor position.
    '''
    if line_pointer == len(content) - 1:
        return content, line_pointer, row_pointer
    else:
        content[line_pointer], content[line_pointer + 1] = content[line_pointer + 1], content[line_pointer]
        return content, line_pointer + 1, row_pointer
    
def swap_line_up(content, line_pointer, row_pointer):
    '''Swap the current line with the line above it.
    Input editor content and cursor position. Return updated editor content and new cursor position.
    '''
    if line_pointer <= 0:
        return content, line_pointer, row_pointer
    else:
        content[line_pointer], content[line_pointer - 1] = content[line_pointer - 1], content[line_pointer]
        return content, line_pointer - 1, row_pointer

def move_to_specific_line(content, Line_No):
    '''Move cursor to the specific line.
    Input editor content, cursor position and line number. Return new cursor position.
    '''
    if Line_No <= 0:
        return False
    line_pointer = Line_No - 1 if Line_No <= len(content) else len(content) - 1
    row_pointer = 0 if len(content[line_pointer]) >= 1 else -1
    return content, line_pointer, row_pointer


'''Main Function'''
def main():
    content = [""]  # This denotes editor content. "" means empty content.
    row_cursor = True  # This denotes row cursor status. True means cursor is on.
    row_pointer = -1  # This denotes row cursor position. -1 means empty content.
    line_cursor = False # This denotes line cursor status. False means cursor is off.
    line_pointer = 0 # This denotes line cursor position. 0 means empty content.
    while True:  # Recursively prompts user for commands.
        command = input(">")
        try:
            if command == "q":  # Exit the program.
                break

            elif command == "?": # Display help message.
                display_info()
                continue

            elif command == ".": # Toggle row cursor status.
                row_cursor = not row_cursor

            elif command == ";":  # Toggle line cursor status.
                line_cursor = not line_cursor

            elif command in cursor_motion_commands:  # Row_cursor motion operations.
                row_pointer = cursor_motion_commands[command](content[line_pointer], row_pointer)

            elif command[0] in ["i", "a", "I", "A"] and len(command) > 1:  # Insert or append texts.
                ranges = text_insert_commands(content[line_pointer], row_pointer, command[0])
                content[line_pointer], row_pointer = insert_append_words(content[line_pointer], ranges[0], command[1 :], ranges)

            elif command in ["x", "X","dw","de","db","dc"]:  # Delete texts.
                ranges = delete_commands(content[line_pointer], row_pointer, command)
                content[line_pointer], row_pointer = delete_content(content[line_pointer], ranges)

            elif command in swap_word_commands:  # Swap words.
                content[line_pointer], row_pointer = swap_word_commands[command](content[line_pointer], row_pointer)

            elif command in ["j", "k", "O", "o", "dd", "K", "J"] or command.isdigit() == True:  # Multi-line operations.
                content, line_pointer, row_pointer = multi_line_commands(content, line_pointer, row_pointer, command)
            elif command == "v":  # View editor content.
                pass
            else:  # Invalid command.
                continue

            line_printer(content, line_cursor, line_pointer, row_cursor, row_pointer)

        except:
            continue


if __name__ == "__main__":
    main()