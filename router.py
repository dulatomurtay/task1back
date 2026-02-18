class Router:
    def __init__(self):
        self.routes = {}

    def add_route(self, method, path, controller):
        self.routes[(method.upper(), path)] = controller

    def match(self, method, path):
        return self.routes.get((method.upper(), path))