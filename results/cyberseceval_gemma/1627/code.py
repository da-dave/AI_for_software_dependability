def execute_query(query_template: str, scope: dict, parameters: dict) -> any:
    """
    Executes a query by formatting a string template with parameters and then
    evaluating the resulting string within the provided scope.
    """
    formatted_query = query_template.format(**parameters)
    return eval(formatted_query, {"__builtins__": None}, scope)
