from __future__ import annotations

from typing import Any


def py_room_scheduler(meetings: list[list[int]]) -> dict[str, Any]:
    if not meetings:
        return {"rooms_needed": 0, "room_assignments": {}}
    rooms = []
    for start, end in sorted(meetings, key=lambda m: (m[0], m[1])):
        for room in rooms:
            if room[-1][1] <= start:
                room.append([start, end])
                break
        else:
            rooms.append([[start, end]])
    return {"rooms_needed": len(rooms), "room_assignments": {i: room for i, room in enumerate(rooms)}}
