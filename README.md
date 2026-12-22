# Miscellanuous Python Bits

# Python01

**What is shebang thing? What does it do? How does it work? What will happen if it is not there? What is it used for? Why might it be helpful for maing scripts executable directly?**

[Reddit reply to "What's the benefits of using a Shebang line at the beginning of your script/program and executing it throuh command line?](https://www.reddit.com/r/learnpython/comments/51lcvp/whats_the_benefits_of_using_a_shebang_line_at_the/)

**What's the difference between `#!/usr/bin/python3` and `#!/usr/bin/env python3`?**
**Why is using `if __name__ == "__main__":` line important?**
**How does import work in Python**
**What is `__name__`?**
**What is static method and how does the decorator work in general?**

# Some extraction from [Python 3.12.16 Doc](https://docs.python.org/3.12/tutorial/classes.html)

Namespace is just Python's dictionary mapping from names to objects. There is absolutely no relation between names in different namespaces. There are:
    1. Built-in names (e.g., print(), and buit-in exceptoin names),
    2. Global names in a module,
    3. Local names in funtion invocation.

Scope is a textual region of a Python program, refering to the lines of text in code.

Attribute: `z.real`, `real` is an *attribute* of the object `z`.

Attribute reference is any references to names in modules.

Unqualifed reference: Using a variable or function name all by itself (e.g., `x` or `print()`).

Qualified reference: Using a dot to specify *where* to look for that name (e.g., `math.pi` or `self.name`).

Directly accesible: If a namespace is "directly accesible" in code, there is no need to use dot notation to reach its variables. Python will automatically check that namespace when the bare variable name is given.

There are 3 or 4 nested scopes whose namespaces are directly accessible at any time:
    1. the innermost scope, which is searched first, contains the local names
    2. the scopes of any enclosing functions, which are searched starting with the nearest enclosing scope, contain non-local, but also non-global names
    3. the next-to-last scope contains the current module's global names
    4. the outermost scope (searched last) is the namespace containing built-in names

Dynamical name search is done at run time. However, static name resolution is done at compile time.

`global` statement is used to indicate that particular variables live in the global scope and should be rebound there, but if it does not exit, then it will be created.

`nonlocal` statement indicates that particular variables live in an enclosing scope and should be rebound there.

The global scope associated with a method is the module containing its definition.

The *name mangling* is done without regard to the syntactic position of the identifier, as long as it occurs within the definition of a class. To elaborate more on this excerpt, look at the following example:
```
__global_name = 42 # Defined outside the class so it is not mangled

class Example:
    def __init__(self, __param):    # __param becomes _Example__param
        self.__attr = __param       # self._Example__attr = _Example__param 
        __local = 67                # _Example__local
        print(__global_name)        # _Example__global_name which is wrong
```
Syntatic position of the literal code within class definition will blindly apply name mangling.

Iterator is an object that has `__iter__` and `__next__` as its method objects. Whenever it is called with for statement, the for statement will call the object and expect it to return the one with `__next__` then the statement will call `obj.__next__()` until the exception StopIteration is raised, indicating the end of the iterator. Iterator is one-time use, meaning that, usually after the for statement, it cannot return more data if not handled in `__next__`.

Generators are a way or tool for creating iterators.

Generator expressions are something like this:
```
>>> sum(i*i for i in range(10))
```
It is wrapped inside parentheses instead of square brackets, compared to list comprehension. The expressions are intended for situation where the generator is used right away by an enclosing function. Although they are more compact, they are less versatile compared to the full generator definition. Additionally, it is more memory friendly compared to the equivalent list comprehension.
