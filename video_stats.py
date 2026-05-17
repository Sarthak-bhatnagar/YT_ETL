from dotenv import load_dotenv
import requests,os

load_dotenv()
key = os.getenv("YT_API_KEY")
handle = "souravjvlogs"


def get_channel_playlist_id():
    try:
        url=f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={handle}&key={key}"

        response = requests.get(url)
        response.raise_for_status()
        #print(response.json())
        data=response.json()
        #json.dumps(response.json(),indent=4)

        channel_items = data["items"][0]
        channel_playlist_id = channel_items["contentDetails"]["relatedPlaylists"]["uploads"]

        return channel_playlist_id
    
    except requests.exceptions.RequestException as e:
         raise SystemExit(e)
     

if __name__ == "__main__":
   get_channel_playlist_id()