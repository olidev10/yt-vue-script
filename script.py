import os
import time
import pickle
import datetime
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from create_thumbnail import create_thumbnail

# IDs des vidéos sources et destination
SOURCE_VIDEO_ID = "kcitLlX9kDw"
DEST_VIDEO_ID = "kcitLlX9kDw"
# Coordonnées et info du texte sur la miniature
X_COORD = 730
Y_COORD = 250
TAILLE_POLICE = 120
ATTENTE_MINUTES = 8  # Titre mis à jour toutes les..

dernier_texte_miniature = None

def get_authenticated_service():
    maintenant = datetime.datetime.now()
    # heure = maintenant.hour
    
    token_file = "token.pickle"

    if not os.path.exists(token_file):
        raise Exception(f"{token_file} manquant !")
    with open(token_file, "rb") as token:
        creds = pickle.load(token)
    if creds and creds.expired and creds.refresh_token:
        from google.auth.transport.requests import Request
        creds.refresh(Request())
    return build("youtube", "v3", credentials=creds)

def get_thumbnail_logic(views):
    """Gère les miniatures : message fixe sous 1000 vues, puis paliers de 100 vues"""
    if views < 1000:
        rounded = ((views // 100) + 1) * 100
        if rounded > 1000:
            rounded = 1000
        value = f"{rounded}"
    elif views < 10000:
        valeur_k = (views // 100) / 10.0
        value = f"{valeur_k:.1f}".replace(".", ",") + "K"
    elif views < 1000000:
        valeur_k = views // 1000
        value = f"{valeur_k}K"
    else:
        valeur_m = (views // 100000) / 10.0
        value = f"{valeur_m:.1f}".replace(".", ",") + "M"

    return {
        "top": "CETTE VIDÉO VA FAIRE",
        "main": value,
        "bottom": "vues pour être précis"
    }

def update_loop():
    global dernier_texte_miniature
    
    while True:
        try:
            youtube = get_authenticated_service()
            print(f"\n--- CYCLE ({datetime.datetime.now().strftime('%H:%M:%S')}) ---")
            
            # 1. Lecture
            source_data = youtube.videos().list(part="statistics", id=SOURCE_VIDEO_ID).execute()
            print(source_data)
            views = int(source_data["items"][0]["statistics"]["viewCount"])
            
            # 2. TITRE
            vues_formatees = f"{views:,}".replace(",", " ")
            nouveau_titre = f"Cette Video va faire {vues_formatees} vues pour être précis"
            
            dest_data = youtube.videos().list(part="snippet", id=DEST_VIDEO_ID).execute()
            category_id = dest_data["items"][0]["snippet"]["categoryId"]

            youtube.videos().update(
                part="snippet",
                body={"id": DEST_VIDEO_ID, "snippet": {"title": nouveau_titre, "categoryId": category_id}}
            ).execute()
            print(f"TITRE : {nouveau_titre}")

            # 3. MINIATURE PAR PALIER
            texte_miniature = get_thumbnail_logic(views)
            
            if texte_miniature != dernier_texte_miniature:
                print(f"Nouveau palier : {texte_miniature}")
                thumb_path = create_thumbnail(texte_miniature)
                youtube.thumbnails().set(
                    videoId=DEST_VIDEO_ID,
                    media_body=MediaFileUpload(thumb_path)
                ).execute()
                dernier_texte_miniature = texte_miniature
                print("MINIATURE actualisée.")
            else:
                print("Le palier n'a pas changé. Miniature conservée.")

        except Exception as e:
            print(f"Erreur : {e}")
            time.sleep(60)
            continue

        time.sleep(ATTENTE_MINUTES * 60)

if __name__ == "__main__":
    sample = get_thumbnail_logic(12340)
    create_thumbnail(sample)
    print("Miniature générée")
    # update_loop()