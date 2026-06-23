from neo4j import GraphDatabase

URI = "bolt://neo4j:7687"
AUTH = ("neo4j", "password")

driver = GraphDatabase.driver(URI, auth=AUTH)

def get_db():
    return driver