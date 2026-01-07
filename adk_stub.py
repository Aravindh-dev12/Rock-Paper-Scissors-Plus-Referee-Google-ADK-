class Agent:
    def __init__(self, name):
        self.name = name
        self.tools = {}
    def register_tool(self, func):
        self.tools[func.__name__] = func
        return func
    def call_tool(self, name, *args, **kwargs):
        return self.tools[name](*args, **kwargs)
