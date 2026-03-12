def can_attend_all(events):

    events.sort()

    for i in range(1,len(events)):

        if events[i][0] < events[i-1][1]:
            return False

    return True



def min_rooms_required(events):

    if not events:
        return 0

    start = sorted([i[0] for i in events])
    end = sorted([i[1] for i in events])

    s = 0
    e = 0

    rooms = 0
    max_rooms = 0

    while s < len(events):

        if start[s] < end[e]:

            rooms += 1
            s += 1

        else:

            rooms -= 1
            e += 1

        max_rooms = max(max_rooms,rooms)

    return max_rooms