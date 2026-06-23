from fastapi import APIRouter, Query
from typing import List, Dict, Tuple
import itertools
from app.database import get_db

router = APIRouter(prefix="/comp", tags=["comp"])

def calculate_synergy_score(
    combo: Tuple[str, ...], 
    candidates: Dict[str, List[str]], 
    traits_info: Dict[str, Dict]
) -> Tuple[int, int]:
    """
    Kalkuluje wynik synergii dla podanej kombinacji bohaterów.
    Faworyzuje domykanie progów (breakpoints) oraz bohaterów dodających wiele cech.
    """
    counts = {t: info["current_count"] for t, info in traits_info.items()}
    score = 0
    new_breakpoints_count = 0
    champ_improvements = {champ: 0 for champ in combo}

    for champ in combo:
        for trait in candidates[champ]:
            if trait in counts:
                counts[trait] += 1
                champ_improvements[champ] += 1

    for trait, count in counts.items():
        old_count = traits_info[trait]["current_count"]
        bps = sorted(traits_info[trait]["breakpoints"])

        if count > old_count:
            temp_count = old_count
            while temp_count < count:
                temp_count += 1
                target_bp = next((bp for bp in bps if bp >= temp_count), None)
                
                if target_bp:
                    if temp_count == target_bp:
                        score += ((target_bp ** 2) * 2) + 15 
                        new_breakpoints_count += 1
                    else:
                        score += (target_bp * 1.5)

    for champ, improvements in champ_improvements.items():
        if improvements == 2:
            score += 10
        elif improvements >= 3:
            score += 20

    return int(score), new_breakpoints_count

@router.get("/")
def get_comp(champions: List[str] = Query(...)):
    driver = get_db()

    team_query = """
    MATCH (t:Trait)
    OPTIONAL MATCH (c:Champion)-[:HAS_TRAIT]->(t)
    WHERE c.name IN $champs
    RETURN t.name AS trait,
           t.breakpoints AS breakpoints,
           count(c) AS current_count
    """

    candidates_query = """
    MATCH (c:Champion)-[:HAS_TRAIT]->(t:Trait)
    WHERE NOT c.name IN $champs
    RETURN c.name AS champion, collect(t.name) AS traits
    """

    with driver.session() as session:
        traits_result = session.run(team_query, champs=champions)
        candidates_result = session.run(candidates_query, champs=champions)

        traits = {
            rec["trait"]: {"breakpoints": rec["breakpoints"] or [], "current_count": rec["current_count"]} 
            for rec in traits_result
        }
        candidates = {rec["champion"]: rec["traits"] for rec in candidates_result}

    results = {"1_slot": [], "2_slots": [], "3_slots": []}

    for r in [1, 2, 3]:
        best_score = -1
        best_combos = []

        for combo in itertools.combinations(candidates.keys(), r):
            score, bp_count = calculate_synergy_score(combo, candidates, traits)
            
            if score > best_score:
                best_score = score
                best_combos = [(combo, bp_count)]
            elif score == best_score and score > 0:
                best_combos.append((combo, bp_count))

        if best_score > 0:
            results[f"{r}_slot{'s' if r > 1 else ''}"] = [
                {
                    "champions": list(c[0]), 
                    "synergy_score": best_score, 
                    "breakpoints_activated": c[1]
                }
                for c in best_combos[:3]
            ]

    return {
        "your_team": champions,
        "recommendations": results
    }

@router.get("/team")
def get_team_stats(champions: List[str] = Query(...)):
    driver = get_db()
    query = """
    MATCH (c:Champion)-[:HAS_TRAIT]->(t:Trait)
    WHERE c.name IN $champs
    RETURN t.name AS trait, t.breakpoints AS breakpoints, count(c) AS count
    """
    with driver.session() as session:
        result = session.run(query, champs=champions)
        return [
            {
                "trait": rec["trait"],
                "current": rec["count"],
                "breakpoints": rec["breakpoints"]
            } for rec in result
        ]