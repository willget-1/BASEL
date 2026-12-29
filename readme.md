# BASEL by William Goodney

## Version 0.2

## Running BASEL

1. Open a terminal in the BASEL repository directory.
2. Run:

   ```shell
   python3 V0.2/BASEL.py
   ```

   You can also run another available BASEL version.

3. Enter BASEL instructions at the `/` prompt.
4. Use `RUN` to execute the program.

## Program Format

Enter one instruction or operand per line.

```text
ldi
Hello, world!
a
print
a
```

Whitespace at the beginning or end of a line is not stripped for directly entered
lines. Use each instruction and operand exactly as documented.

## Instructions

### Data Movement

#### `ldi`

Loads an immediate value into a register.

```text
ldi
value
register
```

#### `mov`

Copies a value from one register to another.

```text
mov
source_register
destination_register
```

### Arithmetic

All operands and the destination must be registers.

#### `add`

Adds operand 1 and operand 2, then stores the result in the destination.

```text
add
operand_1
operand_2
destination
```

#### `sub`

Subtracts operand 2 from operand 1.

```text
sub
operand_1
operand_2
destination
```

#### `multi`

Multiplies operand 1 and operand 2.

```text
multi
operand_1
operand_2
destination
```

#### `divide`

Divides operand 1 by operand 2.

```text
divide
operand_1
operand_2
destination
```

### Terminal Input and Output

#### `print`

Prints a register's value to the terminal.

```text
print
register
```

#### `read`

Reads text from the terminal and stores it in a register.

```text
read
destination_register
```

### Conditional Blocks

#### `if`

Compares two registers. The supported operators are `=`, `!=`, `<`, and `>`.
An `if` instruction must be followed immediately by `doyes`.

```text
if
register_1
operator
register_2
doyes
instructions_executed_when_true
dono
instructions_executed_when_false
exitdo
```

The `dono` and false branch are optional, but `exitdo` is required.

#### `doyes`

Marks the start of the true branch.

#### `dono`

Marks the start of the false branch.

#### `exitdo`

Marks the end of the conditional block.

### Functions

#### `funcx`, `funcy`, and `funcz`

Define one of the three available functions.

#### `call`

Jumps to `funcx`, `funcy`, or `funcz`.

```text
call
funcx
```

#### `recall`

Returns to the line immediately after the most recent call.

Example:

```text
funcx
ldi
Inside function
z
print
z
recall
call
funcx
```

## Registers

BASEL provides seven registers:

```text
x  y  z  a  b  c  d
```

Register names are case-sensitive and must be lowercase.

## Terminal Actions

Actions are entered alone at the BASEL prompt. They are not added to the program.

### `RUN`

Executes the current program.

### `LOAD`

Prompts for a filename without the `.basel` extension.
Loads the file from the current working directory.

### `STORE`

Prompts for a filename without the `.basel` extension.
Saves the current program as `name.basel` in the current working directory.

### `RST`

Clears the program and resets registers and interpreter state.

### `STOP`

Exits BASEL.

## Comments

When loading a `.basel` file, lines whose first non-whitespace character is a
semicolon are ignored.

```text
; This is a comment
```

Comments are not ignored when entered directly at the BASEL prompt.

## Errors

If a program is invalid, BASEL prints a message with the source line and the
instruction that caused the error.

Invalid or missing operands, unknown instructions, invalid registers, malformed
conditional blocks, missing functions, and division by zero are reported as
BASEL errors. Loop quantities must be non-negative integers.




## The other BASEL

I was not aware of the other basel coding language - BASEL (Buffering Architecture SpEcification Language) - when I started on this project. And in no way am I affiliated with them.
