import requests
import bs4
import pathlib
from . import DatabaseManager

def GrabPage(url : str):
    response = requests.get(url)
    soup = bs4.BeautifulSoup(response.text, features="html.parser")
    return soup

ImageSource = "https://wiki.leagueoflegends.com"
def DownloadImage(path : str, filename : str):
    filename = filename.lower()
    fileLocation = "backend/downloadedData/images/"+filename

    filePath = pathlib.Path(__file__).parent / "downloadedData" / "images" / filename
    folderPath = pathlib.Path(__file__).parent / "downloadedData" / "images"
    folderPath.mkdir(parents=True, exist_ok=True)

    #dont redownload images
    if filePath.exists():
        return
    
    response = requests.get(ImageSource+path)
    response.raise_for_status()
    
    with open(fileLocation, "wb") as file:
        file.write(response.content)

def CollectItems(soup : bs4.BeautifulSoup):
    categoryList = []
    categoryList.append(soup.find("dt", string="Starter items"))
    categoryList.append(soup.find("dt", string="Potions and Consumables"))
    categoryList.append(soup.find("dt", string="Trinkets"))
    categoryList.append(soup.find("dt", string="Boots"))
    categoryList.append(soup.find("dt", string="Basic items"))
    categoryList.append(soup.find("dt", string="Epic items"))
    categoryList.append(soup.find("dt", string="Legendary items"))
    
    itemList = []
    for category in categoryList:
        if category==None:
            continue
        parent = category.parent
        pageItemList = parent.find_next("div", class_="tlist")
        items = pageItemList.select(".item-icon")
        for item in items:
            itemName = item.get("data-item")
            if "classic" not in item.get("data-modes", ""):
                continue
            itemList.append(itemName)
            DownloadImage(item.select_one("img").get("src"),itemName+".png")
    return itemList

convertDict = {
    "attack damage": "attackDamage"
}

ItemSource = "https://wiki.leagueoflegends.com/en-us/"
def getItemStats(item):
    itemWithSpace = item
    item = item.replace(" ","_")
    foundItem = DatabaseManager.GetItemByName(itemWithSpace)
    if not foundItem:
        print("collecting page... "+item)
        response = requests.get(ItemSource+item)
        response.raise_for_status()
        soup = bs4.BeautifulSoup(response.text, features="html.parser")

        statList = {}

        baseStatsHTML = soup.select_one(".tabbertab[data-title='Base']")
        if baseStatsHTML != None:
            baseStatsList = baseStatsHTML.select(".infobox-data-value")
            for stat in baseStatsList:
                link = stat.find("a")
                link.unwrap()
                statText = stat.get_text(" ", strip=True)
                splitLocation = statText.find(" ")
                statName = statText[splitLocation+1:]
                statAmount = statText[0:splitLocation]
                if statAmount.find("%")!=-1 and statName == "movement speed":
                    statName = "movement speed percent"
                if statAmount.find("%")!=-1 and statName == "magic penetration":
                    statName = "magic penetration percent"
                statAmount = statAmount.replace("+","")
                statAmount = statAmount.replace("%","")
                statList[statName] = statAmount
        else:
            stats = soup.select(".infobox-section-stacked .infobox-data-row")
            for stat in stats:
                statText = stat.select_one(".infobox-data-value").get_text(" ", strip=True)
                splitLocation = statText.find(" ")
                statName = statText[splitLocation+1:]
                statAmount = statText[0:splitLocation]
                if statAmount.find("%")!=-1 and statName == "movement speed":
                    statName = "movement speed percent"
                if statAmount.find("%")!=-1 and statName == "magic penetration":
                    statName = "magic penetration percent"
                statAmount = statAmount.replace("+","")
                statAmount = statAmount.replace("%","")
                statList[statName] = statAmount

        passiveList = []
        passiveDiv = soup.find("div", string="Passive")
        if passiveDiv != None:
            passiveListHTML = passiveDiv.find_next("div", class_="infobox-section").select(".infobox-data-value")
            for passiveAbility in passiveListHTML:
                for img in passiveAbility.find_all("img"):
                    if "Melee" in img.get("alt",""):
                        img.replace_with("(Melee)")
                    elif "Ranged" in img.get("alt",""):
                        img.replace_with("(Ranged)")


                text = passiveAbility.get_text(" ", strip=True)
                passiveList.append(text)

        active = ""
        activeDiv = soup.find("div", string="Active")
        if activeDiv != None:
            activeStat = activeDiv.find_next("div", class_="infobox-section").select_one(".infobox-data-value")
            active = activeStat.get_text(" ", strip=True)

        limitation = ""
        limitDiv = soup.find("div", string="Limitations")
        if limitDiv != None:
            limitStat = limitDiv.find_next("div", class_="infobox-section").select_one(".infobox-data-value")
            limitation = limitStat.get_text(" ", strip=True)

        idDiv = soup.find("div", string="ID")
        idValue = idDiv.find_next("div", class_="infobox-data-value").text

        costDiv = soup.find("div", string="Cost")
        costValue = costDiv.find_next("div", class_="infobox-data-value").text

        CreateItemHelper(itemWithSpace, idValue, statList, active, passiveList, limitation, costValue)


def CreateItemHelper(name,id,stats,active,passives,limitation,cost):
    joinedPassives = " ඞ ".join(passives)
    DatabaseManager.AddItem(id=id, itemName=name, cost=cost, stats=stats, actives=active, passives=joinedPassives, limitation=limitation)

soup = GrabPage("https://wiki.leagueoflegends.com/en-us/Item")
itemList = CollectItems(soup)
for item in itemList:
    getItemStats(item)