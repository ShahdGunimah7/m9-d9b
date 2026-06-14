"""Cypher warm-ups against the M9B recipe vocabulary.

Each function returns a Cypher query **string** (and, where indicated, a
parameter dict). The autograder runs them against `recipes_mini.cypher`
and compares row sets against gold.

Use parameterized Cypher (`$param`) whenever a value comes from outside
the query. Do not interpolate user-supplied values into the query text.
"""


def q1_list_recipes() -> str:
    return """
    MATCH (r:Recipe)
    RETURN r.name AS name
    """


def q2_filter_by_cuisine(cuisine_name: str) -> tuple[str, dict]:
    query = """
    MATCH (r:Recipe)-[:OF_CUISINE]->(c:Cuisine {name: $cuisine})
    RETURN r.name AS name
    """
    params = {"cuisine": cuisine_name}
    return query, params


def q3_subclass_traversal(cuisine_name: str) -> tuple[str, dict]:
    query = """
    MATCH (r:Recipe)-[:OF_CUISINE]->(:Cuisine)-[:SUBCLASS_OF*0..]->(:Cuisine {name: $cuisine})
    RETURN r.name AS name
    """
    params = {"cuisine": cuisine_name}
    return query, params