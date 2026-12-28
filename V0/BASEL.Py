
import time


# Registers setup



x = 0 
y = 0
z = 0
a = 0
b = 0

doyes_flag = False   # flag for doyes instruction
exitdo_flag = False    # whether execution should skip the dono block

pc = 0   # program counter

program = []   # array for program instructions


def main():
    global pc
    global program
    global x
    global y
    global z
    global a
    global b

    startup_message()


def startup_message():
    print(f"{"BASEL":-^80}")
    print(f"{"VERSION 0":-^80}")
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
    read_terminal()
    

def read_terminal():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b

    # Read instructions from terminal
    terminal_in = input("/"
    " ")
    if (terminal_in == "STOP"):
        print("byebye")
        exit()
    if (terminal_in == "RUN"):
        pc = 0
        run_program()
        return
    if (terminal_in == "RST"):
        pc = 0
        program = []
        x = 0
        y = 0
        z = 0
        a = 0
        b = 0
        main()
        return
    if (len(terminal_in.split()) > 1):
        print("ERROR: E01")
        read_terminal()
    program.append(terminal_in)
    read_terminal()


def run_program():
    global pc
    global program
    global x
    global y
    global z
    global a
    global b
    while pc < len(program):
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
            #case_ 
    if pc >= len(program):
        pc = 0
        main()


#INSTRUCTIONS:


def ldi():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b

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
    else:
        print("ERROR: E02, Restarting")
        time.sleep(1)
        main()
    pc += 3
    time.sleep(0.05)
    print("ldi:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b)           #test print 
    run_program()


def add():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b   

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
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()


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
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    pc += 4
    time.sleep(0.05)
    print("add:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b)           #test print
    run_program()


def sub():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b   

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
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()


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
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    pc += 4
    time.sleep(0.05)
    
    print("sub:", " x:", x, "y:", y, "z:", z, "a:", a, "b:", b)           #test print
    run_program()


def multi():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b   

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
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()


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
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    pc += 4
    time.sleep(0.05)
    
    print("multi:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b)           #test print
    run_program()

    
def divide():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b   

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
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()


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
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    pc += 4
    time.sleep(0.05)
    
    print("divide:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b)           #test print
    run_program()


def mov():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b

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
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()
            
    pc += 3
    time.sleep(0.05)

    print("mov:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b)           #test print
    run_program()


def print_BASEL():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b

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
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    pc += 2
    time.sleep(0.05)

    print("print:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b)           #test print
    run_program()


def read():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b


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
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    pc += 2
    time.sleep(0.05)

    print("read:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b)           #test print
    run_program()


def com():
    global program
    global pc
    global x
    global y
    global z
    global a
    global b
    global doyes_flag


    op1 = 0
    op2 = 0
    op3 = 0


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
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()


    match program[pc + 3]:
        case "x":
            op3 = x
        case "y":
            op3 = y
        case "z":
            op3 = z
        case "a":
            op3 = a
        case "b":
            op3 = b
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()


    match program[pc + 2]:
        case "=":
            if op1 == op3:
                doyes_flag = True
                pc += 4
                run_program()
            else:
                pc = (program.index("dono", pc)) 
                run_program()
        case "<":
            if op1 < op3:
                doyes_flag = True
                pc += 4
                run_program()
            else:
                pc = (program.index("dono", pc)) 
                run_program()
        case ">":
            if op1 > op3:
                doyes_flag = True
                pc += 4
                run_program()
            else:
                pc = (program.index("dono", pc)) 
                run_program()
        case "!=":
            if op1 != op3:
                doyes_flag = True
                pc += 4
                run_program()
            else:
                pc = (program.index("dono", pc)) 
                run_program()
        case _:
            print("ERROR: E02, Restarting")
            time.sleep(1)
            main()

    pc += 4
    time.sleep(0.05)

    print("com:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b, "doyes_flag:", doyes_flag)           #test print
    run_program()


def doyes():
    global pc

    pc+=1 
    time.sleep(0.05)
    print("do yes:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b, "doyes_flag:", doyes_flag)        #test print
    run_program()


def dono():
    global pc
    pc += 1
    time.sleep(0.05)

    print("dono:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b, "doyes_flag:", doyes_flag)           #test print
    run_program()


def exitdo():
    global pc
    global doyes_flag
    if doyes_flag:
        pc = (program.index("exitdo", pc + 1))
        doyes_flag = False
        return
    elif not doyes_flag:
        pc += 1
        return
    
    time.sleep(0.05)
    print("exitdo:", "x:", x, "y:", y, "z:", z, "a:", a, "b:", b, "doyes_flag:", doyes_flag)           #test print
    run_program()

    



if __name__ == "__main__":
    main()
