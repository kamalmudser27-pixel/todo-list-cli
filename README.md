# To-do List CLI

A simple command-line to-do list written in Python. Tasks are saved to a
`tasks.txt` file so they persist between runs.

## Usage

```bash
python todo.py add "Buy groceries"   # add a task
python todo.py list                  # show all tasks
python todo.py done 2                # mark task 2 as done
python todo.py remove 1              # delete task 1
```

## What I learned building this
- Reading command-line arguments with `sys.argv`
- Reading and writing files with `pathlib`
- Lists, tuples and loops
- Splitting a program into small functions
