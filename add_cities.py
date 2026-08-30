import json
import os
import random

DELHI_PLACES = [
    {"name": "Red Fort", "city": "Delhi", "category": "history", "rating": 4.5, "cost": 50, "latitude": 28.656, "longitude": 77.241, "description": "Historic fort complex built by Shah Jahan."},
    {"name": "India Gate", "city": "Delhi", "category": "history", "rating": 4.6, "cost": 0, "latitude": 28.612, "longitude": 77.229, "description": "War memorial arch honoring Indian soldiers."},
    {"name": "Qutub Minar", "city": "Delhi", "category": "history", "rating": 4.5, "cost": 40, "latitude": 28.524, "longitude": 77.185, "description": "Tallest brick minaret in the world."},
    {"name": "Humayun's Tomb", "city": "Delhi", "category": "history", "rating": 4.5, "cost": 40, "latitude": 28.593, "longitude": 77.250, "description": "Magnificent Mughal tomb surrounded by gardens."},
    {"name": "Lotus Temple", "city": "Delhi", "category": "culture", "rating": 4.4, "cost": 0, "latitude": 28.553, "longitude": 77.258, "description": "Flower-like Bahá'í House of Worship."},
    {"name": "Akshardham Temple", "city": "Delhi", "category": "culture", "rating": 4.8, "cost": 0, "latitude": 28.612, "longitude": 77.277, "description": "Massive Hindu temple complex displaying centuries of Indian culture."},
    {"name": "Jama Masjid", "city": "Delhi", "category": "culture", "rating": 4.4, "cost": 0, "latitude": 28.650, "longitude": 77.233, "description": "One of the largest mosques in India."},
    {"name": "Jantar Mantar", "city": "Delhi", "category": "history", "rating": 4.1, "cost": 25, "latitude": 28.627, "longitude": 77.216, "description": "18th-century astronomical observatory."},
    {"name": "National Museum", "city": "Delhi", "category": "culture", "rating": 4.6, "cost": 20, "latitude": 28.611, "longitude": 77.219, "description": "Premier museum of Indian art and history."},
    {"name": "Raj Ghat", "city": "Delhi", "category": "history", "rating": 4.3, "cost": 0, "latitude": 28.640, "longitude": 77.249, "description": "Memorial dedicated to Mahatma Gandhi."},
    {"name": "Lodhi Gardens", "city": "Delhi", "category": "nature", "rating": 4.6, "cost": 0, "latitude": 28.593, "longitude": 77.219, "description": "Lush park containing 15th-century architectural works."},
    {"name": "Garden of Five Senses", "city": "Delhi", "category": "nature", "rating": 4.1, "cost": 35, "latitude": 28.513, "longitude": 77.198, "description": "Park designed to stimulate the five senses."},
    {"name": "Delhi Zoo", "city": "Delhi", "category": "nature", "rating": 4.0, "cost": 80, "latitude": 28.603, "longitude": 77.246, "description": "Large zoological park near Purana Qila."},
    {"name": "Hauz Khas Village", "city": "Delhi", "category": "culture", "rating": 4.3, "cost": 0, "latitude": 28.554, "longitude": 77.194, "description": "Trendy village with ruins, art galleries, and cafes."},
    {"name": "Adventure Island", "city": "Delhi", "category": "adventure", "rating": 4.2, "cost": 600, "latitude": 28.724, "longitude": 77.113, "description": "Popular amusement park with thrilling rides."},
    {"name": "Worlds of Wonder", "city": "Delhi", "category": "adventure", "rating": 4.3, "cost": 899, "latitude": 28.563, "longitude": 77.320, "description": "Water and amusement park in NCR."},
    {"name": "Indian Mountaineering Foundation", "city": "Delhi", "category": "adventure", "rating": 4.5, "cost": 200, "latitude": 28.583, "longitude": 77.163, "description": "Artificial rock climbing wall and adventure hub."},
    {"name": "Sanjay Van", "city": "Delhi", "category": "nature", "rating": 4.2, "cost": 0, "latitude": 28.530, "longitude": 77.170, "description": "Thick forest area in South Delhi, ideal for bird watching."},
    {"name": "Asola Bhatti Wildlife Sanctuary", "city": "Delhi", "category": "nature", "rating": 4.0, "cost": 0, "latitude": 28.460, "longitude": 77.230, "description": "Protected forest area on the southern ridge."},
    {"name": "Purana Qila", "city": "Delhi", "category": "history", "rating": 4.3, "cost": 30, "latitude": 28.609, "longitude": 77.243, "description": "One of the oldest forts in Delhi with a boating lake."}
]

