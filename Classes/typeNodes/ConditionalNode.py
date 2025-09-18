class ConditionalNode:
    def __init__(self, condition: str) -> None:
        self.condition = condition

    def execute(self, State: dict):
        try:
            print("🧠 Eval State:", State)
            print("🔍 Evaluating:", self.condition)
            # Verificación adicional de los tipos
            if not isinstance(State, dict):
                print(
                    f"❌ Error: El estado debe ser un diccionario. Tipo encontrado: {type(self.State)}"
                )
                return False
            eval_condition = eval(self.condition, {}, {"data": State})
            print("✅ Resultado de condición:", eval_condition)
            return str(eval_condition)
        except Exception as e:
            print(f"❌ Error evaluando condición: {e}")
            return False
