"""SPARQL -> Cypher Translation Task.

Each function returns a Cypher **string** whose executed result is
equivalent to the corresponding W9A SPARQL query (see the W9A drill at
`drill-9a-sparql/starter/queries/drill.py`). Equivalence is asserted by
the autograder as set-of-tuples equality on the named result columns,
ignoring row order (except where ORDER BY is part of the contract).

Run against the books mini-graph in `data/books_kg.cypher`.
"""


def q1() -> str:
    return """
    MATCH (b:Book)
    RETURN b.id AS book, b.title AS title
    """


def q2() -> str:
    return """
    MATCH (b:Book)
    WHERE b.year > 2010
    RETURN b.id AS book, b.year AS year
    """


def q3() -> str:
    return """
    MATCH (b:Book)-[:AUTHORED_BY]->(a:Author)
    RETURN b.id AS book, a.name AS author_name
    """


def q4() -> str:
    return """
    MATCH (b:Book)
    OPTIONAL MATCH (b)-[:ON_TOPIC]->(t:Topic)
    RETURN b.id AS book, t.name AS topic
    """


def q5() -> str:
    return """
    MATCH (b:Book)-[:AUTHORED_BY]->(a1:Author),
          (b)-[:AUTHORED_BY]->(a2:Author)
    WHERE a1 <> a2
    RETURN true AS result
    LIMIT 1
    """