


drop table if exists Student;
drop table if exists Club;
drop table if exists Member;
drop table if exists Faculty;
drop table if exists Advise;
drop table if exists Events;
drop table if exists Meetings;

create table Student (
    id char(9) primary key,
    name varchar(50)
);

create table Club (
    name varchar(50) primary key,
    clubDescription text
);

create table Member (
    studentID char(9),
    clubName varchar(50),
    -- memberYear is the school year the membership is for, named by the year it
    -- starts in (the 2025/2026 school year is stored as 2025).
    memberYear int,
    constraint fk_member_id foreign key (studentID) references Student(id),
    constraint fk_member_club foreign key (clubName) references Club(name),
    -- memberYear is part of the primary key because memberships can change from
    -- year to year. With only (studentID, clubName) as the key, a student could
    -- be in a club for one year only; rejoining the same club in a later year
    -- would fail as a duplicate. Including the year keeps one row per student,
    -- per club, per school year, so past years' memberships are kept as well.
    primary key(studentID, clubName, memberYear)
);

create table Faculty (
    id char(9) primary key,
    name varchar(50)
);

create table Advise (
    facultyID char(9),
    clubName varchar(50),
    -- adviseYear is the school year this faculty member advises the club, named
    -- by the year it starts in (the 2025/2026 school year is stored as 2025).
    adviseYear int,
    constraint fk_advise_id foreign key (facultyID) references Faculty(id),
    constraint fk_advise_club foreign key (clubName) references Club(name),
    -- The primary key is (clubName, adviseYear) so that each club can have only
    -- ONE advisor per school year: a second advisor for the same club and year
    -- is rejected as a duplicate key. facultyID is left out of the key on
    -- purpose, which means:
    --   * a club can have a different advisor in a different year, and
    --   * one faculty member can still advise many clubs (and many years).
    -- The old key, (facultyID, clubName), allowed several faculty to advise the
    -- same club at once and could not record which year someone advised.
    primary key (clubName, adviseYear),

    constraint uq_advise_faculty_year unique (facultyID, adviseYear)
);

create table Events (
    eventDate date,
    startTime time(3),
    clubName varchar(50),
    endTime time,
    eventDescription text,
    constraint fk_event_club foreign key (clubName) references Club(name),
    primary key (eventDate, startTime, clubName)
);

create table Meetings (
    meetingDate date,
    startTime time,
    clubName varchar(50),
    endTime time,
    classroom varchar(50),
    meetingDescription text,
    constraint fk_meeting_club foreign key (clubName) references Club(name),
    primary key (meetingDate, startTime, clubName)
);

SELECT
CONSTRAINT_SCHEMA,
TABLE_NAME,
CONSTRAINT_NAME,
CONSTRAINT_TYPE
FROM INFORMATION_SCHEMA.TABLE_CONSTRAINTS
WHERE CONSTRAINT_SCHEMA = DATABASE()
ORDER BY TABLE_NAME, CONSTRAINT_TYPE, CONSTRAINT_NAME;

-- Ensures no two events overlap
-- Assumes events/meetings are split into hour blocks
--
-- Rejects a new event if the SAME club already has an event or a meeting on
-- the same date at an overlapping time.
--
-- How the overlap test works: two time ranges overlap when the new one starts
-- before the existing one ends AND ends after the existing one starts:
--     new.startTime < existing.endTime and new.endTime > existing.startTime
-- Examples:
--   2:00-4:00 vs 3:00-4:00 -> overlap (rejected), even though the start times differ
--   2:00-3:00 vs 3:00-4:00 -> no overlap (allowed), one ends right as the other starts
-- The old trigger only compared start times, so it missed the first case. It
-- also checked every club, so two different clubs could not hold events at the
-- same time even though they don't conflict.
--
-- The second query checks the club's meetings too, so a club can't schedule a
-- field trip during one of its own meetings.
--
-- Events are field trips held off-site, so they have no classroom and are not
-- checked against other clubs' classroom bookings.
delimiter //
create trigger if not exists trigger_event_insert
before insert on Events
for each row
begin
if exists (
    select 1 from Events event
    where new.eventDate = event.eventDate
    and new.clubName = event.clubName
    and new.startTime < event.endTime
    and new.endTime > event.startTime
) or exists (
    select 1 from Meetings meeting
    where new.eventDate = meeting.meetingDate
    and new.clubName = meeting.clubName
    and new.startTime < meeting.endTime
    and new.endTime > meeting.startTime
)
then
    signal SQLSTATE '45000' set MESSAGE_TEXT = "Timeslot already taken!";
end if;
end//
delimiter ;

-- Ensures no two meetings overlap
-- Assumes events/meetings are split into hour blocks
--
-- Rejects a new meeting if, on the same date and at an overlapping time:
--   1. the SAME club already has a meeting (a club can't be in two places at once), or
--   2. ANY club already has a meeting in the SAME classroom (two clubs can't
--      book one room at the same time), or
--   3. the SAME club already has an event (field trip).
-- Checks 1 and 2 are combined in the first query with
-- "clubName matches OR classroom matches". Check 3 is the second query.
--
-- Different clubs meeting at the same time in different rooms is allowed.
--
-- The overlap test is the same one used in trigger_event_insert above:
--     new.startTime < existing.endTime and new.endTime > existing.startTime
-- which catches overlaps like 2:00-4:00 vs 3:00-4:00, while back-to-back slots
-- (2:00-3:00 then 3:00-4:00) are allowed.
delimiter //
create trigger if not exists trigger_meeting_insert
before insert on Meetings
for each row
begin
if exists (
    select 1 from Meetings meeting
    where new.meetingDate = meeting.meetingDate
    and (new.clubName = meeting.clubName or new.classroom = meeting.classroom)
    and new.startTime < meeting.endTime
    and new.endTime > meeting.startTime
) or exists (
    select 1 from Events event
    where new.meetingDate = event.eventDate
    and new.clubName = event.clubName
    and new.startTime < event.endTime
    and new.endTime > event.startTime
)
then
    signal SQLSTATE '45000' set MESSAGE_TEXT = "Timeslot already taken!";
end if;
end//
delimiter ;
