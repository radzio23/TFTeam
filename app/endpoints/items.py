from fastapi import APIRouter, Query
from app.database import get_db
from collections import Counter
import copy

router = APIRouter(prefix="/items", tags=["items"])

@router.get("/")
def get_item_recommendations(
    champions: list[str] = Query(default=[]),
    components: list[str] = Query(default=[])
):
    if not champions or not components:
        return {"recommendations": []}

    query = """
    MATCH (c:Champion)-[:HAS_ROLE]->(r:Role)<-[:RECOMMENDED_FOR]-(i:Item)
    WHERE c.name IN $champs
    MATCH (i)-[req:REQUIRES]->(comp:Component)
    WITH c, r, i, collect({name: comp.name, count: coalesce(req.count, 1)}) AS recipe
    RETURN c.name AS champion, c.cost AS cost, r.name AS role, i.name AS item, recipe
    ORDER BY c.cost DESC, c.name ASC
    """
    
    try:
        driver = get_db()
        with driver.session() as session:
            records = session.run(query, champs=champions).data()
            
        recommendations = []
        current_inventory = Counter(components)
        champion_item_count = Counter()
        
        for record in records:
            champ_name = record["champion"]
            
            if champion_item_count[champ_name] >= 3:
                continue
            
            recipe = record["recipe"]
            recipe_req = Counter({req["name"]: req["count"] for req in recipe})
            
            if all(current_inventory[item] >= count for item, count in recipe_req.items()):
                current_inventory -= recipe_req
                champion_item_count[champ_name] += 1
                
                flat_recipe = list(recipe_req.elements())
                
                recommendations.append({
                    "champion": champ_name,
                    "role": record["role"],
                    "item": record["item"],
                    "recipe": flat_recipe
                })
        
        return {"recommendations": recommendations}
        
    except Exception as e:
        print(f"Error in /items endpoint: {e}")
        return {"error": "Wystąpił błąd podczas przetwarzania rekomendacji przedmiotów.", "recommendations": []}