def hello_world(print_: str):
    """
    Syntax: hello_world("print")

    Prints "hello_world". Just "hello_world".

    You can do "hello_world(print_="print")" etc., but why?
    """
    if print_ == "print":
        print("hello_world")
    else:
        raise NameError(f"name '{print_}' is not defined. Did you mean: 'print'?")
