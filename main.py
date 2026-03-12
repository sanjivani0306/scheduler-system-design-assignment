from lru_cache import LRUCache
from event_scheduler import can_attend_all,min_rooms_required


print("LRU CACHE TEST")

cache = LRUCache(2)

cache.put(1,10)
cache.put(2,20)

print(cache.get(1))

cache.put(3,30)

print(cache.get(2))


print("\nEVENT SCHEDULER")

events = [(9,10),(10,11),(11,12)]

print("Can attend all:",can_attend_all(events))


events2 = [(9,11),(10,12),(11,13)]

print("Rooms required:",min_rooms_required(events2))