MUMBAI_PLACES = [
    {"name": "Gateway of India", "city": "Mumbai", "category": "history", "rating": 4.6, "cost": 0, "latitude": 18.922, "longitude": 72.834, "description": "Iconic arch monument built in the early 20th century."},
    {"name": "Marine Drive", "city": "Mumbai", "category": "nature", "rating": 4.7, "cost": 0, "latitude": 18.944, "longitude": 72.823, "description": "Picturesque promenade along the Arabian Sea."},
    {"name": "Elephanta Caves", "city": "Mumbai", "category": "history", "rating": 4.5, "cost": 250, "latitude": 18.963, "longitude": 72.931, "description": "Ancient rock-cut temples on an island."},
    {"name": "Chhatrapati Shivaji Maharaj Terminus", "city": "Mumbai", "category": "history", "rating": 4.6, "cost": 0, "latitude": 18.940, "longitude": 72.835, "description": "Historic railway station and UNESCO World Heritage Site."},
    {"name": "Siddhivinayak Temple", "city": "Mumbai", "category": "culture", "rating": 4.7, "cost": 0, "latitude": 19.016, "longitude": 72.830, "description": "Famous Hindu temple dedicated to Lord Ganesha."},
    {"name": "Haji Ali Dargah", "city": "Mumbai", "category": "culture", "rating": 4.4, "cost": 0, "latitude": 18.982, "longitude": 72.808, "description": "Mosque and tomb situated on an islet off the coast."},
    {"name": "Sanjay Gandhi National Park", "city": "Mumbai", "category": "nature", "rating": 4.3, "cost": 60, "latitude": 19.214, "longitude": 72.910, "description": "Large protected area within the city, featuring caves and wildlife."},
    {"name": "EsselWorld", "city": "Mumbai", "category": "adventure", "rating": 4.2, "cost": 1000, "latitude": 19.229, "longitude": 72.805, "description": "One of India's largest amusement parks."},
    {"name": "Juhu Beach", "city": "Mumbai", "category": "nature", "rating": 4.0, "cost": 0, "latitude": 19.098, "longitude": 72.826, "description": "Popular beach known for street food and sunset views."},
    {"name": "Bandra Worli Sea Link", "city": "Mumbai", "category": "culture", "rating": 4.6, "cost": 0, "latitude": 19.035, "longitude": 72.816, "description": "Cable-stayed bridge offering spectacular city views."},
    {"name": "Kanheri Caves", "city": "Mumbai", "category": "history", "rating": 4.4, "cost": 25, "latitude": 19.208, "longitude": 72.906, "description": "Rock-cut Buddhist monuments within SGNP."},
    {"name": "Hanging Gardens", "city": "Mumbai", "category": "nature", "rating": 4.1, "cost": 0, "latitude": 18.956, "longitude": 72.805, "description": "Terraced gardens perched at the top of Malabar Hill."},
    {"name": "Mount Mary Church", "city": "Mumbai", "category": "culture", "rating": 4.6, "cost": 0, "latitude": 19.046, "longitude": 72.822, "description": "Beautiful Roman Catholic Basilica in Bandra."},
    {"name": "Nehru Planetarium", "city": "Mumbai", "category": "culture", "rating": 4.2, "cost": 100, "latitude": 18.990, "longitude": 72.814, "description": "Astronomy centre featuring a dome theater."},
    {"name": "Taraporewala Aquarium", "city": "Mumbai", "category": "nature", "rating": 3.8, "cost": 60, "latitude": 18.950, "longitude": 72.818, "description": "India's oldest aquarium situated on Marine Drive."},
    {"name": "Film City", "city": "Mumbai", "category": "culture", "rating": 4.1, "cost": 500, "latitude": 19.161, "longitude": 72.888, "description": "Integrated film studio complex in Goregaon."},
    {"name": "Global Vipassana Pagoda", "city": "Mumbai", "category": "culture", "rating": 4.7, "cost": 0, "latitude": 19.228, "longitude": 72.805, "description": "Massive meditation hall near Gorai."},
    {"name": "Dharavi Tour", "city": "Mumbai", "category": "culture", "rating": 4.5, "cost": 400, "latitude": 19.038, "longitude": 72.856, "description": "Guided walking tour through Asia's largest slum."},
    {"name": "Water Kingdom", "city": "Mumbai", "category": "adventure", "rating": 4.4, "cost": 1200, "latitude": 19.231, "longitude": 72.805, "description": "Asia's largest theme water park."},
    {"name": "Powai Lake", "city": "Mumbai", "category": "nature", "rating": 4.2, "cost": 0, "latitude": 19.126, "longitude": 72.904, "description": "Artificial lake in the northern suburbs of Mumbai."}
]

