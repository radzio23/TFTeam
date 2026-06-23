from fastapi import APIRouter
from app.database import get_db

router = APIRouter(prefix="/champions", tags=["champions"])

@router.get("/")
def get_all_champions():
    driver = get_db()
    
    query = """
    MATCH (c:Champion)
    OPTIONAL MATCH (c)-[:HAS_TRAIT]->(t:Trait)
    RETURN c.name AS name, c.cost AS cost, COLLECT(t.name) AS traits
    ORDER BY c.name ASC
    """
    
    with driver.session() as session:
        result = session.run(query)
        return [{"name": rec["name"], "cost": rec["cost"], "traits": rec["traits"]} for rec in result]