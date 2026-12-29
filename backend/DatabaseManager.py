import sqlite3
from pathlib import Path
import datetime

rootDir = Path(__file__).parent
dbPath = rootDir / "downloadedData" / "database" / "data.db"
dbPath.parent.mkdir(parents=True, exist_ok=True)

def InitDatabase():
    database = sqlite3.connect(dbPath)
    database.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY,
            itemName TEXT NOT NULL UNIQUE,
            cost INTEGER NOT NULL,

            attackDamage INT NOT NULL,
            criticalStrike INT NOT NULL,
            attackSpeed INT NOT NULL,
            
            armorPenetration INT NOT NULL,
            lethality INT NOT NULL,

            abilityPower INT NOT NULL,

            mana INT NOT NULL,
            manaRegeneration INT NOT NULL,

            magicPenetration INT NOT NULL,
            magicLethality INT NOT NULL,

            health INT NOT NULL,
            healthRegeneration INT NOT NULL,

            armor INT NOT NULL,
            magicResistance INT NOT NULL,
            abilityHaste INT NOT NULL,

            movementSpeed INT NOT NULL,
            percentMovementSpeed INT NOT NULL,

            lifeSteal INT NOT NULL,
            omnivamp INT NOT NULL,

            healAndShieldPower INT NOT NULL,
            tenacity INT NOT NULL,

            actives TEXT NOT NULL,
            passives TEXT NOT NULL,
            limitation INT NOT NULL
        );
    """)

def GetItemByName(itemName):
    database = sqlite3.connect(dbPath)
    database.row_factory = sqlite3.Row
    result = database.execute(
        "SELECT * FROM items WHERE itemName = ?",
        (itemName,)
    ).fetchone()

    database.close()
    return result

def GetItemById(itemId):
    database = sqlite3.connect(dbPath)
    database.row_factory = sqlite3.Row
    result = database.execute(
        "SELECT * FROM items WHERE id = ?",
        (itemId,)
    ).fetchone()
    database.close()
    return result

def GetItemsByStat(statName):
    allStats = GetStats()
    if statName not in allStats:
        return
    database = sqlite3.connect(dbPath)
    database.row_factory = sqlite3.Row
    result = database.execute(
        f"SELECT * FROM items WHERE {statName} > 0 ORDER BY {statName} DESC",
    ).fetchall()
    database.close()

    itemList = []
    for item in result:
        itemList.append(dict(item))    
    
    return itemList

def GetStats():
    database = sqlite3.connect(dbPath)
    result = database.execute(
        "SELECT name FROM pragma_table_info('items')",
    ).fetchall()
    database.close()
    statList = []

    for stat in result:
        statList.append(stat[0])

    return statList

def GetAllItems():
    database = sqlite3.connect(dbPath)
    database.row_factory = sqlite3.Row
    result = database.execute(
        "SELECT id, itemName FROM items",
    ).fetchall()
    database.close()
    return result

def AddItem(id, itemName, cost=0, stats = {}, actives = "", passives="", limitation=""):
    attackDamage=stats.get("attack damage", 0)
    criticalStrike=stats.get("critical strike chance", 0)
    attackSpeed=stats.get("attack speed", 0)
    armorPenetration=stats.get("armor penetration", 0)
    lethality=stats.get("lethality", 0)
    abilityPower=stats.get("ability power", 0)
    mana=stats.get("mana", 0)
    manaRegeneration=stats.get("base mana regeneration", 0)
    magicPenetration=stats.get("magic penetration percent", 0)
    magicLethality=stats.get("magic penetration", 0)
    health=stats.get("health", 0)
    healthRegeneration=stats.get("base health regeneration", 0)
    armor=stats.get("armor", 0)
    magicResistance=stats.get("magic resistance", 0)
    abilityHaste=stats.get("ability haste", 0)
    movementSpeed=stats.get("movement speed", 0)
    percentMovementSpeed=stats.get("movement speed percent", 0)
    lifeSteal=stats.get("life steal", 0)
    omnivamp=stats.get("omnivamp", 0)
    healAndShieldPower=stats.get("heal and shield power", 0)
    tenacity=stats.get("tenacity", 0)

    if id == None or itemName == None:
        return
    database = sqlite3.connect(dbPath)
    try:
        cursor = database.execute(
            "INSERT INTO items (id, itemName, cost, attackDamage, criticalStrike, attackSpeed, armorPenetration, lethality, abilityPower, mana, manaRegeneration, magicPenetration, magicLethality, health, healthRegeneration, armor, magicResistance, abilityHaste, movementSpeed, percentMovementSpeed, lifeSteal, omnivamp, healAndShieldPower, tenacity, actives, passives, limitation) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (id, itemName, cost, attackDamage, criticalStrike, attackSpeed, armorPenetration, lethality, abilityPower, mana, manaRegeneration, magicPenetration, magicLethality, health, healthRegeneration, armor, magicResistance, abilityHaste, movementSpeed, percentMovementSpeed, lifeSteal, omnivamp, healAndShieldPower, tenacity, actives, passives, limitation)
        )
        database.commit()
        return
    except sqlite3.IntegrityError:
        return 
    finally:
        database.close()

InitDatabase()