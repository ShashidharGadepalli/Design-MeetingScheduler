from room import Room
from meeting import Meeting

class MeetingScheduler:

    def __init__(self,rooms:list[Room]):
        self.rooms = {room.get_roomId(): room for room in rooms}

    def book(self,roomId,start,end):

        if roomId not in self.rooms:
            return None

        room = self.rooms[roomId]

        if not room.is_Free(start,end):
            print("Room is Not aVailable")
            return None

        meet = Meeting(start,end)

        room.add(meet)
        print(meet.get_meetingId())
        return meet

    def cancel(self,meet:Meeting,roomId):

        if roomId not in self.rooms:
            print(ValueError("Invalid Room ID"))

        room = self.rooms[roomId]
        return room.remove(meet)