TOURIST_DATA_PATH = "data/tourist_places.json"
CITY_GRAPH_PATH = "data/city_graph.json"

def update_places():
    with open(TOURIST_DATA_PATH, "r") as f:
        places = json.load(f)
    
    # Filter out anything not Pune (if already added)
    places = [p for p in places if p["city"] == "Pune"]
    
    # Calculate starting ID
    start_id = max([p["id"] for p in places]) + 1
    
    for idx, place in enumerate(DELHI_PLACES):
        place["id"] = start_id + idx
        places.append(place)
        
    start_id = max([p["id"] for p in places]) + 1
    
    for idx, place in enumerate(MUMBAI_PLACES):
        place["id"] = start_id + idx
        places.append(place)
        
    with open(TOURIST_DATA_PATH, "w") as f:
        json.dump(places, f, indent=2)

def update_graph():
    with open(CITY_GRAPH_PATH, "r") as f:
        graph = json.load(f)
        
    # keep only pune nodes (1-20)
    graph["nodes"] = [n for n in graph["nodes"] if n["id"] <= 20]
    graph["edges"] = [e for e in graph["edges"] if e["from"] <= 20 and e["to"] <= 20]
    
    # Add Delhi Nodes (21-40)
    for i, place in enumerate(DELHI_PLACES):
        graph["nodes"].append({"id": 21 + i, "name": place["name"]})
        
    # Add Mumbai Nodes (41-60)
    for i, place in enumerate(MUMBAI_PLACES):
        graph["nodes"].append({"id": 41 + i, "name": place["name"]})
        
    # Add some random edges for Delhi
    for i in range(21, 41):
        for _ in range(2):
            target = random.randint(21, 40)
            if target != i:
                dist = round(random.uniform(2.0, 15.0), 1)
                graph["edges"].append({"from": i, "to": target, "distance": dist})
                
    # Add some random edges for Mumbai
    for i in range(41, 61):
        for _ in range(2):
            target = random.randint(41, 60)
            if target != i:
                dist = round(random.uniform(2.0, 15.0), 1)
                graph["edges"].append({"from": i, "to": target, "distance": dist})
                
    with open(CITY_GRAPH_PATH, "w") as f:
        json.dump(graph, f, indent=2)

if __name__ == "__main__":
    update_places()
    update_graph()
    
    # delete DB to force regeneration
    db_path = "database/tourist.db"
    if os.path.exists(db_path):
        os.remove(db_path)
    print("Database updated!")
