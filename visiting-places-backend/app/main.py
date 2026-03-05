from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional

app = FastAPI()

# Disable CORS. Do not remove this for full-stack development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# Data: Cities with their visiting places
CITIES_DATA = {
    "paris": {
        "id": "paris",
        "name": "Paris",
        "country": "France",
        "description": "The City of Light, known for its art, fashion, gastronomy, and culture.",
        "image": "https://images.unsplash.com/photo-1502602898657-3e91760cbb34?w=800",
        "places": [
            {"id": 1, "name": "Eiffel Tower", "description": "Iconic iron lattice tower on the Champ de Mars, a global cultural icon of France.", "category": "Landmark", "rating": 4.7, "image": "https://images.unsplash.com/photo-1511739001486-6bfe10ce65f4?w=600"},
            {"id": 2, "name": "Louvre Museum", "description": "World's largest art museum and a historic monument, home to the Mona Lisa.", "category": "Museum", "rating": 4.8, "image": "https://images.unsplash.com/photo-1499856871958-5b9627545d1a?w=600"},
            {"id": 3, "name": "Notre-Dame Cathedral", "description": "Medieval Catholic cathedral considered one of the finest examples of French Gothic architecture.", "category": "Religious Site", "rating": 4.6, "image": "https://images.unsplash.com/photo-1478391679764-b2d8b3cd1e94?w=600"},
            {"id": 4, "name": "Montmartre", "description": "Historic hilltop district known for the Sacre-Coeur basilica and vibrant artist community.", "category": "Neighborhood", "rating": 4.5, "image": "https://images.unsplash.com/photo-1550340499-a6c60fc8287c?w=600"},
            {"id": 5, "name": "Champs-Elysees", "description": "Famous avenue running from the Arc de Triomphe to the Place de la Concorde.", "category": "Street", "rating": 4.4, "image": "https://images.unsplash.com/photo-1509439581779-6298f75bf6e5?w=600"},
            {"id": 6, "name": "Palace of Versailles", "description": "Opulent royal chateau with stunning gardens, a symbol of absolute monarchy.", "category": "Palace", "rating": 4.8, "image": "https://images.unsplash.com/photo-1551410224-699683e15636?w=600"},
        ]
    },
    "tokyo": {
        "id": "tokyo",
        "name": "Tokyo",
        "country": "Japan",
        "description": "A vibrant metropolis blending ultramodern and traditional, from neon-lit skyscrapers to historic temples.",
        "image": "https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?w=800",
        "places": [
            {"id": 1, "name": "Senso-ji Temple", "description": "Tokyo's oldest temple located in Asakusa, a colorful and vibrant Buddhist temple.", "category": "Temple", "rating": 4.6, "image": "https://images.unsplash.com/photo-1545569341-9eb8b30979d9?w=600"},
            {"id": 2, "name": "Shibuya Crossing", "description": "World's busiest pedestrian crossing, a symbol of Tokyo's organized chaos.", "category": "Landmark", "rating": 4.4, "image": "https://images.unsplash.com/photo-1532236204992-f5e82c553c47?w=600"},
            {"id": 3, "name": "Meiji Shrine", "description": "Serene Shinto shrine surrounded by a lush forest in the heart of the city.", "category": "Shrine", "rating": 4.7, "image": "https://images.unsplash.com/photo-1583766395091-2eb9994ed094?w=600"},
            {"id": 4, "name": "Tokyo Skytree", "description": "Tallest structure in Japan offering panoramic views of the sprawling metropolis.", "category": "Observation Tower", "rating": 4.5, "image": "https://images.unsplash.com/photo-1536098561742-ca998e48cbcc?w=600"},
            {"id": 5, "name": "Tsukiji Outer Market", "description": "Famous market for fresh sushi, street food, and Japanese culinary culture.", "category": "Market", "rating": 4.5, "image": "https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=600"},
            {"id": 6, "name": "Akihabara", "description": "Electric Town known for electronics, anime, manga, and otaku culture.", "category": "District", "rating": 4.3, "image": "https://images.unsplash.com/photo-1528164344705-47542687000d?w=600"},
        ]
    },
    "new-york": {
        "id": "new-york",
        "name": "New York",
        "country": "USA",
        "description": "The Big Apple, a global hub of finance, culture, fashion, and entertainment.",
        "image": "https://images.unsplash.com/photo-1496442226666-8d4d0e62e6e9?w=800",
        "places": [
            {"id": 1, "name": "Statue of Liberty", "description": "Colossal neoclassical sculpture on Liberty Island, a universal symbol of freedom.", "category": "Monument", "rating": 4.7, "image": "https://images.unsplash.com/photo-1485738422979-f5c462d49f04?w=600"},
            {"id": 2, "name": "Central Park", "description": "Iconic 843-acre urban park offering lakes, gardens, trails, and cultural attractions.", "category": "Park", "rating": 4.8, "image": "https://images.unsplash.com/photo-1534430480872-3498386e7856?w=600"},
            {"id": 3, "name": "Times Square", "description": "Bustling commercial intersection known for Broadway theaters and dazzling LED signs.", "category": "Landmark", "rating": 4.3, "image": "https://images.unsplash.com/photo-1534430480872-3498386e7856?w=600"},
            {"id": 4, "name": "Brooklyn Bridge", "description": "Historic hybrid cable-stayed suspension bridge connecting Manhattan and Brooklyn.", "category": "Bridge", "rating": 4.6, "image": "https://images.unsplash.com/photo-1496588152823-86ff7695e68f?w=600"},
            {"id": 5, "name": "Empire State Building", "description": "Iconic Art Deco skyscraper with observation decks offering stunning city views.", "category": "Skyscraper", "rating": 4.6, "image": "https://images.unsplash.com/photo-1555109307-f7d9da25c244?w=600"},
            {"id": 6, "name": "Metropolitan Museum of Art", "description": "One of the world's largest and most comprehensive art museums.", "category": "Museum", "rating": 4.8, "image": "https://images.unsplash.com/photo-1575505586569-646b2ca898fc?w=600"},
        ]
    },
    "london": {
        "id": "london",
        "name": "London",
        "country": "United Kingdom",
        "description": "A historic city blending centuries-old traditions with cutting-edge modern culture.",
        "image": "https://images.unsplash.com/photo-1513635269975-59663e0ac1ad?w=800",
        "places": [
            {"id": 1, "name": "Tower of London", "description": "Historic castle and fortress housing the Crown Jewels, with nearly 1,000 years of history.", "category": "Castle", "rating": 4.7, "image": "https://images.unsplash.com/photo-1574002228839-bb0f35730ea5?w=600"},
            {"id": 2, "name": "British Museum", "description": "World-famous museum with a vast collection spanning two million years of human history.", "category": "Museum", "rating": 4.8, "image": "https://images.unsplash.com/photo-1590099033615-be195f8d575c?w=600"},
            {"id": 3, "name": "Buckingham Palace", "description": "Official London residence of the UK's sovereigns, famous for the Changing of the Guard.", "category": "Palace", "rating": 4.5, "image": "https://images.unsplash.com/photo-1596394516093-501ba68a0ba6?w=600"},
            {"id": 4, "name": "Big Ben & Houses of Parliament", "description": "Iconic clock tower and Gothic Revival palace on the banks of the Thames.", "category": "Landmark", "rating": 4.7, "image": "https://images.unsplash.com/photo-1529655683826-aba9b3e77383?w=600"},
            {"id": 5, "name": "London Eye", "description": "Giant Ferris wheel on the South Bank offering spectacular views of the London skyline.", "category": "Attraction", "rating": 4.4, "image": "https://images.unsplash.com/photo-1520986606214-8b456906c813?w=600"},
            {"id": 6, "name": "Hyde Park", "description": "One of London's largest Royal Parks, perfect for walks, boating, and outdoor events.", "category": "Park", "rating": 4.5, "image": "https://images.unsplash.com/photo-1508972451903-80dd3e6956ee?w=600"},
        ]
    },
    "rome": {
        "id": "rome",
        "name": "Rome",
        "country": "Italy",
        "description": "The Eternal City, a treasure trove of ancient ruins, Renaissance art, and Italian cuisine.",
        "image": "https://images.unsplash.com/photo-1552832230-c0197dd311b5?w=800",
        "places": [
            {"id": 1, "name": "Colosseum", "description": "Ancient amphitheatre, the largest ever built, and an enduring symbol of Imperial Rome.", "category": "Ancient Ruin", "rating": 4.8, "image": "https://images.unsplash.com/photo-1552832230-c0197dd311b5?w=600"},
            {"id": 2, "name": "Vatican Museums", "description": "World-renowned museums housing masterpieces including the Sistine Chapel ceiling.", "category": "Museum", "rating": 4.8, "image": "https://images.unsplash.com/photo-1531572753322-ad063cecc140?w=600"},
            {"id": 3, "name": "Trevi Fountain", "description": "Stunning Baroque fountain where visitors toss coins to ensure a return to Rome.", "category": "Fountain", "rating": 4.6, "image": "https://images.unsplash.com/photo-1525874684015-58379d421a52?w=600"},
            {"id": 4, "name": "Pantheon", "description": "Remarkably preserved ancient Roman temple with the world's largest unreinforced concrete dome.", "category": "Temple", "rating": 4.7, "image": "https://images.unsplash.com/photo-1583425423320-e18ea2054f3e?w=600"},
            {"id": 5, "name": "Roman Forum", "description": "Sprawling ruins of ancient government buildings at the center of the Roman Empire.", "category": "Ancient Ruin", "rating": 4.6, "image": "https://images.unsplash.com/photo-1569154941061-e231b4725ef1?w=600"},
            {"id": 6, "name": "Spanish Steps", "description": "Monumental stairway of 135 steps connecting Piazza di Spagna to Trinita dei Monti.", "category": "Landmark", "rating": 4.4, "image": "https://images.unsplash.com/photo-1555992828-ca4dbe41d294?w=600"},
        ]
    },
    "dubai": {
        "id": "dubai",
        "name": "Dubai",
        "country": "UAE",
        "description": "A futuristic city of record-breaking architecture, luxury shopping, and desert adventures.",
        "image": "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?w=800",
        "places": [
            {"id": 1, "name": "Burj Khalifa", "description": "World's tallest building at 828 meters with observation decks offering breathtaking views.", "category": "Skyscraper", "rating": 4.8, "image": "https://images.unsplash.com/photo-1582672060674-bc2bd808a8b5?w=600"},
            {"id": 2, "name": "Dubai Mall", "description": "One of the world's largest shopping malls with an aquarium, ice rink, and more.", "category": "Mall", "rating": 4.6, "image": "https://images.unsplash.com/photo-1614962308782-0e1f4e98dd07?w=600"},
            {"id": 3, "name": "Palm Jumeirah", "description": "Iconic man-made island shaped like a palm tree, home to luxury resorts and restaurants.", "category": "Island", "rating": 4.5, "image": "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?w=600"},
            {"id": 4, "name": "Dubai Marina", "description": "Stunning waterfront district with a beautiful promenade, dining, and yacht tours.", "category": "Waterfront", "rating": 4.5, "image": "https://images.unsplash.com/photo-1518684079-3c830dcef090?w=600"},
            {"id": 5, "name": "Dubai Frame", "description": "150-meter-tall picture frame-shaped structure offering panoramic city views.", "category": "Landmark", "rating": 4.4, "image": "https://images.unsplash.com/photo-1597659840241-37e2b7c2f7b9?w=600"},
            {"id": 6, "name": "Desert Safari", "description": "Thrilling dune bashing, camel rides, and traditional Bedouin camp experiences.", "category": "Adventure", "rating": 4.7, "image": "https://images.unsplash.com/photo-1451337516015-6b6e9a44a8a3?w=600"},
        ]
    },
    "sydney": {
        "id": "sydney",
        "name": "Sydney",
        "country": "Australia",
        "description": "A sun-drenched harbour city famous for its iconic Opera House and beautiful beaches.",
        "image": "https://images.unsplash.com/photo-1506973035872-a4ec16b8e8d9?w=800",
        "places": [
            {"id": 1, "name": "Sydney Opera House", "description": "UNESCO World Heritage Site and architectural masterpiece on Sydney Harbour.", "category": "Landmark", "rating": 4.8, "image": "https://images.unsplash.com/photo-1624138784614-87fd1b6528f8?w=600"},
            {"id": 2, "name": "Sydney Harbour Bridge", "description": "Iconic steel arch bridge nicknamed 'The Coathanger', offering bridge climb experiences.", "category": "Bridge", "rating": 4.7, "image": "https://images.unsplash.com/photo-1506973035872-a4ec16b8e8d9?w=600"},
            {"id": 3, "name": "Bondi Beach", "description": "World-famous beach known for surfing, coastal walks, and vibrant beach culture.", "category": "Beach", "rating": 4.5, "image": "https://images.unsplash.com/photo-1523428096049-1c5eb6d6e2be?w=600"},
            {"id": 4, "name": "Taronga Zoo", "description": "Award-winning zoo on the harbour with stunning views and over 4,000 animals.", "category": "Zoo", "rating": 4.5, "image": "https://images.unsplash.com/photo-1459262838948-3e2de6c1ec80?w=600"},
            {"id": 5, "name": "The Rocks", "description": "Historic neighborhood with cobblestone streets, weekend markets, and colonial buildings.", "category": "Neighborhood", "rating": 4.4, "image": "https://images.unsplash.com/photo-1524562865939-96e2e12bfc72?w=600"},
            {"id": 6, "name": "Royal Botanic Garden", "description": "Beautiful 30-hectare garden in the heart of Sydney with harbour views.", "category": "Garden", "rating": 4.6, "image": "https://images.unsplash.com/photo-1523428096049-1c5eb6d6e2be?w=600"},
        ]
    },
    "istanbul": {
        "id": "istanbul",
        "name": "Istanbul",
        "country": "Turkey",
        "description": "A transcontinental city straddling Europe and Asia, rich in history and culture.",
        "image": "https://images.unsplash.com/photo-1524231757912-21f4fe3a7200?w=800",
        "places": [
            {"id": 1, "name": "Hagia Sophia", "description": "Magnificent Byzantine cathedral turned mosque, an architectural marvel for 1,500 years.", "category": "Mosque", "rating": 4.8, "image": "https://images.unsplash.com/photo-1541432901042-2d8bd64b4a9b?w=600"},
            {"id": 2, "name": "Blue Mosque", "description": "Stunning Ottoman-era mosque with six minarets and beautiful blue Iznik tiles.", "category": "Mosque", "rating": 4.7, "image": "https://images.unsplash.com/photo-1524231757912-21f4fe3a7200?w=600"},
            {"id": 3, "name": "Grand Bazaar", "description": "One of the world's oldest and largest covered markets with over 4,000 shops.", "category": "Market", "rating": 4.5, "image": "https://images.unsplash.com/photo-1558618666-fcd25c85f82e?w=600"},
            {"id": 4, "name": "Topkapi Palace", "description": "Opulent Ottoman palace complex overlooking the Bosphorus, home to sultans for 400 years.", "category": "Palace", "rating": 4.6, "image": "https://images.unsplash.com/photo-1570939274717-7eda259b50ed?w=600"},
            {"id": 5, "name": "Basilica Cistern", "description": "Ancient underground cistern with 336 marble columns, an atmospheric subterranean wonder.", "category": "Historic Site", "rating": 4.5, "image": "https://images.unsplash.com/photo-1565778884808-5fca89e3e5d5?w=600"},
            {"id": 6, "name": "Bosphorus Cruise", "description": "Scenic boat tour along the strait separating Europe and Asia with palace views.", "category": "Cruise", "rating": 4.6, "image": "https://images.unsplash.com/photo-1527838832700-5059252407fa?w=600"},
        ]
    },
    "barcelona": {
        "id": "barcelona",
        "name": "Barcelona",
        "country": "Spain",
        "description": "A vibrant Mediterranean city famous for Gaudi's architecture, tapas, and beaches.",
        "image": "https://images.unsplash.com/photo-1583422409516-2895a77efded?w=800",
        "places": [
            {"id": 1, "name": "Sagrada Familia", "description": "Gaudi's unfinished masterpiece basilica, a UNESCO World Heritage Site under construction since 1882.", "category": "Basilica", "rating": 4.8, "image": "https://images.unsplash.com/photo-1583422409516-2895a77efded?w=600"},
            {"id": 2, "name": "Park Guell", "description": "Whimsical public park with colorful mosaics and organic-shaped structures by Gaudi.", "category": "Park", "rating": 4.6, "image": "https://images.unsplash.com/photo-1560413902-b2d0b0e04e8d?w=600"},
            {"id": 3, "name": "La Rambla", "description": "Famous tree-lined pedestrian street stretching from Placa de Catalunya to the waterfront.", "category": "Street", "rating": 4.3, "image": "https://images.unsplash.com/photo-1564221710304-0b37c8b9d729?w=600"},
            {"id": 4, "name": "Casa Batllo", "description": "One of Gaudi's most stunning residential buildings with a colorful, skeletal facade.", "category": "Architecture", "rating": 4.7, "image": "https://images.unsplash.com/photo-1583770936702-e2e6da4cda34?w=600"},
            {"id": 5, "name": "Gothic Quarter", "description": "Atmospheric medieval quarter with narrow winding streets, squares, and historic buildings.", "category": "Neighborhood", "rating": 4.5, "image": "https://images.unsplash.com/photo-1579282240050-352db0a14c21?w=600"},
            {"id": 6, "name": "Barceloneta Beach", "description": "Popular city beach with golden sand, seafood restaurants, and lively atmosphere.", "category": "Beach", "rating": 4.4, "image": "https://images.unsplash.com/photo-1560717799-5090c443c504?w=600"},
        ]
    },
    "bangkok": {
        "id": "bangkok",
        "name": "Bangkok",
        "country": "Thailand",
        "description": "A city of ornate temples, vibrant street life, and world-renowned street food.",
        "image": "https://images.unsplash.com/photo-1508009603885-50cf7c579365?w=800",
        "places": [
            {"id": 1, "name": "Grand Palace", "description": "Dazzling complex of buildings that served as the official residence of Thai kings since 1782.", "category": "Palace", "rating": 4.7, "image": "https://images.unsplash.com/photo-1563492065599-3520f775eeed?w=600"},
            {"id": 2, "name": "Wat Pho", "description": "Temple of the Reclining Buddha, home to a massive 46-meter-long gold-plated Buddha.", "category": "Temple", "rating": 4.7, "image": "https://images.unsplash.com/photo-1569091791842-7cfb64e04797?w=600"},
            {"id": 3, "name": "Chatuchak Weekend Market", "description": "One of the world's largest weekend markets with over 15,000 stalls.", "category": "Market", "rating": 4.5, "image": "https://images.unsplash.com/photo-1559592413-7cec4d0cae2b?w=600"},
            {"id": 4, "name": "Wat Arun", "description": "Temple of Dawn, a stunning riverside temple with a distinctive Khmer-style tower.", "category": "Temple", "rating": 4.6, "image": "https://images.unsplash.com/photo-1528181304800-259b08848526?w=600"},
            {"id": 5, "name": "Khao San Road", "description": "Famous backpacker street with budget accommodation, street food, and nightlife.", "category": "Street", "rating": 4.2, "image": "https://images.unsplash.com/photo-1508009603885-50cf7c579365?w=600"},
            {"id": 6, "name": "Floating Markets", "description": "Traditional markets along canals where vendors sell food and goods from boats.", "category": "Market", "rating": 4.5, "image": "https://images.unsplash.com/photo-1573455494060-c5595004fb6c?w=600"},
        ]
    },
    "mumbai": {
        "id": "mumbai",
        "name": "Mumbai",
        "country": "India",
        "description": "India's largest city, a vibrant mix of Bollywood glamour, colonial architecture, and street food.",
        "image": "https://images.unsplash.com/photo-1570168007204-dfb528c6958f?w=800",
        "places": [
            {"id": 1, "name": "Gateway of India", "description": "Iconic arch monument built in 1924 overlooking the Arabian Sea.", "category": "Monument", "rating": 4.5, "image": "https://images.unsplash.com/photo-1570168007204-dfb528c6958f?w=600"},
            {"id": 2, "name": "Marine Drive", "description": "Scenic 3.6 km-long boulevard along the coastline, also known as the Queen's Necklace.", "category": "Promenade", "rating": 4.6, "image": "https://images.unsplash.com/photo-1567157577867-05ccb1388e13?w=600"},
            {"id": 3, "name": "Elephanta Caves", "description": "UNESCO World Heritage Site with rock-cut cave temples dedicated to Lord Shiva.", "category": "Historic Site", "rating": 4.4, "image": "https://images.unsplash.com/photo-1595658658481-d53d3f999875?w=600"},
            {"id": 4, "name": "Chhatrapati Shivaji Terminus", "description": "UNESCO-listed Victorian Gothic railway station, an architectural masterpiece.", "category": "Landmark", "rating": 4.6, "image": "https://images.unsplash.com/photo-1529253355930-ddbe423a2ac7?w=600"},
            {"id": 5, "name": "Juhu Beach", "description": "Popular beach known for its street food stalls and Bollywood celebrity homes nearby.", "category": "Beach", "rating": 4.2, "image": "https://images.unsplash.com/photo-1519955661228-e03cebef3c0a?w=600"},
            {"id": 6, "name": "Siddhivinayak Temple", "description": "One of the most visited and richest Hindu temples dedicated to Lord Ganesha.", "category": "Temple", "rating": 4.5, "image": "https://images.unsplash.com/photo-1561361513-2d000a50f0dc?w=600"},
        ]
    },
    "cairo": {
        "id": "cairo",
        "name": "Cairo",
        "country": "Egypt",
        "description": "The sprawling capital of Egypt, a gateway to ancient wonders and vibrant bazaars.",
        "image": "https://images.unsplash.com/photo-1572252009286-268acec5ca0a?w=800",
        "places": [
            {"id": 1, "name": "Pyramids of Giza", "description": "The last surviving wonder of the ancient world, an awe-inspiring testament to human ingenuity.", "category": "Ancient Wonder", "rating": 4.9, "image": "https://images.unsplash.com/photo-1503177119275-0aa32b3a9368?w=600"},
            {"id": 2, "name": "Egyptian Museum", "description": "Home to the world's most extensive collection of ancient Egyptian antiquities.", "category": "Museum", "rating": 4.6, "image": "https://images.unsplash.com/photo-1553913861-c0fddf2619ee?w=600"},
            {"id": 3, "name": "Khan El Khalili Bazaar", "description": "Historic souk dating back to the 14th century with traditional crafts and spices.", "category": "Market", "rating": 4.4, "image": "https://images.unsplash.com/photo-1572252009286-268acec5ca0a?w=600"},
            {"id": 4, "name": "The Sphinx", "description": "Mythical limestone statue with the body of a lion and head of a pharaoh.", "category": "Ancient Monument", "rating": 4.7, "image": "https://images.unsplash.com/photo-1568322445389-f64ac2515020?w=600"},
            {"id": 5, "name": "Citadel of Saladin", "description": "Medieval Islamic fortification with stunning mosques and panoramic city views.", "category": "Fortress", "rating": 4.5, "image": "https://images.unsplash.com/photo-1553913861-c0fddf2619ee?w=600"},
            {"id": 6, "name": "Al-Azhar Mosque", "description": "One of Cairo's earliest mosques and the seat of Al-Azhar University, founded in 970 AD.", "category": "Mosque", "rating": 4.4, "image": "https://images.unsplash.com/photo-1553913861-c0fddf2619ee?w=600"},
        ]
    },
}


