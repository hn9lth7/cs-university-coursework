from geopy.distance import geodesic
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter

class City:
    def __init__(self, city_name):
        self.__city_name = city_name
        self.__lat = None
        self.__lon = None

    @property
    def city_name(self):
        return self.__city_name

    @city_name.setter
    def city_name(self, value):
        self.__city_name = value

    @property
    def lat(self):
        return self.__lat

    @lat.setter
    def lat(self, value):
        self.__lat = value

    @property
    def lon(self):
        return self.__lon

    @lon.setter
    def lon(self, value):
        self.__lon = value

    def __repr__(self):
        return f"{{{self.__city_name}, {self.__lat}, {self.__lon}}}"

def get_city_coordinates(cities, countries):
    geolocator = Nominatim(user_agent="my_batch_geocoder")
    geocode = RateLimiter(
        geolocator.geocode,
        min_delay_seconds=1
    )

    for city in cities:
        location = geocode(
            f"{city.city_name}, {countries[city.city_name]}"
        )

        if location is None:
            print(f"Координати міста {city.city_name} не знайдено")
            return False

        city.lat = location.latitude
        city.lon = location.longitude

    for city in cities:
        print(city)

    return True

def calculate_road_distances(cities_list, roads_list, sea_connections):
    cities_map = {c.city_name: c for c in cities_list}
    graph = {c.city_name: [] for c in cities_list}

    for from_city, to_city in roads_list:
        c1 = cities_map.get(from_city)
        c2 = cities_map.get(to_city)

        if not c1 or not c2:
            print(f"місто {from_city} або {to_city} не знайдено")
            continue

        distance = round(
            geodesic(
                (c1.lat, c1.lon),
                (c2.lat, c2.lon)
            ).kilometers, 2
        )

        graph[from_city].append((to_city, distance))
        graph[to_city].append((from_city, distance))

        print(f"{from_city} -> {to_city}: {distance} km")

    for from_city, to_city in sea_connections:
        c1 = cities_map.get(from_city)
        c2 = cities_map.get(to_city)

        distance = round(
            geodesic(
                (c1.lat, c1.lon),
                (c2.lat, c2.lon)
            ).kilometers, 2
        )

        graph[from_city].append((to_city, distance))
        graph[to_city].append((from_city, distance))
        
        print(f"{from_city} -> {to_city}: {distance} km (sea)")

    return graph

def dijkstra(graph, start, finish):
    distances = {city: float("inf") for city in graph}
    previous = {}
    visited = []

    distances[start] = 0

    while len(visited) < len(graph):
        current_city = None
        min_distance = float("inf")

        for city in graph:
            if city not in visited and distances[city] < min_distance:
                current_city = city
                min_distance = distances[city]

        if current_city is None:
            break

        if current_city == finish:
            break

        visited.append(current_city)

        for next_city, distance in graph[current_city]:
            new_distance = distances[current_city] + distance

            if new_distance < distances[next_city]:
                distances[next_city] = new_distance
                previous[next_city] = current_city

    if distances[finish] == float("inf"):
        return [], float("inf")

    path = []
    current_city = finish

    while current_city != start:
        path.append(current_city)
        current_city = previous[current_city]

    path.append(start)
    path.reverse()

    return path, distances[finish]

def get_path_distance(graph, path):
    total_distance = 0

    for i in range(len(path) - 1):
        for next_city, distance in graph[path[i]]:
            if next_city == path[i + 1]:
                total_distance += distance
                break

    return total_distance

def main():
    city_data = [
        ("Vienna", "Austria"),
        ("Graz", "Austria"),
        ("Maribor", "Slovenia"),
        ("Zagreb", "Croatia"),
        ("Belgrade", "Serbia"),
        ("Nis", "Serbia"),
        ("Sofia", "Bulgaria"),
        ("Budapest", "Hungary"),
        ("Szeged", "Hungary"),
        ("Subotica", "Serbia"),
        ("Novi Sad", "Serbia"),
        ("Bratislava", "Slovakia"),
        ("Istanbul", "Turkey"),
        ("Mumbai", "India"),
        ("Pune", "India"),
        ("Hyderabad", "India"),
        ("Bengaluru", "India"),
        ("Chennai", "India"),
        ("Nagapattinam", "India"),
        ("Kankesanthurai", "Sri Lanka"),
        ("Jaffna", "Sri Lanka"),
        ("Anuradhapura", "Sri Lanka"),
        ("Kurunegala", "Sri Lanka"),
        ("Colombo", "Sri Lanka")
    ]

    countries = {name: country for name, country in city_data}

    cities = [
        City(name)
        for name, country in city_data
    ]

    route1 = [
        "Vienna", "Graz", "Maribor", "Zagreb",
        "Belgrade", "Nis", "Sofia", "Istanbul",
        "Mumbai", "Pune", "Bengaluru", "Chennai",
        "Nagapattinam", "Kankesanthurai", "Jaffna",
        "Anuradhapura", "Kurunegala", "Colombo"
    ]

    route2 = [
        "Vienna", "Budapest", "Szeged", "Subotica",
        "Belgrade", "Nis", "Sofia", "Istanbul",
        "Mumbai", "Hyderabad", "Bengaluru", "Chennai",
        "Nagapattinam", "Kankesanthurai", "Jaffna",
        "Anuradhapura", "Kurunegala", "Colombo"
    ]

    route3 = [
        "Vienna", "Bratislava", "Budapest", "Szeged",
        "Subotica", "Novi Sad", "Belgrade", "Nis",
        "Sofia", "Istanbul", "Mumbai", "Pune",
        "Hyderabad", "Bengaluru", "Chennai",
        "Nagapattinam", "Kankesanthurai", "Jaffna",
        "Anuradhapura", "Kurunegala", "Colombo"
    ]

    routes = [route1, route2, route3]

    sea_connections = [
        ("Istanbul", "Mumbai"),
        ("Nagapattinam", "Kankesanthurai")
    ]

    roads = []

    for route in routes:
        for i in range(len(route) - 1):
            road = (route[i], route[i + 1])

            if road not in sea_connections and road[::-1] not in sea_connections:
                if road not in roads and road[::-1] not in roads:
                    roads.append(road)

    city1 = "Vienna"
    city2 = "Colombo"

    print("Координати міст")

    if not get_city_coordinates(cities, countries):
        return

    print("\nВідстані між містами")

    graph = calculate_road_distances(
        cities, roads, sea_connections
    )

    print("\nТри маршрути")

    for number, route in enumerate(routes, start=1):
        distance = get_path_distance(graph, route)

        print(f"\nмаршрут {number}")
        print(" -> ".join(route))
        print(f"Відстань: {distance:.2f} km")

    print("\nНайкоротший шлях")

    shortest_path, shortest_distance = dijkstra(
        graph, city1, city2
    )

    if not shortest_path:
        print("Шлях між містами не знайдено")
        return

    print(" -> ".join(shortest_path))
    print(f"Загальна відстань: {shortest_distance:.2f} km")

    print("\nСписок міст на найкоротшому шляху")

    cities_map = {c.city_name: c for c in cities}

    for city_name in shortest_path:
        print(cities_map[city_name])

if __name__ == "__main__":
    main()