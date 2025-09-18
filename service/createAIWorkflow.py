# Crea una primera version de los
# datos dependiendo los nodos validaciones y otros
import pprint
from Classes.CreateFactoryLangGraph import CreateFactoryLangGraph
from repositories.CrudValidations import CrudValidations
from repositories.CrudDescriptions import CrudDescriptions
from settings.LangGraphState import LangGraphState
from typing import get_origin, get_args, Annotated
from settings.settings import DEBUG


def init_workflow_AI(initial_path: str):
    """Esta funcion inicializa el workflow del modelo en base a los distintos campos de la BD
    de manera dinamica"""
    validations = CrudValidations().get_all()
    descriptions = CrudDescriptions().get_all()
    factory = CreateFactoryLangGraph(validations, descriptions)
    compiled_workflow = factory.create_workflow()

    print("\n--- Grafo Compilado (ASCII) ---")
    try:
        if compiled_workflow:
            print(compiled_workflow.get_graph().print_ascii())
        else:
            print("Error: No se pudo compilar el workflow.")
    except Exception as e:
        print(f"Error al intentar imprimir el grafo: {e}")
    print("-----------------------------\n")
    if compiled_workflow:
        # --- Crear estado inicial vacío basado en LangGraphState ---
        initial_state = {}
        for key, value_type in LangGraphState.__annotations__.items():
            origin_type = get_origin(value_type)
            # Si es Annotated, obtener el tipo base del primer argumento
            if origin_type is Annotated:
                base_type = get_args(value_type)[0]
            else:
                # Si no es Annotated, el tipo original es el tipo base
                base_type = origin_type or value_type

            # Usar base_type para la inicialización
            if base_type == list:
                initial_state[key] = []
            elif base_type == dict:
                initial_state[key] = {}
            elif base_type == str:
                initial_state[key] = ""
            elif base_type == bool:
                initial_state[key] = None
            else:
                initial_state[key] = None
        # ---------------------------------------------------------

        print("--- Ejecutando Workflow ---")
        try:
            initial_state["initial_path"] = initial_path
            final_state = None
            if DEBUG:
                for step in compiled_workflow.stream(initial_state):
                    print("\n--- Paso del Workflow ---")
                    # Cada 'step' es un diccionario con el nombre del nodo ejecutado y su salida
                    for node_name, output in step.items():
                        if node_name == "__end__":
                            print(f"-> Fin del workflow.")
                            # El estado final se acumula en 'current_state'
                        else:
                            print(f"-> Nodo ejecutado: '{node_name}'")
                            print("   Salida del nodo:")
                            # Usamos pprint para imprimir la salida de forma más legible
                            print(output)
                    if isinstance(output, dict):
                        final_state = output

                print(f"\n✅ Resultado final (capturado): {final_state}")
            else:
                print("invoca el proceso")
                final_state = compiled_workflow.invoke(initial_state)
                print(f"Resultado final: {final_state["data"]}")
        except Exception as e:
            print(f"Error al ejecutar el workflow: {e}")

    return compiled_workflow