@app.get("/healthz")
async def healthz():
    return {"status": "ok"}


@app.get("/api/cities")
async def get_cities(search: Optional[str] = None):
    """Get all cities with basic info."""
    cities = []
    for city_id, city_data in CITIES_DATA.items():
        city_info = {
            "id": city_data["id"],
            "name": city_data["name"],
            "country": city_data["country"],
            "description": city_data["description"],
            "image": city_data["image"],
            "place_count": len(city_data["places"]),
        }
        if search:
            if search.lower() in city_data["name"].lower() or search.lower() in city_data["country"].lower():
                cities.append(city_info)
        else:
            cities.append(city_info)
    return {"cities": cities}


@app.get("/api/cities/{city_id}")
async def get_city(city_id: str):
    """Get a specific city with all its visiting places."""
    if city_id not in CITIES_DATA:
        raise HTTPException(status_code=404, detail="City not found")
    return CITIES_DATA[city_id]


@app.get("/api/cities/{city_id}/places")
async def get_city_places(city_id: str, category: Optional[str] = None):
    """Get visiting places for a specific city, optionally filtered by category."""
    if city_id not in CITIES_DATA:
        raise HTTPException(status_code=404, detail="City not found")
    places = CITIES_DATA[city_id]["places"]
    if category:
        places = [p for p in places if p["category"].lower() == category.lower()]
    return {"city": CITIES_DATA[city_id]["name"], "places": places}


@app.get("/api/categories")
async def get_categories():
    """Get all unique place categories across all cities."""
    categories = set()
    for city_data in CITIES_DATA.values():
        for place in city_data["places"]:
            categories.add(place["category"])
    return {"categories": sorted(list(categories))}
