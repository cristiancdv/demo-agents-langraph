from typing import TypedDict
from langgraph.graph import StateGraph


# 1. Definimos un esquema del estado con TypedDict
class MiEstado(TypedDict):
    valor: int


# 2. Función de decisión
def mi_condicion(state: MiEstado) -> str:
    print("Estado recibido:", state)
    return "positivo" if state["valor"] > 0 else "negativo"


# 3. Nodos
def positivo_node(state: MiEstado) -> MiEstado:
    print("✅ Valor positivo")
    return state


def negativo_node(state: MiEstado) -> MiEstado:
    print("❌ Valor negativo")
    return state


def identity(state):
    # No modifica el estado, solo lo retorna como dict
    return state


# 4. Crear el grafo con esquema correcto
g = StateGraph(MiEstado)

g.add_node("evaluar", identity)
g.add_node("positivo", positivo_node)
g.add_node("negativo", negativo_node)

g.add_conditional_edges(
    "evaluar",
    mi_condicion,
    {
        "positivo": "positivo",
        "negativo": "negativo",
    },
)

g.set_entry_point("evaluar")
# Para permitir finalizar en cualquiera de los dos, se puede agregar ambos finish points
g.set_finish_point("positivo")
g.set_finish_point("negativo")

compiled = g.compile()

# Ejecutar con valores de prueba
compiled.invoke({"valor": 10})
compiled.invoke({"valor": -5})
