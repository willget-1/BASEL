
import time


# Registers setup

#full_test_for_basel

REGISTER_NAMES = ("x", "y", "z", "a", "b", "c", "d")
INSTRUCTION_ARGUMENTS = {
    "ldi": 2,
    "add": 3,
    "sub": 3,
    "multi": 3,
    "divide": 3,
    "mov": 2,
    "print": 1,
    "read": 1,
    "if": 3,
    "doyes": 0,
    "dono": 0,
    "exitdo": 0,
    "stop?": 0,
    "funcx": 0,
    "funcy": 0,
    "funcz": 0,
    "call": 1,
    "recall": 0,
}


funcx = 0
funcy = 0
funcz = 0

x = 0 
y = 0
z = 0
a = 0
b = 0
c = 0
d = 0

doyes_flag = False   # flag for doyes instruction
exitdo_flag = False    # whether execution should skip the dono block
startup_flag = False
loop_mode = False

pc = 0   # program counter

program = []   # array for program instructions
program_line_numbers = []

loop_qty = 0
lq = 0
last_call = None
program_running = False
stop_loop = False
conditional_markers = {}
dono_ends = {}
active_donos = set()


class BaselError(Exception):
    pass

def main():
    global pc
    global program
    global x
    global y
    global z
    global a
    global b
    global c
    global d

    startup_message()


def startup_message():
    global startup_flag


    if not startup_flag:
        print(f"{"":-^80}")
        print(f"{"":-^80}")
        print(f"{"":-^80}")
        print(f"{"":-^80}")
        print(f"{"":-^80}")
        print(f"{"":-^80}")
        print(f"{"BASEL":-^80}")
        print(f"{"VERSION 0.2":-^80}")
        print(f"{"BY WILLIAM GOODNEY":-^80}")
        print(f"{"REFER TO MANUAL FOR USE":-^80}")
        print(f"{"":-^80}")
        print(f"{"":-^80}")
        print(f"{"WILLIAM IS THE BEST":-^80}")
        print(f"{"":-^80}")
        print(f"{"":-^80}")
        print("")
        print("")
        print("")
        print("BASEL:")
        startup_flag = True
        read_terminal()
        return
    read_terminal()
    

def read_terminal():
    global program
    global program_line_numbers
    global pc
    global x
    global y
    global z
    global a
    global b
    global c
    global d

    # Read instructions from terminal
    terminal_in = input("/"
    " ")
    if (terminal_in == "STOP"):
        print(f"{"":-^80}")
        print(f"{"":-^80}")
        print(f"{"":-^80}")
        print(f"{"":-^80}")
        print(f"{"":-^80}")
        print(f"{"":-^80}")
        print(f"{"":-^80}")
        print(f"{"":-^80}")
        print(f"{"":-^80}")
        print(f"{"BASEL":-^80}")
        print(f"{"VERSION 0.2":-^80}")
        print(f"{"BY WILLIAM GOODNEY":-^80}")
        print(f"{"REFER TO MANUAL FOR USE":-^80}")
        print(f"{"":-^80}")
        print(f"{"":-^80}")
        print(f"{"WILLIAM IS THE BEST":-^80}")
        print(f"{"":-^80}")
        print(f"{"":-^80}")
        print("")
        print("")
        print("")
        print("BASEL OUT")
        exit()
    if (terminal_in == "RUN"):
        pc = 0
        run_program()
        return
    if (terminal_in == "RST"):
        global startup_flag
        global funcx
        global funcy
        global funcz
        global last_call
        global loop_mode
        global stop_loop
        startup_flag = False
        pc = 0
        program = []
        program_line_numbers = []
        x = 0
        y = 0
        z = 0
        a = 0
        b = 0
        c = 0
        d = 0
        funcx = 0
        funcy = 0
        funcz = 0
        last_call = None
        loop_mode = False
        stop_loop = False
        main()
        return
    if (terminal_in == "STORE"):
        store()
        return
    if (terminal_in == "LOAD"):
        load()
        return
    if (terminal_in == "MODE"):
        mode()
        return
    if (terminal_in == "LQTY"):
        lqty()
        return
    #if (len(terminal_in.split()) > 1):
     #   print("BASEL ERROR: enter one instruction or operand per line;")
      #  return
    program_line_numbers.append(len(program) + 1)
    program.append(terminal_in)
    read_terminal()


