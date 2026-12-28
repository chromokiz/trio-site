import requests
import bs4
import pathlib

def GrabPage(url : str):
    response = requests.get(url)
    soup = bs4.BeautifulSoup(response.text, features="html.parser")
    return soup

imgSource = "https://wiki.leagueoflegends.com"
def DownloadImage(path : str, filename : str):
    fileLocation = "backend/downloadedData/images/"+filename
    path = pathlib.Path(__file__).parent / "downloadedData" / "images"

    if path.exists():
        print("yea")
        return
    
    response = requests.get(imgSource+path)
    response.raise_for_status()
    
    with open(fileLocation, "wb") as file:
        file.write(response.content)

def CollectItems(soup : bs4.BeautifulSoup):
    items = soup.select(".item-icon")
    itemList = []
    for item in items:
        itemName = item.get("data-item")
        itemList.append(itemName)
        DownloadImage(item.select_one("img").get("src"),itemName+".png")
    return itemList

soup = GrabPage("https://wiki.leagueoflegends.com/en-us/Item")
itemList = CollectItems(soup)