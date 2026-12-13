from dotenv import load_dotenv
from boat import Boat
from henter import henter
import os
from map import create_map
import time
import requests

load_dotenv()

def upload(navn, data):
    r = requests.put(f"{os.environ["AZURE_CONNECTION_STRING"]}/{navn}{os.environ["AZURE_SAS_TOKEN"]}",\
                    data=data, headers={"x-ms-blob-type": "BlockBlob"},\
                    timeout=30)

def main():
    boat = Boat()
    is_running = True

    while is_running:
        json = henter(os.environ["CLIENT_ID"], os.environ["CLIENT_SECRET"], {"mmsi": [int(os.environ["MMSI"])]})
        if json is not None:
            boat.update_info(json["msgtime"],
                        lat=json["latitude"],
                        long=json["longitude"],
                        speed=json["speedOverGround"],
                        direction=json["courseOverGround"])

            create_map(boat, SIZE_KM=25, WIDTH=400, HEIGHT=300)
            with open("version.txt", "w") as version:
                with open("kart.bin", "rb") as map_file:
                    data = map_file.read()
                    upload("kart.bin", data)
                    hash_data = str(hash(data))
                    upload("versjon.txt", hash_data)
                    version.write(hash_data)
            print("ferdig")
            time.sleep(300)
        else:
            time.sleep(3600)

main()