import osmnx as ox
import networkx as nx

# 📍 Region coordinates (already present)
regions = {
    "Jaisalmer": [26.9157, 70.9083],     # Rajasthan-Pakistan border
    "Leh": [34.1526, 77.5771],           # Ladakh-China border
    "Sikkim": [27.5330, 88.5122],        # Sikkim-China border
    "Kargil": [34.5553, 76.1340],        # Near LOC with Pakistan
    "Tawang": [27.5867, 91.8667],        # Arunachal Pradesh-China border
    "Kupwara": [34.5312, 74.2531],       # Jammu & Kashmir - LOC
    "Poonch": [33.7700, 74.1000],        # Jammu & Kashmir - LOC
    "Barmer": [25.7515, 71.4164],        # Rajasthan-Pakistan border
    "Nathula Pass": [27.3833, 88.8333],  # Indo-China border in East Sikkim
    "Doklam": [27.3083, 89.0833]         # India-Bhutan-China tri-junction
}


# ✅ Add this: Mission-specific weight penalties
mission_weights = {
    "Stealth": {
        "highway_penalty": {
            "primary": 3.0,
            "secondary": 2.0,
            "tertiary": 1.5,
            "residential": 1.2,
            "path": 1.0
        }
    },
    "Speed": {
        "highway_penalty": {
            "primary": 0.5,
            "secondary": 0.8,
            "tertiary": 1.0,
            "residential": 1.2,
            "path": 2.0
        }
    },
    "Safety": {
        "highway_penalty": {
            "primary": 1.0,
            "secondary": 1.0,
            "tertiary": 1.2,
            "residential": 1.5,
            "path": 2.5
        }
    }
}

# 🔁 Now your function below can use mission_weights
def find_path(region, mission_type):
    lat, lon = regions[region]
    G = ox.graph_from_point((lat, lon), dist=3000, network_type="walk")

    penalties = mission_weights[mission_type]["highway_penalty"]

    for u, v, k, data in G.edges(keys=True, data=True):
        base_length = data.get("length", 1)
        highway = data.get("highway", "residential")
        if isinstance(highway, list):
            highway = highway[0]

        penalty = penalties.get(highway, 1.5)
        data["custom_weight"] = base_length * penalty

    orig = list(G.nodes())[0]
    dest = list(G.nodes())[-1]
    path = nx.shortest_path(G, orig, dest, weight="custom_weight")
    distance_km = int(nx.path_weight(G, path, weight="custom_weight")) / 1000

    return G, path, distance_km