def run_program():
    global pc
    global program_running
    global lq
    global loop_qty
    global loop_mode
    global stop_loop
    global conditional_markers
    global dono_ends
    global active_donos
    global last_call

    if program_running:
        return

    program_running = True
    last_call = None
    stop_loop = False
    active_donos = set()
    try:
        _validate_program()
        if loop_mode:
            try:
                quantity = int(loop_qty)
            except (TypeError, ValueError):
                raise BaselError(f"invalid loop quantity {loop_qty!r}")
            if quantity < 0:
                raise BaselError("loop quantity cannot be negative")
            lq = 0
            while lq < quantity and not stop_loop:
                pc = 0
                while pc < len(program) and not stop_loop:
                    _execute_instruction()
                lq += 1
            pc = 0
            lq = 0
        else:
            while pc < len(program):
                _execute_instruction()
            pc = 0
    except BaselError as error:
        print(f"BASEL ERROR: {error}")
        pc = 0
    except (IndexError, TypeError, ValueError, ZeroDivisionError) as error:
        print(f"BASEL ERROR: {_error_text(pc, str(error))}")
        pc = 0
    finally:
        program_running = False
    main()


def _execute_instruction():
    match program[pc]:
        case "ldi":
            ldi()
        case "add":
            add()
        case "sub":
            sub()
        case "multi":
            multi()
        case "divide":
            divide()
        case "mov":
            mov()
        case "print":
            print_BASEL()
        case "read":
            read()
        case "if":
            com()
        case "doyes":
            doyes()
        case "dono":
            dono()
        case "exitdo":
            exitdo()
        case "stop?":
            stopq()
        case "funcx":
            func_x()
        case "funcy":
            func_y()
        case "funcz":
            func_z()
        case "call":
            call()
        case "recall":
            recall()
        case _:
            raise BaselError(_error_text(pc, f"unknown instruction {program[pc]!r}"))


def _error_text(index, message):
    if program_line_numbers and index < len(program_line_numbers):
        line = program_line_numbers[index]
    else:
        line = index + 1
    instruction = program[index] if 0 <= index < len(program) else "program"
    return f"line {line} ({instruction!r}): {message}"


def _validate_program():
    global conditional_markers
    global dono_ends
    global funcx
    global funcy
    global funcz

    conditional_markers = {}
    dono_ends = {}
    condition_stack = []
    function_locations = {}
    call_sites = []
    index = 0

    while index < len(program):
        instruction = program[index]
        if instruction not in INSTRUCTION_ARGUMENTS:
            raise BaselError(_error_text(index, f"unknown instruction {instruction!r}"))

        argument_count = INSTRUCTION_ARGUMENTS[instruction]
        if index + argument_count >= len(program):
            raise BaselError(_error_text(index, "missing operand"))
        arguments = program[index + 1:index + argument_count + 1]

        register_arguments = {
            "ldi": (1,),
            "add": (0, 1, 2),
            "sub": (0, 1, 2),
            "multi": (0, 1, 2),
            "divide": (0, 1, 2),
            "mov": (0, 1),
            "print": (0,),
            "read": (0,),
            "if": (0, 2),
        }.get(instruction, ())
        for argument_index in register_arguments:
            if arguments[argument_index] not in REGISTER_NAMES:
                raise BaselError(
                    _error_text(index, f"invalid register {arguments[argument_index]!r}")
                )

        if instruction == "if":
            if arguments[1] not in ("=", "!=", "<", ">"):
                raise BaselError(
                    _error_text(index, f"invalid comparison operator {arguments[1]!r}")
                )
            if index + 4 >= len(program) or program[index + 4] != "doyes":
                raise BaselError(_error_text(index, "expected doyes after the condition"))
            condition_stack.append({"if": index, "dono": None})
            index += 5
            continue
        if instruction in ("funcx", "funcy", "funcz"):
            function_locations[instruction] = index

        if instruction == "doyes":
            raise BaselError(_error_text(index, "unexpected doyes marker"))
        if instruction == "dono":
            if not condition_stack:
                raise BaselError(_error_text(index, "dono without a matching if"))
            if condition_stack[-1]["dono"] is not None:
                raise BaselError(_error_text(index, "duplicate dono marker"))
            condition_stack[-1]["dono"] = index
        elif instruction == "exitdo":
            if not condition_stack:
                raise BaselError(_error_text(index, "exitdo without a matching if"))
            block = condition_stack.pop()
            conditional_markers[block["if"]] = (block["dono"], index)
            if block["dono"] is not None:
                dono_ends[block["dono"]] = index
        elif instruction == "call":
            call_sites.append((index, arguments[0]))

        index += argument_count + 1

    if condition_stack:
        block = condition_stack[-1]
        raise BaselError(_error_text(block["if"], "if is missing exitdo"))
    for call_index, function_name in call_sites:
        if function_name not in function_locations:
            raise BaselError(_error_text(call_index, f"function {function_name!r} is not defined"))

    funcx = function_locations.get("funcx", 0)
    funcy = function_locations.get("funcy", 0)
    funcz = function_locations.get("funcz", 0)


