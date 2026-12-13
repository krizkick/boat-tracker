import requests

def hent_api_token(client_id, client_secret):
    tokenurl = "https://id.barentswatch.no/connect/token"
    tokenheader = {"Content-Type": "application/x-www-form-urlencoded"}
    tokendata = {"client_id":client_id,
            "scope": "ais",
                "client_secret":client_secret,
                "grant_type":"client_credentials"}
    hent_token_post = requests.post(tokenurl, headers=tokenheader, data=tokendata)
    return hent_token_post.json()["access_token"]

def hent_api_json(token, mmsi):
    posturl = "https://live.ais.barentswatch.no/v1/latest/combined"
    postheader =   {"Authorization" : f"Bearer {token}",
                    "Accept" : "application/json",
                    "Content-Type" : "application/json"}
    postdata = mmsi

    hent_ais_post = requests.post(
        posturl,
        headers=postheader,
        json=postdata)
    if hent_ais_post.json() == []:
        return None
    else:
        return hent_ais_post.json()[0]

def henter(client_id, client_secret, mmsi):
    token = hent_api_token(client_id, client_secret)
    json = hent_api_json(token, mmsi)
    return json