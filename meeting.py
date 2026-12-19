import uuid
class Meeting:

    def __init__(self,start,end):
        self.start = start
        self.end = end
        self._meetingId = str(uuid.uuid4())

    def get_startTime(self):
        return self.start

    def get_endTime(self):
        return self.end
    def get_meetingId(self):
        return self._meetingId

    def overlaps(self,next_start,next_end):

        return next_start<self.end and self.start<next_end