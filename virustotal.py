import requests

API_KEY="YOUR_API_KEY"

def check_virustotal(hash_value):

    url=f"https://www.virustotal.com/api/v3/files/{hash_value}"

    headers={"x-apikey":API_KEY}

    try:
        r=requests.get(url,headers=headers)

        if r.status_code==200:
            data=r.json()
            return data["data"]["attributes"]["last_analysis_stats"]

    except:
        return None