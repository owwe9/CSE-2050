def generic_hi(name = "world"): #name variable is taken in by the function and is defaulted to world
    '''says hello with name variable'''
    return(f"Hello, {name}!") #returns string with hello and a name variable

generic_hi()
generic_hi("Ada")
generic_hi("CSE2050")