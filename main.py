from meeting import Meeting
from room import Room
from meetingscheduler import MeetingScheduler


scheduler = MeetingScheduler([Room(123),Room(1345),Room(456)])

m1 = scheduler.book(123,6,9)
m2 = scheduler.book(123,9,10)
m3 = scheduler.book(1345,8,10)
m5 = scheduler.book(123,8,10)
print(scheduler.cancel(m1,123))
print(scheduler.cancel(m2,123))
print(scheduler.cancel(m1,456))
m4 = scheduler.book(123,8,10)

scheduler.rooms[123].show_allMeetings()