from fastapi import APIRouter
from app.database import get_db

router = APIRouter(prefix="/admin", tags=["admin"])

def create_data(tx):
    tx.run("MATCH (n) DETACH DELETE n")
    
    tx.run("""
        // Champions
        MERGE (aatrox:Champion {name: 'Aatrox', cost: 1})
        MERGE (akali:Champion {name: 'Akali', cost: 2})
        MERGE (aurelion:Champion {name: 'Aurelion Sol', cost: 4})           
        MERGE (aurora:Champion {name: 'Aurora', cost: 3})
           
        MERGE (bard:Champion {name: 'Bard', cost: 5})
        MERGE (belveth:Champion {name: "Bel'Veth", cost: 2})
        MERGE (blitzcrank:Champion {name: 'Blitzcrank', cost: 5})
        MERGE (briar:Champion {name: 'Briar', cost: 1})
           
        MERGE (caitlyn:Champion {name: 'Caitlyn', cost: 1})
        MERGE (chogath:Champion {name: "Cho'Gath", cost: 1})
        MERGE (corki:Champion {name: 'Corki', cost: 4})
        MERGE (diana:Champion {name: 'Diana', cost: 3})
           
        MERGE (ezreal:Champion {name: 'Ezreal', cost: 1})
        MERGE (fiora:Champion {name: 'Fiora', cost: 5})
        MERGE (fizz:Champion {name: 'Fizz', cost: 3})
        MERGE (gnar:Champion {name: 'Gnar', cost: 2})
           
        MERGE (gragas:Champion {name: 'Gragas', cost: 2})
        MERGE (graves:Champion {name: 'Graves', cost: 5})
        MERGE (gwen:Champion {name: 'Gwen', cost: 2})
        MERGE (illaoi:Champion {name: 'Illaoi', cost: 3})
           
        MERGE (jax:Champion {name: 'Jax', cost: 2})
        MERGE (jhin:Champion {name: 'Jhin', cost: 5})
        MERGE (jinx:Champion {name: 'Jinx', cost: 2})
        MERGE (kaisa:Champion {name: "Kai'Sa", cost: 3})
           
        MERGE (karma:Champion {name: 'Karma', cost: 4})
        MERGE (kindred:Champion {name: 'Kindred', cost: 4})
        MERGE (leblanc:Champion {name: 'LeBlanc', cost: 4})
        MERGE (leona:Champion {name: 'Leona', cost: 1})
           
        MERGE (lissandra:Champion {name: 'Lissandra', cost: 1})
        MERGE (lulu:Champion {name: 'Lulu', cost: 3})
        MERGE (maokai:Champion {name: 'Maokai', cost: 3})
        MERGE (master_yi:Champion {name: 'Master Yi', cost: 4})
           
        MERGE (meepsie:Champion {name: 'Meepsie', cost: 2})
        MERGE (milio:Champion {name: 'Milio', cost: 2})
        MERGE (miss_fortune:Champion {name: 'Miss Fortune', cost: 3})
        MERGE (mordekaiser:Champion {name: 'Mordekaiser', cost: 2})
           
        MERGE (morgana:Champion {name: 'Morgana', cost: 4})
        MERGE (nami:Champion {name: 'Nami', cost: 4})
        MERGE (nasus:Champion {name: 'Nasus', cost: 1})
        MERGE (nunu:Champion {name: 'Nunu', cost: 4})
           
        MERGE (ornn:Champion {name: 'Ornn', cost: 3})
        MERGE (pantheon:Champion {name: 'Pantheon', cost: 2})
        MERGE (poppy:Champion {name: 'Poppy', cost: 1})
        MERGE (pyke:Champion {name: 'Pyke', cost: 2})
           
        MERGE (rammus:Champion {name: 'Rammus', cost: 4})
        MERGE (reksai:Champion {name: 'RekSai', cost: 1})
        MERGE (rhaast:Champion {name: 'Rhaast', cost: 3})
        MERGE (riven:Champion {name: 'Riven', cost: 4})
           
        MERGE (samira:Champion {name: 'Samira', cost: 3})
        MERGE (shen:Champion {name: 'Shen', cost: 5})
        MERGE (sona:Champion {name: 'Sona', cost: 5})
        MERGE (tahm:Champion {name: 'Tahm Kench', cost: 4})
           
        MERGE (talon:Champion {name: 'Talon', cost: 1})
        MERGE (teemo:Champion {name: 'Teemo', cost: 1})
        MERGE (the_mighty_mech:Champion {name: 'The Mighty Mech', cost: 4})
        MERGE (twisted_fate:Champion {name: 'Twisted Fate', cost: 1})
           
        MERGE (urgot:Champion {name: 'Urgot', cost: 3})
        MERGE (veigar:Champion {name: 'Veigar', cost: 1})
        MERGE (vex:Champion {name: 'Vex', cost: 5})
        MERGE (viktor:Champion {name: 'Viktor', cost: 3})
           
        MERGE (xayah:Champion {name: 'Xayah', cost: 4})
        MERGE (zed:Champion {name: 'Zed', cost: 5})
        MERGE (zoe:Champion {name: 'Zoe', cost: 2})

        // Traits           
        MERGE (anima:Trait {name: 'Anima', breakpoints: [3, 6]})
        MERGE (arbiter:Trait {name: 'Arbiter', breakpoints: [2, 3]})
        MERGE (bastion:Trait {name: 'Bastion', breakpoints: [2, 4, 6]})
        MERGE (brawler:Trait {name: 'Brawler', breakpoints: [2, 4, 6]})
        MERGE (bulwark:Trait {name: 'Bulwark', breakpoints: [1]})
        MERGE (challenger:Trait {name: 'Challenger', breakpoints: [2, 3, 4, 5]})
        MERGE (commander:Trait {name: 'Commander', breakpoints: [1]})
        MERGE (conduit:Trait {name: 'Conduit', breakpoints: [2, 3, 4, 5]})
        MERGE (dark_lady:Trait {name: 'Dark Lady', breakpoints: [1]})
        MERGE (dark_star:Trait {name: 'Dark Star', breakpoints: [2, 4, 6, 9]})
        MERGE (divine_duelist:Trait {name: 'Divine Duelist', breakpoints: [1]})
        MERGE (doomer:Trait {name: 'Doomer', breakpoints: [1]})
        MERGE (eradicator:Trait {name: 'Eradicator', breakpoints: [1]})
        MERGE (factory_new:Trait {name: 'Factory New', breakpoints: [1]})
        MERGE (fateweaver:Trait {name: 'Fateweaver', breakpoints: [2, 4]})
        MERGE (galaxy_hunter:Trait {name: 'Galaxy Hunter', breakpoints: [1]})
        MERGE (gun_goddess:Trait {name: 'Gun Goddess', breakpoints: [1]})
        MERGE (marauder:Trait {name: 'Marauder', breakpoints: [2, 4, 6]})
        MERGE (mecha:Trait {name: 'Mecha', breakpoints: [3, 4, 6]})
        MERGE (meeple:Trait {name: 'Meeple', breakpoints: [3, 5, 7, 10]})
        MERGE (nova:Trait {name: 'N.O.V.A', breakpoints: [2, 5]})
        MERGE (oracle:Trait {name: 'Oracle', breakpoints: [1]})
        MERGE (party_animal:Trait {name: 'Party Animal', breakpoints: [1]})
        MERGE (primordian:Trait {name: 'Primordian', breakpoints: [2, 3]})
        MERGE (psionic:Trait {name: 'Psionic', breakpoints: [2, 4]})
        MERGE (redeemer:Trait {name: 'Redeemer', breakpoints: [1]})
        MERGE (replicator:Trait {name: 'Replicator', breakpoints: [2, 4]})
        MERGE (rogue:Trait {name: 'Rogue', breakpoints: [2, 3, 4, 5]})
        MERGE (shepherd:Trait {name: 'Shepherd', breakpoints: [3, 5, 7]})
        MERGE (sniper:Trait {name: 'Sniper', breakpoints: [2, 3, 4, 5]})
        MERGE (space_groove:Trait {name: 'Space Groove', breakpoints: [1, 3, 5, 7, 10]})
        MERGE (stargazer:Trait {name: 'Stargazer', breakpoints: [3]})
        MERGE (timebreaker:Trait {name: 'Timebreaker', breakpoints: [2, 3, 4]})
        MERGE (vanguard:Trait {name: 'Vanguard', breakpoints: [2, 4, 6]})
        MERGE (voyager:Trait {name: 'Voyager', breakpoints: [2, 3, 4, 5, 6]})
           
        
        // Relations
        MERGE (aatrox)-[:HAS_TRAIT]->(nova) MERGE (aatrox)-[:HAS_TRAIT]->(bastion)
        MERGE (akali)-[:HAS_TRAIT]->(nova) MERGE (akali)-[:HAS_TRAIT]->(marauder)
        MERGE (aurelion)-[:HAS_TRAIT]->(mecha) MERGE (aurelion)-[:HAS_TRAIT]->(conduit)
        MERGE (aurora)-[:HAS_TRAIT]->(anima) MERGE (aurora)-[:HAS_TRAIT]->(voyager)
           
        MERGE (bard)-[:HAS_TRAIT]->(meeple) MERGE (bard)-[:HAS_TRAIT]->(conduit)
        MERGE (belveth)-[:HAS_TRAIT]->(primordian) MERGE (belveth)-[:HAS_TRAIT]->(challenger) MERGE (belveth)-[:HAS_TRAIT]->(marauder)
        MERGE (blitzcrank)-[:HAS_TRAIT]->(party_animal) MERGE (blitzcrank)-[:HAS_TRAIT]->(space_groove) MERGE (blitzcrank)-[:HAS_TRAIT]->(vanguard)
        MERGE (briar)-[:HAS_TRAIT]->(anima) MERGE (briar)-[:HAS_TRAIT]->(primordian) MERGE (briar)-[:HAS_TRAIT]->(rogue)
           
        MERGE (caitlyn)-[:HAS_TRAIT]->(nova) MERGE (caitlyn)-[:HAS_TRAIT]->(fateweaver)
        MERGE (chogath)-[:HAS_TRAIT]->(dark_star) MERGE (chogath)-[:HAS_TRAIT]->(brawler)
        MERGE (corki)-[:HAS_TRAIT]->(meeple) MERGE (corki)-[:HAS_TRAIT]->(fateweaver)
        MERGE (diana)-[:HAS_TRAIT]->(arbiter) MERGE (diana)-[:HAS_TRAIT]->(challenger)
           
        MERGE (ezreal)-[:HAS_TRAIT]->(timebreaker) MERGE (ezreal)-[:HAS_TRAIT]->(sniper)
        MERGE (fiora)-[:HAS_TRAIT]->(divine_duelist) MERGE (fiora)-[:HAS_TRAIT]->(anima) MERGE (fiora)-[:HAS_TRAIT]->(marauder)
        MERGE (fizz)-[:HAS_TRAIT]->(meeple) MERGE (fizz)-[:HAS_TRAIT]->(rogue)
        MERGE (gnar)-[:HAS_TRAIT]->(meeple) MERGE (gnar)-[:HAS_TRAIT]->(sniper)
           
        MERGE (gragas)-[:HAS_TRAIT]->(psionic) MERGE (gragas)-[:HAS_TRAIT]->(brawler)
        MERGE (graves)-[:HAS_TRAIT]->(factory_new)
        MERGE (gwen)-[:HAS_TRAIT]->(space_groove) MERGE (gwen)-[:HAS_TRAIT]->(rogue)
        MERGE (illaoi)-[:HAS_TRAIT]->(anima) MERGE (illaoi)-[:HAS_TRAIT]->(vanguard) MERGE (illaoi)-[:HAS_TRAIT]->(shepherd)
           
        MERGE (jax)-[:HAS_TRAIT]->(stargazer) MERGE (jax)-[:HAS_TRAIT]->(bastion)
        MERGE (jhin)-[:HAS_TRAIT]->(dark_star) MERGE (jhin)-[:HAS_TRAIT]->(eradicator) MERGE (jhin)-[:HAS_TRAIT]->(sniper)
        MERGE (jinx)-[:HAS_TRAIT]->(anima) MERGE (jinx)-[:HAS_TRAIT]->(challenger)
        MERGE (kaisa)-[:HAS_TRAIT]->(dark_star) MERGE (kaisa)-[:HAS_TRAIT]->(rogue)
           
        MERGE (karma)-[:HAS_TRAIT]->(dark_star) MERGE (karma)-[:HAS_TRAIT]->(voyager)
        MERGE (kindred)-[:HAS_TRAIT]->(nova) MERGE (kindred)-[:HAS_TRAIT]->(challenger)
        MERGE (leblanc)-[:HAS_TRAIT]->(arbiter) MERGE (leblanc)-[:HAS_TRAIT]->(shepherd)
        MERGE (leona)-[:HAS_TRAIT]->(arbiter) MERGE (leona)-[:HAS_TRAIT]->(vanguard)
           
        MERGE (lissandra)-[:HAS_TRAIT]->(dark_star) MERGE (lissandra)-[:HAS_TRAIT]->(shepherd) MERGE (lissandra)-[:HAS_TRAIT]->(replicator)
        MERGE (lulu)-[:HAS_TRAIT]->(stargazer) MERGE (lulu)-[:HAS_TRAIT]->(replicator)
        MERGE (maokai)-[:HAS_TRAIT]->(nova) MERGE (maokai)-[:HAS_TRAIT]->(brawler)
        MERGE (master_yi)-[:HAS_TRAIT]->(psionic) MERGE (master_yi)-[:HAS_TRAIT]->(marauder)
           
        MERGE (meepsie)-[:HAS_TRAIT]->(meeple) MERGE (meepsie)-[:HAS_TRAIT]->(shepherd) MERGE (meepsie)-[:HAS_TRAIT]->(voyager)
        MERGE (milio)-[:HAS_TRAIT]->(timebreaker) MERGE (milio)-[:HAS_TRAIT]->(fateweaver)
        MERGE (miss_fortune)-[:HAS_TRAIT]->(gun_goddess) 
        // MERGE (miss_fortune)-[:HAS_TRAIT {state: 'optional'}]->(replicator) MERGE (miss_fortune)-[:HAS_TRAIT{state: 'optional'}]->(conduit) MERGE (miss_fortune)-[:HAS_TRAIT {state: 'optional'}]->(challenger)
        MERGE (mordekaiser)-[:HAS_TRAIT]->(dark_star) MERGE (mordekaiser)-[:HAS_TRAIT]->(conduit) MERGE (mordekaiser)-[:HAS_TRAIT]->(vanguard)
           
        MERGE (morgana)-[:HAS_TRAIT]->(dark_lady)
        MERGE (nami)-[:HAS_TRAIT]->(space_groove) MERGE (nami)-[:HAS_TRAIT]->(replicator)
        MERGE (nasus)-[:HAS_TRAIT]->(space_groove) MERGE (nasus)-[:HAS_TRAIT]->(vanguard)
        MERGE (nunu)-[:HAS_TRAIT]->(stargazer) MERGE (nunu)-[:HAS_TRAIT]->(vanguard)
           
        MERGE (ornn)-[:HAS_TRAIT]->(space_groove) MERGE (ornn)-[:HAS_TRAIT]->(bastion)
        MERGE (pantheon)-[:HAS_TRAIT]->(timebreaker) MERGE (pantheon)-[:HAS_TRAIT]->(brawler) MERGE (pantheon)-[:HAS_TRAIT]->(replicator)
        MERGE (poppy)-[:HAS_TRAIT]->(meeple) MERGE (poppy)-[:HAS_TRAIT]->(bastion)
        MERGE (pyke)-[:HAS_TRAIT]->(psionic) MERGE (pyke)-[:HAS_TRAIT]->(voyager)
           
        MERGE (rammus)-[:HAS_TRAIT]->(meeple) MERGE (rammus)-[:HAS_TRAIT]->(bastion)
        MERGE (reksai)-[:HAS_TRAIT]->(primordian) MERGE (reksai)-[:HAS_TRAIT]->(brawler)
        MERGE (rhaast)-[:HAS_TRAIT]->(redeemer)
        MERGE (riven)-[:HAS_TRAIT]->(timebreaker) MERGE (riven)-[:HAS_TRAIT]->(rogue)
           
        MERGE (samira)-[:HAS_TRAIT]->(space_groove) MERGE (samira)-[:HAS_TRAIT]->(sniper)
        MERGE (shen)-[:HAS_TRAIT]->(bulwark) MERGE (shen)-[:HAS_TRAIT]->(bastion)
        MERGE (sona)-[:HAS_TRAIT]->(commander) MERGE (sona)-[:HAS_TRAIT]->(psionic) MERGE (sona)-[:HAS_TRAIT]->(shepherd)
        MERGE (tahm)-[:HAS_TRAIT]->(oracle) MERGE (tahm)-[:HAS_TRAIT]->(brawler)
           
        MERGE (talon)-[:HAS_TRAIT]->(stargazer) MERGE (talon)-[:HAS_TRAIT]->(rogue)
        MERGE (teemo)-[:HAS_TRAIT]->(space_groove) MERGE (teemo)-[:HAS_TRAIT]->(shepherd)
        MERGE (the_mighty_mech)-[:HAS_TRAIT]->(mecha) MERGE (the_mighty_mech)-[:HAS_TRAIT]->(voyager)
        MERGE (twisted_fate)-[:HAS_TRAIT]->(stargazer) MERGE (twisted_fate)-[:HAS_TRAIT]->(fateweaver)
           
        MERGE (urgot)-[:HAS_TRAIT]->(mecha) MERGE (urgot)-[:HAS_TRAIT]->(brawler) MERGE (urgot)-[:HAS_TRAIT]->(marauder)
        MERGE (veigar)-[:HAS_TRAIT]->(meeple) MERGE (veigar)-[:HAS_TRAIT]->(replicator)
        MERGE (vex)-[:HAS_TRAIT]->(doomer)
        MERGE (viktor)-[:HAS_TRAIT]->(psionic) MERGE (viktor)-[:HAS_TRAIT]->(conduit)
           
        MERGE (xayah)-[:HAS_TRAIT]->(stargazer) MERGE (xayah)-[:HAS_TRAIT]->(sniper)
        MERGE (zed)-[:HAS_TRAIT]->(galaxy_hunter)
        MERGE (zoe)-[:HAS_TRAIT]->(arbiter) MERGE (zoe)-[:HAS_TRAIT]->(conduit)
        
        //Components
        MERGE (bf_sword:Component {name: 'B.F. Sword'})
        MERGE (recurve_bow:Component {name: 'Recurve Bow'})
        MERGE (needlessly_large_rod:Component {name: 'Needlessly Large Rod'})
        MERGE (tear_of_the_goddess:Component {name: 'Tear of the Goddess'})
        MERGE (chain_vest:Component {name: 'Chain Vest'})
        MERGE (negatron_cloak:Component {name: 'Negatron Cloak'})
        MERGE (giants_belt:Component {name: "Giant's Belt"})
        MERGE (sparring_gloves:Component {name: 'Sparring Gloves'})

        // Items
        // B.F. Sword
        MERGE (deathblade:Item {name: 'Deathblade'})
        MERGE (giant_slayer:Item {name: 'Giant Slayer'})
        MERGE (hextech_gunblade:Item {name: 'Hextech Gunblade'})
        MERGE (spear_of_shojin:Item {name: 'Spear of Shojin'})
        MERGE (edge_of_night:Item {name: 'Edge of Night'})
        MERGE (bloodthirster:Item {name: 'Bloodthirster'})
        MERGE (steraks_gage:Item {name: "Sterak's Gage"})
        MERGE (infinity_edge:Item {name: 'Infinity Edge'})

        // Recurve Bow
        MERGE (red_buff:Item {name: 'Red Buff'})
        MERGE (guinsoos_rageblade:Item {name: "Guinsoo's Rageblade"})
        MERGE (void_staff:Item {name: 'Void Staff'})
        MERGE (titans_resolve:Item {name: "Titan's Resolve"})
        MERGE (krakens_fury:Item {name: "Kraken's Fury"})
        MERGE (nashors_tooth:Item {name: "Nashor's Tooth"})
        MERGE (last_whisper:Item {name: 'Last Whisper'})

        // Needlessly Large Rod
        MERGE (rabadons_deathcap:Item {name: "Rabadon's Deathcap"})
        MERGE (archangels_staff:Item {name: "Archangel's Staff"})
        MERGE (crownguard:Item {name: 'Crownguard'})
        MERGE (ionic_spark:Item {name: 'Ionic Spark'})
        MERGE (morellonomicon:Item {name: 'Morellonomicon'})
        MERGE (jeweled_gauntlet:Item {name: 'Jeweled Gauntlet'})

        // Tear of the Goddess
        MERGE (blue_buff:Item {name: 'Blue Buff'})
        MERGE (protectors_vow:Item {name: "Protector's Vow"})
        MERGE (adaptive_helm:Item {name: 'Adaptive Helm'})
        MERGE (spirit_visage:Item {name: 'Spirit Visage'})
        MERGE (hand_of_justice:Item {name: 'Hand of Justice'})

        // Chain Vest
        MERGE (bramble_vest:Item {name: 'Bramble Vest'})
        MERGE (gargoyle_stoneplate:Item {name: 'Gargoyle Stoneplate'})
        MERGE (sunfire_cape:Item {name: 'Sunfire Cape'})
        MERGE (steadfast_heart:Item {name: 'Steadfast Heart'})

        // Negatron Cloak
        MERGE (dragons_claw:Item {name: "Dragon's Claw"})
        MERGE (evenshroud:Item {name: 'Evenshroud'})
        MERGE (quicksilver:Item {name: 'Quicksilver'})

        // Giant's Belt
        MERGE (warmogs_armor:Item {name: "Warmog's Armor"})
        MERGE (strikers_flail:Item {name: "Striker's Flail"})

        // Sparring Gloves
        MERGE (thiefs_gloves:Item {name: "Thief's Gloves"})

        // B.F. Sword
        MERGE (deathblade)-[:REQUIRES {count: 2}]->(bf_sword)
        MERGE (giant_slayer)-[:REQUIRES]->(bf_sword) MERGE (giant_slayer)-[:REQUIRES]->(recurve_bow)
        MERGE (hextech_gunblade)-[:REQUIRES]->(bf_sword) MERGE (hextech_gunblade)-[:REQUIRES]->(needlessly_large_rod)
        MERGE (spear_of_shojin)-[:REQUIRES]->(bf_sword) MERGE (spear_of_shojin)-[:REQUIRES]->(tear_of_the_goddess)
        MERGE (edge_of_night)-[:REQUIRES]->(bf_sword) MERGE (edge_of_night)-[:REQUIRES]->(chain_vest)
        MERGE (bloodthirster)-[:REQUIRES]->(bf_sword) MERGE (bloodthirster)-[:REQUIRES]->(negatron_cloak)
        MERGE (steraks_gage)-[:REQUIRES]->(bf_sword) MERGE (steraks_gage)-[:REQUIRES]->(giants_belt)
        MERGE (infinity_edge)-[:REQUIRES]->(bf_sword) MERGE (infinity_edge)-[:REQUIRES]->(sparring_gloves)

        // Recurve Bow
        MERGE (red_buff)-[:REQUIRES {count: 2}]->(recurve_bow)
        MERGE (guinsoos_rageblade)-[:REQUIRES]->(recurve_bow) MERGE (guinsoos_rageblade)-[:REQUIRES]->(needlessly_large_rod)
        MERGE (void_staff)-[:REQUIRES]->(recurve_bow) MERGE (void_staff)-[:REQUIRES]->(tear_of_the_goddess)
        MERGE (titans_resolve)-[:REQUIRES]->(recurve_bow) MERGE (titans_resolve)-[:REQUIRES]->(chain_vest)
        MERGE (krakens_fury)-[:REQUIRES]->(recurve_bow) MERGE (krakens_fury)-[:REQUIRES]->(negatron_cloak)
        MERGE (nashors_tooth)-[:REQUIRES]->(recurve_bow) MERGE (nashors_tooth)-[:REQUIRES]->(giants_belt)
        MERGE (last_whisper)-[:REQUIRES]->(recurve_bow) MERGE (last_whisper)-[:REQUIRES]->(sparring_gloves)

        // Needlessly Large Rod
        MERGE (rabadons_deathcap)-[:REQUIRES {count: 2}]->(needlessly_large_rod)
        MERGE (archangels_staff)-[:REQUIRES]->(needlessly_large_rod) MERGE (archangels_staff)-[:REQUIRES]->(tear_of_the_goddess)
        MERGE (crownguard)-[:REQUIRES]->(needlessly_large_rod) MERGE (crownguard)-[:REQUIRES]->(chain_vest)
        MERGE (ionic_spark)-[:REQUIRES]->(needlessly_large_rod) MERGE (ionic_spark)-[:REQUIRES]->(negatron_cloak)
        MERGE (morellonomicon)-[:REQUIRES]->(needlessly_large_rod) MERGE (morellonomicon)-[:REQUIRES]->(giants_belt)
        MERGE (jeweled_gauntlet)-[:REQUIRES]->(needlessly_large_rod) MERGE (jeweled_gauntlet)-[:REQUIRES]->(sparring_gloves)

        // Tear of the Goddess
        MERGE (blue_buff)-[:REQUIRES {count: 2}]->(tear_of_the_goddess)
        MERGE (protectors_vow)-[:REQUIRES]->(tear_of_the_goddess) MERGE (protectors_vow)-[:REQUIRES]->(chain_vest)
        MERGE (adaptive_helm)-[:REQUIRES]->(tear_of_the_goddess) MERGE (adaptive_helm)-[:REQUIRES]->(negatron_cloak)
        MERGE (spirit_visage)-[:REQUIRES]->(tear_of_the_goddess) MERGE (spirit_visage)-[:REQUIRES]->(giants_belt)
        MERGE (hand_of_justice)-[:REQUIRES]->(tear_of_the_goddess) MERGE (hand_of_justice)-[:REQUIRES]->(sparring_gloves)

        // Chain Vest
        MERGE (bramble_vest)-[:REQUIRES {count: 2}]->(chain_vest)
        MERGE (gargoyle_stoneplate)-[:REQUIRES]->(chain_vest) MERGE (gargoyle_stoneplate)-[:REQUIRES]->(negatron_cloak)
        MERGE (sunfire_cape)-[:REQUIRES]->(chain_vest) MERGE (sunfire_cape)-[:REQUIRES]->(giants_belt)
        MERGE (steadfast_heart)-[:REQUIRES]->(chain_vest) MERGE (steadfast_heart)-[:REQUIRES]->(sparring_gloves)

        // Negatron Cloak
        MERGE (dragons_claw)-[:REQUIRES {count: 2}]->(negatron_cloak)
        MERGE (evenshroud)-[:REQUIRES]->(negatron_cloak) MERGE (evenshroud)-[:REQUIRES]->(giants_belt)
        MERGE (quicksilver)-[:REQUIRES]->(negatron_cloak) MERGE (quicksilver)-[:REQUIRES]->(sparring_gloves)

        // Giant's Belt
        MERGE (warmogs_armor)-[:REQUIRES {count: 2}]->(giants_belt)
        MERGE (strikers_flail)-[:REQUIRES]->(giants_belt) MERGE (strikers_flail)-[:REQUIRES]->(sparring_gloves)

        // Sparring Gloves
        MERGE (thiefs_gloves)-[:REQUIRES {count: 2}]->(sparring_gloves)

        // roles
        MERGE (attack_tank:Role {name: 'Attack Tank'})
        MERGE (attack_fighter:Role {name: 'Attack Fighter'})
        MERGE (attack_caster:Role {name: 'Attack Caster'})
        MERGE (attack_marksman:Role {name: 'Attack Marksman'})
        MERGE (attack_assassin:Role {name: 'Attack Assassin'})
        MERGE (attack_specialist:Role {name: 'Attack Specialist'})
        MERGE (magic_tank:Role {name: 'Magic Tank'})
        MERGE (magic_fighter:Role {name: 'Magic Fighter'})
        MERGE (magic_caster:Role {name: 'Magic Caster'})
        MERGE (magic_marksman:Role {name: 'Magic Marksman'})
        MERGE (magic_assassin:Role {name: 'Magic Assassin'})
        MERGE (hybrid_fighter:Role {name: 'Hybrid Fighter'})

        MERGE (bard)-[:HAS_ROLE]->(magic_caster)
        MERGE (blitzcrank)-[:HAS_ROLE]->(magic_fighter)
        MERGE (fiora)-[:HAS_ROLE]->(attack_fighter)
        MERGE (graves)-[:HAS_ROLE]->(attack_marksman)
        MERGE (jhin)-[:HAS_ROLE]->(attack_marksman)
        MERGE (shen)-[:HAS_ROLE]->(magic_fighter)
        MERGE (sona)-[:HAS_ROLE]->(magic_caster)
        MERGE (vex)-[:HAS_ROLE]->(magic_marksman)
        MERGE (zed)-[:HAS_ROLE]->(attack_fighter)

        MERGE (aurelion)-[:HAS_ROLE]->(magic_caster)
        MERGE (corki)-[:HAS_ROLE]->(attack_caster)
        MERGE (karma)-[:HAS_ROLE]->(magic_caster)
        MERGE (kindred)-[:HAS_ROLE]->(attack_marksman)
        MERGE (leblanc)-[:HAS_ROLE]->(magic_marksman)
        MERGE (master_yi)-[:HAS_ROLE]->(attack_fighter)
        MERGE (morgana)-[:HAS_ROLE]->(magic_tank)
        MERGE (nami)-[:HAS_ROLE]->(magic_caster)
        MERGE (nunu)-[:HAS_ROLE]->(magic_tank)
        MERGE (rammus)-[:HAS_ROLE]->(magic_tank)
        MERGE (riven)-[:HAS_ROLE]->(hybrid_fighter)
        MERGE (tahm)-[:HAS_ROLE]->(magic_tank)
        MERGE (the_mighty_mech)-[:HAS_ROLE]->(attack_tank)
        MERGE (xayah)-[:HAS_ROLE]->(attack_marksman)

        MERGE (aurora)-[:HAS_ROLE]->(magic_caster)
        MERGE (diana)-[:HAS_ROLE]->(magic_fighter)
        MERGE (fizz)-[:HAS_ROLE]->(magic_assassin)
        MERGE (illaoi)-[:HAS_ROLE]->(magic_tank)
        MERGE (kaisa)-[:HAS_ROLE]->(attack_caster)
        MERGE (lulu)-[:HAS_ROLE]->(magic_caster)
        MERGE (maokai)-[:HAS_ROLE]->(magic_tank)
        MERGE (miss_fortune)-[:HAS_ROLE]->(attack_caster)
        MERGE (ornn)-[:HAS_ROLE]->(magic_tank)
        MERGE (rhaast)-[:HAS_ROLE]->(attack_tank)
        MERGE (samira)-[:HAS_ROLE]->(attack_caster)
        MERGE (urgot)-[:HAS_ROLE]->(attack_fighter)
        MERGE (viktor)-[:HAS_ROLE]->(magic_caster)

        MERGE (akali)-[:HAS_ROLE]->(attack_fighter)
        MERGE (belveth)-[:HAS_ROLE]->(attack_fighter)
        MERGE (gnar)-[:HAS_ROLE]->(attack_specialist)
        MERGE (gragas)-[:HAS_ROLE]->(magic_tank)
        MERGE (gwen)-[:HAS_ROLE]->(magic_assassin)
        MERGE (jax)-[:HAS_ROLE]->(magic_tank)
        MERGE (jinx)-[:HAS_ROLE]->(attack_marksman)
        MERGE (meepsie)-[:HAS_ROLE]->(magic_tank)
        MERGE (milio)-[:HAS_ROLE]->(magic_caster)
        MERGE (mordekaiser)-[:HAS_ROLE]->(magic_tank)
        MERGE (pantheon)-[:HAS_ROLE]->(attack_tank)
        MERGE (pyke)-[:HAS_ROLE]->(attack_assassin)
        MERGE (zoe)-[:HAS_ROLE]->(magic_caster)

        MERGE (aatrox)-[:HAS_ROLE]->(attack_tank)
        MERGE (briar)-[:HAS_ROLE]->(attack_fighter)
        MERGE (caitlyn)-[:HAS_ROLE]->(attack_specialist)
        MERGE (chogath)-[:HAS_ROLE]->(magic_tank)
        MERGE (ezreal)-[:HAS_ROLE]->(attack_caster)
        MERGE (leona)-[:HAS_ROLE]->(magic_tank)
        MERGE (lissandra)-[:HAS_ROLE]->(magic_caster)
        MERGE (nasus)-[:HAS_ROLE]->(magic_tank)
        MERGE (poppy)-[:HAS_ROLE]->(magic_tank)
        MERGE (reksai)-[:HAS_ROLE]->(magic_tank)
        MERGE (talon)-[:HAS_ROLE]->(attack_assassin)
        MERGE (teemo)-[:HAS_ROLE]->(magic_marksman)
        MERGE (twisted_fate)-[:HAS_ROLE]->(magic_caster)
        MERGE (veigar)-[:HAS_ROLE]->(magic_caster)
           
        // 1. Attack Tank
        MERGE (warmogs_armor)-[:RECOMMENDED_FOR]->(attack_tank)
        MERGE (gargoyle_stoneplate)-[:RECOMMENDED_FOR]->(attack_tank)
        MERGE (spirit_visage)-[:RECOMMENDED_FOR]->(attack_tank)
        MERGE (dragons_claw)-[:RECOMMENDED_FOR]->(attack_tank)
        MERGE (evenshroud)-[:RECOMMENDED_FOR]->(attack_tank)
        MERGE (bramble_vest)-[:RECOMMENDED_FOR]->(attack_tank)
        MERGE (sunfire_cape)-[:RECOMMENDED_FOR]->(attack_tank)
        MERGE (protectors_vow)-[:RECOMMENDED_FOR]->(attack_tank)
        
        // 2. Attack Fighter
        MERGE (bloodthirster)-[:RECOMMENDED_FOR]->(attack_fighter)
        MERGE (titans_resolve)-[:RECOMMENDED_FOR]->(attack_fighter)
        MERGE (steraks_gage)-[:RECOMMENDED_FOR]->(attack_fighter)
        MERGE (quicksilver)-[:RECOMMENDED_FOR]->(attack_fighter)
        MERGE (hand_of_justice)-[:RECOMMENDED_FOR]->(attack_fighter)
        MERGE (giant_slayer)-[:RECOMMENDED_FOR]->(attack_fighter)
        MERGE (edge_of_night)-[:RECOMMENDED_FOR]->(attack_fighter)
        MERGE (last_whisper)-[:RECOMMENDED_FOR]->(attack_fighter)
        
        // 3. Attack Caster
        MERGE (blue_buff)-[:RECOMMENDED_FOR]->(attack_caster)
        MERGE (spear_of_shojin)-[:RECOMMENDED_FOR]->(attack_caster)
        MERGE (deathblade)-[:RECOMMENDED_FOR]->(attack_caster)
        MERGE (infinity_edge)-[:RECOMMENDED_FOR]->(attack_caster)
        MERGE (hand_of_justice)-[:RECOMMENDED_FOR]->(attack_caster)
        MERGE (red_buff)-[:RECOMMENDED_FOR]->(attack_caster)
        MERGE (giant_slayer)-[:RECOMMENDED_FOR]->(attack_caster)
        MERGE (strikers_flail)-[:RECOMMENDED_FOR]->(attack_caster)
        
        // 4. Attack Marksman
        MERGE (guinsoos_rageblade)-[:RECOMMENDED_FOR]->(attack_marksman)
        MERGE (deathblade)-[:RECOMMENDED_FOR]->(attack_marksman)
        MERGE (krakens_fury)-[:RECOMMENDED_FOR]->(attack_marksman)
        MERGE (last_whisper)-[:RECOMMENDED_FOR]->(attack_marksman)
        MERGE (giant_slayer)-[:RECOMMENDED_FOR]->(attack_marksman)
        MERGE (infinity_edge)-[:RECOMMENDED_FOR]->(attack_marksman)
        MERGE (strikers_flail)-[:RECOMMENDED_FOR]->(attack_marksman)
        MERGE (red_buff)-[:RECOMMENDED_FOR]->(attack_marksman)
        
        // 5. Attack Assassin
        MERGE (infinity_edge)-[:RECOMMENDED_FOR]->(attack_assassin)
        MERGE (hand_of_justice)-[:RECOMMENDED_FOR]->(attack_assassin)
        MERGE (giant_slayer)-[:RECOMMENDED_FOR]->(attack_assassin)
        MERGE (edge_of_night)-[:RECOMMENDED_FOR]->(attack_assassin)
        MERGE (steraks_gage)-[:RECOMMENDED_FOR]->(attack_assassin)
        MERGE (last_whisper)-[:RECOMMENDED_FOR]->(attack_assassin)
        MERGE (strikers_flail)-[:RECOMMENDED_FOR]->(attack_assassin)
        MERGE (bloodthirster)-[:RECOMMENDED_FOR]->(attack_assassin)
        
        // 6. Attack Specialist
        MERGE (infinity_edge)-[:RECOMMENDED_FOR]->(attack_specialist)
        MERGE (last_whisper)-[:RECOMMENDED_FOR]->(attack_specialist)
        MERGE (giant_slayer)-[:RECOMMENDED_FOR]->(attack_specialist)
        MERGE (deathblade)-[:RECOMMENDED_FOR]->(attack_specialist)
        MERGE (krakens_fury)-[:RECOMMENDED_FOR]->(attack_specialist)
        MERGE (strikers_flail)-[:RECOMMENDED_FOR]->(attack_specialist)
        MERGE (red_buff)-[:RECOMMENDED_FOR]->(attack_specialist)
        MERGE (guinsoos_rageblade)-[:RECOMMENDED_FOR]->(attack_specialist)
        
        // 7. Magic Tank
        MERGE (warmogs_armor)-[:RECOMMENDED_FOR]->(magic_tank)
        MERGE (gargoyle_stoneplate)-[:RECOMMENDED_FOR]->(magic_tank)
        MERGE (spirit_visage)-[:RECOMMENDED_FOR]->(magic_tank)
        MERGE (evenshroud)-[:RECOMMENDED_FOR]->(magic_tank)
        MERGE (dragons_claw)-[:RECOMMENDED_FOR]->(magic_tank)
        MERGE (bramble_vest)-[:RECOMMENDED_FOR]->(magic_tank)
        MERGE (sunfire_cape)-[:RECOMMENDED_FOR]->(magic_tank)
        MERGE (protectors_vow)-[:RECOMMENDED_FOR]->(magic_tank)
        
        // 8. Magic Fighter
        MERGE (hand_of_justice)-[:RECOMMENDED_FOR]->(magic_fighter)
        MERGE (jeweled_gauntlet)-[:RECOMMENDED_FOR]->(magic_fighter)
        MERGE (ionic_spark)-[:RECOMMENDED_FOR]->(magic_fighter)
        MERGE (edge_of_night)-[:RECOMMENDED_FOR]->(magic_fighter)
        MERGE (giant_slayer)-[:RECOMMENDED_FOR]->(magic_fighter)
        MERGE (titans_resolve)-[:RECOMMENDED_FOR]->(magic_fighter)
        MERGE (rabadons_deathcap)-[:RECOMMENDED_FOR]->(magic_fighter)
        MERGE (bloodthirster)-[:RECOMMENDED_FOR]->(magic_fighter)
        
        // 9. Magic Caster
        MERGE (blue_buff)-[:RECOMMENDED_FOR]->(magic_caster)
        MERGE (adaptive_helm)-[:RECOMMENDED_FOR]->(magic_caster)
        MERGE (jeweled_gauntlet)-[:RECOMMENDED_FOR]->(magic_caster)
        MERGE (hextech_gunblade)-[:RECOMMENDED_FOR]->(magic_caster)
        MERGE (morellonomicon)-[:RECOMMENDED_FOR]->(magic_caster)
        MERGE (rabadons_deathcap)-[:RECOMMENDED_FOR]->(magic_caster)
        MERGE (void_staff)-[:RECOMMENDED_FOR]->(magic_caster)
        MERGE (nashors_tooth)-[:RECOMMENDED_FOR]->(magic_caster)
        
        // 10. Magic Marksman
        MERGE (guinsoos_rageblade)-[:RECOMMENDED_FOR]->(magic_marksman)
        MERGE (nashors_tooth)-[:RECOMMENDED_FOR]->(magic_marksman)
        MERGE (void_staff)-[:RECOMMENDED_FOR]->(magic_marksman)
        MERGE (archangels_staff)-[:RECOMMENDED_FOR]->(magic_marksman)
        MERGE (rabadons_deathcap)-[:RECOMMENDED_FOR]->(magic_marksman)
        MERGE (hextech_gunblade)-[:RECOMMENDED_FOR]->(magic_marksman)
        MERGE (jeweled_gauntlet)-[:RECOMMENDED_FOR]->(magic_marksman)
        MERGE (giant_slayer)-[:RECOMMENDED_FOR]->(magic_marksman)
        
        // 11. Magic Assassin
        MERGE (hand_of_justice)-[:RECOMMENDED_FOR]->(magic_assassin)
        MERGE (jeweled_gauntlet)-[:RECOMMENDED_FOR]->(magic_assassin)
        MERGE (ionic_spark)-[:RECOMMENDED_FOR]->(magic_assassin)
        MERGE (edge_of_night)-[:RECOMMENDED_FOR]->(magic_assassin)
        MERGE (hextech_gunblade)-[:RECOMMENDED_FOR]->(magic_assassin)
        MERGE (giant_slayer)-[:RECOMMENDED_FOR]->(magic_assassin)
        MERGE (rabadons_deathcap)-[:RECOMMENDED_FOR]->(magic_assassin)
        MERGE (bloodthirster)-[:RECOMMENDED_FOR]->(magic_assassin)
        
        // 12. Hybrid Fighter
        MERGE (bloodthirster)-[:RECOMMENDED_FOR]->(hybrid_fighter)
        MERGE (titans_resolve)-[:RECOMMENDED_FOR]->(hybrid_fighter)
        MERGE (hand_of_justice)-[:RECOMMENDED_FOR]->(hybrid_fighter)
        MERGE (edge_of_night)-[:RECOMMENDED_FOR]->(hybrid_fighter)
        MERGE (quicksilver)-[:RECOMMENDED_FOR]->(hybrid_fighter)
        MERGE (giant_slayer)-[:RECOMMENDED_FOR]->(hybrid_fighter)
        MERGE (strikers_flail)-[:RECOMMENDED_FOR]->(hybrid_fighter)
        MERGE (hextech_gunblade)-[:RECOMMENDED_FOR]->(hybrid_fighter)
    """)

@router.get("/init-data")
def init_data():
    try:
        driver = get_db()
        with driver.session() as session:
            session.execute_write(create_data)
        return {"status": "Dane zostały pomyślnie dodane do grafu!"}
    except Exception as e:
        return {"status": "Wystąpił błąd podczas dodawania danych", "details": str(e)}