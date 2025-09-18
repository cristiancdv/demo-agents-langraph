from Classes.CreateNodes import CreateNodes
from Classes.typeNodes.ConditionalNode import ConditionalNode
from repositories.CrudConnections import CrudConnections
from repositories.CrudNodes import CrudNodes
from settings.LangGraphState import LangGraphState
from langgraph.graph import StateGraph, START, END


def identity(State):
    return State


class CreateFactoryLangGraph:
    def __init__(self, validations, descriptions):
        self.nodes = CrudNodes().get_all()
        self.connections = CrudConnections().get_all()
        self.validations = validations
        self.descriptions = descriptions

    def create_workflow(self):
        workflow = StateGraph(LangGraphState)
        conditional_nodes = []
        for node in self.nodes:
            if node.type != "condition":
                workflow.add_node(
                    str(node.name),
                    CreateNodes(node, self.validations, self.descriptions),
                )
            else:
                workflow.add_node(str(node.name), identity)
                conditional_nodes.append(node)
        print(workflow.nodes)
        for connection in self.connections:
            if connection.condition == True:
                match_node = next(
                    (x for x in conditional_nodes if x.name == connection.destine_name),
                    None,
                )
                if match_node != None:
                    print(
                        ConditionalNode(match_node.expression).execute(
                            {"last_response": "Factura A"}
                        ),
                    )
                    workflow.add_conditional_edges(
                        str(connection.destine_name),
                        ConditionalNode(match_node.expression).execute,
                    )
            if connection.origin_name == None:
                workflow.set_entry_point(str(connection.destine_name))
            elif connection.destine_name == None:
                workflow.add_edge(str(connection.origin_name), END)
                workflow.set_finish_point(str(connection.origin_name))
            else:
                workflow.add_edge(
                    str(connection.origin_name), str(connection.destine_name)
                )

        return workflow.compile()