#INSTRUCTIONS:


def ldi():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b
    global c
    global d

    num = (program[pc + 1])
    reg = program[pc + 2]
    if reg == "x":
        x = num
    elif reg == "y":
        y = num
    elif reg == "z":
        z = num
    elif reg == "a":
        a = num
    elif reg == "b":
        b = num
    elif reg == "c":
        c = num
    elif reg == "d":
        d = num
    else:
        print("ERROR: E02, Restarting")
        time.sleep(1)
        main()
    pc += 3
    time.sleep(0.05)
    #print("ldi:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b)           #test print 
    run_program()


def _try_number(value):
    if isinstance(value, (int, float)):
        return value
    try:
        number = float(value.strip())
    except ValueError:
        return None
    return int(number) if number.is_integer() else number


def _number(value):
    number = _try_number(value)
    if number is None:
        raise TypeError(f"Expected a number, got {value!r}")
    return number


def _register_value(name):
    match name:
        case "x":
            return x
        case "y":
            return y
        case "z":
            return z
        case "a":
            return a
        case "b":
            return b
        case "c":
            return c
        case "d":
            return d
    raise BaselError(f"invalid register {name!r}")


def _compare(first, operator, second):
    first_number = _try_number(first)
    second_number = _try_number(second)
    if first_number is not None and second_number is not None:
        first, second = first_number, second_number
    else:
        first, second = str(first), str(second)

    match operator:
        case "=":
            return first == second
        case "!=":
            return first != second
        case "<":
            return first < second
        case ">":
            return first > second
    raise BaselError(f"invalid comparison operator {operator!r}")


def add():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b
    global c
    global d

    op1 = 0
    op2 = 0

    

    match program[pc + 1]:
        case "x":
            op1 = x
        case "y":
            op1 = y
        case "z":
            op1 = z
        case "a":
            op1 = a
        case "b":
            op1 = b
        case "c":
            op1 = c
        case "d":
            op1 = d
        case "c":
            op1 = c
        case "d":
            op1 = d
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    match program[pc + 2]:
        case "x":
            op2 = x
        case "y":
            op2 = y
        case "z":
            op2 = z
        case "a":
            op2 = a
        case "b":
            op2 = b
        case "c":
            op2 = c
        case "d":
            op2 = d
        case "c":
            op2 = c
        case "d":
            op2 = d
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    number1 = _try_number(op1)
    number2 = _try_number(op2)
    if number1 is not None and number2 is not None:
        op1 = number1
        op2 = number2
    else:
        op1 = str(op1)
        op2 = str(op2)

    match program[pc + 3]:
        case "x":
            x = op1 + op2
        case "y":
            y = op1 + op2
        case "z":
            z = op1 + op2
        case "a":
            a = op1 + op2
        case "b":
            b = op1 + op2
        case "c":
            c = op1 + op2
        case "d":
            d = op1 + op2
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    pc += 4
    time.sleep(0.05)
    #print("add:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b)           #test print
    run_program()


