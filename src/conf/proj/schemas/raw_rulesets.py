class InferenceStrategy:
    FORWARD = "forward"
    ON_DEMAND = "on_demand"
    
class RuleSet:
    rules: list[Rule]
    strategy: InferenceStrategy
