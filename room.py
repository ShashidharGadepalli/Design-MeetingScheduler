from meeting import Meeting

class Room:

    def __init__(self,room_Id):

        self._roomId = room_Id
        self.meetings = {}

    def get_roomId(self):
        return self._roomId

    def add(self,meeting:Meeting):
        Id = meeting.get_meetingId()
        if Id in self.meetings:
            return None

        self.meetings[Id] = meeting

    def is_Free(self,start,end):

        for meeting in self.meetings.values():

            if meeting.overlaps(start,end):
                return False
        return True

    def show_allMeetings(self):
        print(f"All meetings in {self._roomId}")
        for meeting in self.meetings.values():
            print (f"Start TIme : {meeting.get_startTime()}. EndTime : {meeting.get_endTime()}")
    def remove(self,meeting:Meeting):

        Id = meeting.get_meetingId()
        if Id not in self.meetings:
            return False

        del self.meetings[Id]
        return True