def sub():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b
    global c
    global d

    op1 = 0
    op2 = 0
    to = 0


    match program[pc + 1]:
        case "x":
            op1 = x
        case "y":
            op1 = y
        case "z":
            op1 = z
        case "a":
            op1 = a
        case "b":
            op1 = b
        case "c":
            op1 = c
        case "d":
            op1 = d
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    match program[pc + 2]:
        case "x":
            op2 = x
        case "y":
            op2 = y
        case "z":
            op2 = z
        case "a":
            op2 = a
        case "b":
            op2 = b
        case "c":
            op2 = c
        case "d":
            op2 = d
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    op1 = _number(op1)
    op2 = _number(op2)

    match program[pc + 3]:
        case "x":
            x = op1 - op2
        case "y":
            y = op1 - op2
        case "z":
            z = op1 - op2
        case "a":
            a = op1 - op2
        case "b":
            b = op1 - op2
        case "c":
            c = op1 - op2
        case "d":
            d = op1 - op2
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    pc += 4
    time.sleep(0.05)
    
    #print("sub:", " x:", x, "y:", y, "z:", z, "a:", a, "b:", b)           #test print
    run_program()


def multi():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b
    global c
    global d

    op1 = 0
    op2 = 0
    to = 0


    match program[pc + 1]:
        case "x":
            op1 = x
        case "y":
            op1 = y
        case "z":
            op1 = z
        case "a":
            op1 = a
        case "b":
            op1 = b
        case "c":
            op1 = c
        case "d":
            op1 = d
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    match program[pc + 2]:
        case "x":
            op2 = x
        case "y":
            op2 = y
        case "z":
            op2 = z
        case "a":
            op2 = a
        case "b":
            op2 = b
        case "c":
            op2 = c
        case "d":
            op2 = d
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    op1 = _number(op1)
    op2 = _number(op2)

    match program[pc + 3]:
        case "x":
            x = op1 * op2
        case "y":
            y = op1 * op2
        case "z":
            z = op1 * op2
        case "a":
            a = op1 * op2
        case "b":
            b = op1 * op2
        case "c":
            c = op1 * op2
        case "d":
            d = op1 * op2
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    pc += 4
    time.sleep(0.05)
    
    #print("multi:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b)           #test print
    run_program()

    
def divide():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b
    global c
    global d

    op1 = 0
    op2 = 0
    to = 0


    match program[pc + 1]:
        case "x":
            op1 = x
        case "y":
            op1 = y
        case "z":
            op1 = z
        case "a":
            op1 = a
        case "b":
            op1 = b
        case "c":
            op1 = c
        case "d":
            op1 = d
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    match program[pc + 2]:
        case "x":
            op2 = x
        case "y":
            op2 = y
        case "z":
            op2 = z
        case "a":
            op2 = a
        case "b":
            op2 = b
        case "c":
            op2 = c
        case "d":
            op2 = d
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    op1 = _number(op1)
    op2 = _number(op2)

    match program[pc + 3]:
        case "x":
            x = op1 / op2
        case "y":
            y = op1 / op2
        case "z":
            z = op1 / op2
        case "a":
            a = op1 / op2
        case "b":
            b = op1 / op2
        case "c":
            c = op1 / op2
        case "d":
            d = op1 / op2
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    pc += 4
    time.sleep(0.05)
    
    #print("divide:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b)           #test print
    run_program()


def mov():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b
    global c
    global d

    reg = 0


    match program[pc + 1]:
        case "x":
            reg = x
        case "y":
            reg = y
        case "z":
            reg = z
        case "a":
            reg = a
        case "b":
            reg = b
        case "c":
            reg = c
        case "d":
            reg = d
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    match program[pc + 2]:
        case "x":
            x = reg
        case "y":
            y = reg
        case "z":
            z = reg
        case "a":
            a = reg
        case "b":
            b = reg
        case "c":
            c = reg
        case "d":
            d = reg
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()
            
    pc += 3
    time.sleep(0.05)

    #print("mov:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b)           #test print
    run_program()


def print_BASEL():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b
    global c
    global d

    match program[pc + 1]:
        case "x":
            print("BASEL:", x)
        case "y":
            print("BASEL:", y)
        case "z":
            print("BASEL:", z)
        case "a":
            print("BASEL:", a)
        case "b":
            print("BASEL:", b)
        case "c":
            print("BASEL:", c)
        case "d":
            print("BASEL:", d)
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    pc += 2
    time.sleep(0.05)

    #print("print:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b)           #test print
    run_program()


