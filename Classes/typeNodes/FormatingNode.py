class FormatingNode:
    def __init__(self, State: dict, node: dict):
        self.State = State
        self.node = node

    def execute(self):

        execution = self.node.expression
        data = {}
        previous_state = self.State
        print("🧠 Previous State:", previous_state)
        exec(execution)
        print("🧠 Data:", data)
        return {"data": data}