def read():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b
    global c
    global d


    read_BASEL_terminal = input("BASEL// ")

    match program[pc + 1]:
        case "x":
            x = read_BASEL_terminal
        case "y":
            y = read_BASEL_terminal
        case "z":
            z = read_BASEL_terminal
        case "a":
            a = read_BASEL_terminal
        case "b":
            b = read_BASEL_terminal
        case "c":
            c = read_BASEL_terminal
        case "d":
            d = read_BASEL_terminal
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    pc += 2
    time.sleep(0.05)

    #print("read:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b)           #test print
    run_program()


def com():
    global pc
    global active_donos

    first = _register_value(program[pc + 1])
    operator = program[pc + 2]
    second = _register_value(program[pc + 3])
    dono_index, exitdo_index = conditional_markers[pc]

    if _compare(first, operator, second):
        if dono_index is not None:
            active_donos.add(dono_index)
        pc += 5
    elif dono_index is not None:
        pc = dono_index + 1
    else:
        pc = exitdo_index + 1

    time.sleep(0.05)
    run_program()


def doyes():
    global pc

    pc+=1 
    time.sleep(0.05)
    #print("do yes:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b, "doyes_flag:", doyes_flag)        #test print
    run_program()


def dono():
    global pc
    global active_donos

    if pc in active_donos:
        active_donos.remove(pc)
        pc = dono_ends[pc] + 1
    else:
        pc += 1
    time.sleep(0.05)

    run_program()


def exitdo():
    global pc
    pc += 1
    time.sleep(0.05)
    run_program()


def store():
    global program
    name = input("BASEL//NAME OF FILE:")
    try:
        with open((name + ".basel"), "w", encoding="utf-8") as f:
            f.write("\n".join(program))
    except OSError as error:
        print(f"BASEL ERROR: could not store {name + '.basel'!r}: {error}")
        main()
        return
    print("STORED PROGRAM TO ", name)
    main()


def load():
    global program
    global program_line_numbers
    global pc
    name = input("BASEL//NAME OF FILE:")

    try:
        with open((name + ".basel"), "r", encoding="utf-8") as file:
            loaded_program = []
            source_lines = []
            for line_number, line in enumerate(file, start=1):
                instruction = line.rstrip("\r\n")
                if not instruction.strip() or instruction.lstrip().startswith(";"):
                    continue
                loaded_program.append(instruction)
                source_lines.append(line_number)
    except OSError as error:
        print(f"BASEL ERROR: could not load {name + '.basel'!r}: {error}")
        main()
        return

    program = loaded_program
    program_line_numbers = source_lines
    pc = 0
    print("LOADED PROGRAM FROM ", name)
    main()


def mode():
    global loop_mode

    mode_choice = input("BASEL//MODE:  ")

    match mode_choice:
        case "loop":
            loop_mode = True
            main()
            return
        case "normal":
            loop_mode = False
            main()
            return
        case _:
            print("BASEL ERROR: choose 'loop' or 'normal'.")
            main()


def stopq():
    global pc
    global loop_mode
    global stop_loop

    do_stop = input("STOP LOOP Y/N.  ").strip().lower()
    if do_stop == "y":
        loop_mode = False
        stop_loop = True
        pc += 1
    elif do_stop == "n":
        pc += 1
    else:
        raise BaselError(_error_text(pc, "expected Y or N"))


def lqty():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b
    global c
    global d
    global loop_mode
    global loop_qty
    
    loop_qty = input("BASEL//LOOP QTY: ")
    main()


def func_x():
    global pc
    global funcx

    funcx = pc
    pc += 1


def func_y():
    global pc
    global funcy

    funcy = pc
    pc += 1

def func_z():
    global pc
    global funcz

    funcz = pc
    pc += 1

def call():
    global program
    global pc
    global funcx
    global funcy
    global funcz
    global last_call

    last_call = pc + 2

    match program[pc + 1]:
        case "funcx":
            pc = funcx
        case "funcy":
            pc = funcy
        case "funcz":
            pc = funcz
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()



def recall():
    global program
    global pc
    global funcx
    global funcy
    global funcz
    global last_call

    if last_call is None:
        raise BaselError(_error_text(pc, "recall without a prior call"))
    pc = last_call
    




if __name__ == "__main__":
    main()
