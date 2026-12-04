-- sample_data.sql
-- Sample data for the Club Management System schema.
-- Run this AFTER the schema and both triggers have been created, so the
-- triggers validate every Events/Meetings row as it is inserted.
--
-- Conventions used:
--   * Student IDs run 100000001-100000030, Faculty IDs 200000001-200000008.
--     (Admin ID 000000001 is hardcoded in LoginPage.py, so it is not used here.)
--   * Years are school years named by the year they start in:
--       2024 = 2024/25, 2025 = 2025/26, 2026 = 2026/27 (the current year).
--   * Events are off-site field trips, held on Saturdays.
--   * Meetings are weekly on weekdays, each club in its own classroom, so no
--     trigger conflicts occur.
--   * Dates before 2026-12-01 are "past"; later dates are "upcoming".

-- Optional reset so the file can be re-run (children first, to satisfy FKs)
delete from Meetings;
delete from Events;
delete from Advise;
delete from Member;
delete from Student;
delete from Faculty;
delete from Club;


-- ---------------------------------------------------------------------------
-- Students (30)
-- ---------------------------------------------------------------------------
insert into Student (id, name) values
('100000001', 'Olivia Martinez'),
('100000002', 'Liam Johnson'),
('100000003', 'Sophia Nguyen'),
('100000004', 'Noah Williams'),
('100000005', 'Ava Patel'),
('100000006', 'Ethan Brown'),
('100000007', 'Isabella Garcia'),
('100000008', 'Mason Kim'),
('100000009', 'Mia Thompson'),
('100000010', 'Lucas Anderson'),
('100000011', 'Amelia Davis'),
('100000012', 'Elijah Rodriguez'),
('100000013', 'Harper Wilson'),
('100000014', 'Logan Moore'),
('100000015', 'Evelyn Taylor'),
('100000016', 'Jackson Lee'),
('100000017', 'Abigail Hernandez'),
('100000018', 'Aiden Clark'),
('100000019', 'Emily Robinson'),
('100000020', 'Carter Lewis'),
('100000021', 'Zoe Walker'),
('100000022', 'Dylan Hall'),
('100000023', 'Chloe Young'),
('100000024', 'Owen Allen'),
('100000025', 'Grace Wright'),
('100000026', 'Wyatt Scott'),
('100000027', 'Layla Green'),
('100000028', 'Caleb Adams'),
('100000029', 'Nora Baker'),
('100000030', 'Isaac Turner');


-- ---------------------------------------------------------------------------
-- Faculty (8)
-- ---------------------------------------------------------------------------
insert into Faculty (id, name) values
('200000001', 'Dr. Margaret Holloway'),
('200000002', 'Prof. David Okafor'),
('200000003', 'Dr. Priya Raman'),
('200000004', 'Prof. James Whitfield'),
('200000005', 'Dr. Elena Vasquez'),
('200000006', 'Prof. Samuel Brooks'),
('200000007', 'Dr. Hannah Lindqvist'),
('200000008', 'Prof. Marcus Chen'),
('200000009', 'Dr. Aisha Rahman'),
('200000010', 'Prof. Thomas Nakamura'),
('200000011', 'Dr. Olivia Petrov'),
('200000012', 'Prof. Daniel Mensah');


-- ---------------------------------------------------------------------------
-- Clubs (12)
-- ---------------------------------------------------------------------------
insert into Club (name, clubDescription) values
('Chess Club',
 'A welcoming space for players of every level. We hold casual games, strategy lessons, a rating ladder, and travel to scholastic tournaments.'),
('Robotics Club',
 'Design, build, and program competition robots. Members learn CAD, electronics, and programming while preparing for regional robotics events.'),
('Debate Society',
 'Sharpen public speaking and critical thinking through structured debate formats, practice rounds, and invitational tournaments.'),
('Photography Club',
 'Explore photography through photo walks, critique nights, and editing workshops. Cameras of all kinds are welcome, including phones.'),
('Environmental Action Club',
 'Student-led sustainability projects including campus recycling audits, tree plantings, cleanups, and a community garden.'),
('Computer Science Club',
 'Peer learning for programmers: Git, algorithms, web and app development, hackathons, and visits to local tech companies.'),
('Drama Club',
 'Acting, directing, and stagecraft. We produce a winter showcase and a spring play, and attend professional productions.'),
('Book Club',
 'A monthly reading group covering fiction, nonfiction, and poetry, with author events and a holiday book swap.'),
('Anime Club',
 'Weekly screenings and discussion of anime and manga, drawing workshops, cosplay planning, and convention trips.'),
('Hiking & Outdoors Club',
 'Day hikes, trail safety workshops, and navigation basics for beginners and experienced hikers alike.'),
('Entrepreneurship Club',
 'Turn ideas into ventures with pitch nights, business model workshops, founder talks, and a spring pitch competition.'),
('Volunteer Corps',
 'Organizes community service projects such as food bank shifts, toy drives, and home-building days, and tracks volunteer hours.');


-- ---------------------------------------------------------------------------
-- Advise: one advisor per club per school year (12 clubs x 3 years = 36)
-- ---------------------------------------------------------------------------
insert into Advise (facultyID, clubName, adviseYear) values
-- Chess Club
('200000004', 'Chess Club', 2024),
('200000004', 'Chess Club', 2025),
('200000004', 'Chess Club', 2026),
-- Robotics Club
('200000002', 'Robotics Club', 2024),
('200000002', 'Robotics Club', 2025),
('200000008', 'Robotics Club', 2026),
-- Debate Society
('200000001', 'Debate Society', 2024),
('200000006', 'Debate Society', 2025),
('200000006', 'Debate Society', 2026),
-- Photography Club
('200000007', 'Photography Club', 2024),
('200000007', 'Photography Club', 2025),
('200000007', 'Photography Club', 2026),
-- Environmental Action Club
('200000005', 'Environmental Action Club', 2024),
('200000005', 'Environmental Action Club', 2025),
('200000003', 'Environmental Action Club', 2026),
-- Computer Science Club
('200000008', 'Computer Science Club', 2024),
('200000008', 'Computer Science Club', 2025),
('200000002', 'Computer Science Club', 2026),
-- Drama Club
('200000006', 'Drama Club', 2024),
('200000001', 'Drama Club', 2025),
('200000001', 'Drama Club', 2026),
-- Book Club
('200000009', 'Book Club', 2024),
('200000009', 'Book Club', 2025),
('200000005', 'Book Club', 2026),
-- Anime Club
('200000010', 'Anime Club', 2024),
('200000010', 'Anime Club', 2025),
('200000010', 'Anime Club', 2026),
-- Hiking & Outdoors Club
('200000003', 'Hiking & Outdoors Club', 2024),
('200000003', 'Hiking & Outdoors Club', 2025),
('200000011', 'Hiking & Outdoors Club', 2026),
-- Entrepreneurship Club
('200000011', 'Entrepreneurship Club', 2024),
('200000011', 'Entrepreneurship Club', 2025),
('200000012', 'Entrepreneurship Club', 2026),
-- Volunteer Corps
('200000012', 'Volunteer Corps', 2024),
('200000012', 'Volunteer Corps', 2025),
('200000009', 'Volunteer Corps', 2026);


-- ---------------------------------------------------------------------------
-- Members: 2024/25 (35 rows)
-- ---------------------------------------------------------------------------
insert into Member (studentID, clubName, memberYear) values
('100000001', 'Chess Club', 2024),
('100000006', 'Chess Club', 2024),
('100000010', 'Chess Club', 2024),
('100000014', 'Chess Club', 2024),

('100000002', 'Robotics Club', 2024),
('100000008', 'Robotics Club', 2024),
('100000016', 'Robotics Club', 2024),

('100000003', 'Debate Society', 2024),
('100000009', 'Debate Society', 2024),
('100000011', 'Debate Society', 2024),

('100000007', 'Photography Club', 2024),
('100000013', 'Photography Club', 2024),
('100000015', 'Photography Club', 2024),

('100000005', 'Environmental Action Club', 2024),
('100000011', 'Environmental Action Club', 2024),
('100000018', 'Environmental Action Club', 2024),

('100000002', 'Computer Science Club', 2024),
('100000004', 'Computer Science Club', 2024),
('100000008', 'Computer Science Club', 2024),

('100000009', 'Drama Club', 2024),
('100000013', 'Drama Club', 2024),
('100000017', 'Drama Club', 2024),

('100000001', 'Book Club', 2024),
('100000015', 'Book Club', 2024),
('100000019', 'Book Club', 2024),

('100000004', 'Anime Club', 2024),
('100000012', 'Anime Club', 2024),
('100000014', 'Anime Club', 2024),

('100000005', 'Hiking & Outdoors Club', 2024),
('100000010', 'Hiking & Outdoors Club', 2024),
('100000020', 'Hiking & Outdoors Club', 2024),

('100000003', 'Entrepreneurship Club', 2024),
('100000016', 'Entrepreneurship Club', 2024),

('100000001', 'Volunteer Corps', 2024),
('100000007', 'Volunteer Corps', 2024);


-- ---------------------------------------------------------------------------
-- Members: 2025/26 (57 rows)
-- ---------------------------------------------------------------------------
insert into Member (studentID, clubName, memberYear) values
('100000001', 'Chess Club', 2025),
('100000006', 'Chess Club', 2025),
('100000010', 'Chess Club', 2025),
('100000014', 'Chess Club', 2025),
('100000018', 'Chess Club', 2025),
('100000022', 'Chess Club', 2025),

('100000002', 'Robotics Club', 2025),
('100000006', 'Robotics Club', 2025),
('100000008', 'Robotics Club', 2025),
('100000016', 'Robotics Club', 2025),
('100000020', 'Robotics Club', 2025),
('100000024', 'Robotics Club', 2025),

('100000003', 'Debate Society', 2025),
('100000009', 'Debate Society', 2025),
('100000011', 'Debate Society', 2025),
('100000017', 'Debate Society', 2025),
('100000025', 'Debate Society', 2025),

('100000007', 'Photography Club', 2025),
('100000013', 'Photography Club', 2025),
('100000015', 'Photography Club', 2025),
('100000023', 'Photography Club', 2025),
('100000027', 'Photography Club', 2025),

('100000005', 'Environmental Action Club', 2025),
('100000011', 'Environmental Action Club', 2025),
('100000021', 'Environmental Action Club', 2025),
('100000026', 'Environmental Action Club', 2025),

('100000002', 'Computer Science Club', 2025),
('100000004', 'Computer Science Club', 2025),
('100000008', 'Computer Science Club', 2025),
('100000012', 'Computer Science Club', 2025),
('100000022', 'Computer Science Club', 2025),

('100000009', 'Drama Club', 2025),
('100000013', 'Drama Club', 2025),
('100000017', 'Drama Club', 2025),
('100000019', 'Drama Club', 2025),
('100000027', 'Drama Club', 2025),

('100000001', 'Book Club', 2025),
('100000015', 'Book Club', 2025),
('100000019', 'Book Club', 2025),
('100000029', 'Book Club', 2025),

('100000004', 'Anime Club', 2025),
('100000012', 'Anime Club', 2025),
('100000014', 'Anime Club', 2025),
('100000018', 'Anime Club', 2025),
('100000024', 'Anime Club', 2025),

('100000005', 'Hiking & Outdoors Club', 2025),
('100000010', 'Hiking & Outdoors Club', 2025),
('100000020', 'Hiking & Outdoors Club', 2025),
('100000028', 'Hiking & Outdoors Club', 2025),

('100000003', 'Entrepreneurship Club', 2025),
('100000016', 'Entrepreneurship Club', 2025),
('100000020', 'Entrepreneurship Club', 2025),
('100000025', 'Entrepreneurship Club', 2025),

('100000001', 'Volunteer Corps', 2025),
('100000007', 'Volunteer Corps', 2025),
('100000009', 'Volunteer Corps', 2025),
('100000021', 'Volunteer Corps', 2025);


-- ---------------------------------------------------------------------------
-- Members: 2026/27, the current year (73 rows)
-- ---------------------------------------------------------------------------
insert into Member (studentID, clubName, memberYear) values
('100000001', 'Chess Club', 2026),
('100000006', 'Chess Club', 2026),
('100000010', 'Chess Club', 2026),
('100000014', 'Chess Club', 2026),
('100000022', 'Chess Club', 2026),
('100000029', 'Chess Club', 2026),

('100000002', 'Robotics Club', 2026),
('100000006', 'Robotics Club', 2026),
('100000008', 'Robotics Club', 2026),
('100000016', 'Robotics Club', 2026),
('100000020', 'Robotics Club', 2026),
('100000024', 'Robotics Club', 2026),
('100000030', 'Robotics Club', 2026),

('100000003', 'Debate Society', 2026),
('100000009', 'Debate Society', 2026),
('100000011', 'Debate Society', 2026),
('100000017', 'Debate Society', 2026),
('100000021', 'Debate Society', 2026),
('100000025', 'Debate Society', 2026),

('100000007', 'Photography Club', 2026),
('100000013', 'Photography Club', 2026),
('100000015', 'Photography Club', 2026),
('100000019', 'Photography Club', 2026),
('100000023', 'Photography Club', 2026),
('100000027', 'Photography Club', 2026),

('100000005', 'Environmental Action Club', 2026),
('100000011', 'Environmental Action Club', 2026),
('100000018', 'Environmental Action Club', 2026),
('100000021', 'Environmental Action Club', 2026),
('100000026', 'Environmental Action Club', 2026),
('100000028', 'Environmental Action Club', 2026),

('100000002', 'Computer Science Club', 2026),
('100000004', 'Computer Science Club', 2026),
('100000008', 'Computer Science Club', 2026),
('100000012', 'Computer Science Club', 2026),
('100000016', 'Computer Science Club', 2026),
('100000022', 'Computer Science Club', 2026),
('100000030', 'Computer Science Club', 2026),

('100000009', 'Drama Club', 2026),
('100000013', 'Drama Club', 2026),
('100000017', 'Drama Club', 2026),
('100000019', 'Drama Club', 2026),
('100000025', 'Drama Club', 2026),
('100000027', 'Drama Club', 2026),

('100000001', 'Book Club', 2026),
('100000015', 'Book Club', 2026),
('100000019', 'Book Club', 2026),
('100000023', 'Book Club', 2026),
('100000029', 'Book Club', 2026),

('100000004', 'Anime Club', 2026),
('100000012', 'Anime Club', 2026),
('100000014', 'Anime Club', 2026),
('100000018', 'Anime Club', 2026),
('100000024', 'Anime Club', 2026),
('100000028', 'Anime Club', 2026),

('100000005', 'Hiking & Outdoors Club', 2026),
('100000010', 'Hiking & Outdoors Club', 2026),
('100000020', 'Hiking & Outdoors Club', 2026),
('100000026', 'Hiking & Outdoors Club', 2026),
('100000028', 'Hiking & Outdoors Club', 2026),
('100000030', 'Hiking & Outdoors Club', 2026),

('100000003', 'Entrepreneurship Club', 2026),
('100000012', 'Entrepreneurship Club', 2026),
('100000016', 'Entrepreneurship Club', 2026),
('100000020', 'Entrepreneurship Club', 2026),
('100000025', 'Entrepreneurship Club', 2026),

('100000001', 'Volunteer Corps', 2026),
('100000005', 'Volunteer Corps', 2026),
('100000007', 'Volunteer Corps', 2026),
('100000009', 'Volunteer Corps', 2026),
('100000011', 'Volunteer Corps', 2026),
('100000021', 'Volunteer Corps', 2026),
('100000029', 'Volunteer Corps', 2026);


-- ---------------------------------------------------------------------------
-- Events: off-site field trips, all on Saturdays (31 rows)
-- ---------------------------------------------------------------------------
insert into Events (eventDate, startTime, clubName, endTime, eventDescription) values
-- Spring 2026 (previous school year)
('2026-02-21', '08:00:00', 'Debate Society',          '18:00:00', 'Regional high-stakes invitational debate tournament at a partner university.'),
('2026-03-14', '08:00:00', 'Chess Club',              '17:00:00', 'Spring regional scholastic chess tournament.'),
('2026-04-11', '08:00:00', 'Hiking & Outdoors Club',  '16:00:00', 'Day hike through the Red River Gorge with a trail lunch at the overlook.'),
('2026-04-25', '09:00:00', 'Environmental Action Club','12:00:00', 'Earth Week creek cleanup along Town Branch Trail.'),

-- Fall 2026 (past)
('2026-09-19', '08:00:00', 'Hiking & Outdoors Club',  '16:00:00', 'Season-opening day hike with a beginner-friendly loop trail.'),
('2026-09-26', '09:00:00', 'Environmental Action Club','12:00:00', 'Roadside and trail litter cleanup with the city parks department.'),
('2026-10-03', '09:00:00', 'Photography Club',        '13:00:00', 'Fall foliage photo walk at a local nature sanctuary.'),
('2026-10-10', '09:00:00', 'Robotics Club',           '15:00:00', 'Trip to a regional robotics scrimmage to scout teams and see robot designs up close.'),
('2026-10-17', '08:00:00', 'Chess Club',              '17:00:00', 'Fall scholastic chess tournament, five rounds with rated play.'),
('2026-10-24', '08:00:00', 'Debate Society',          '18:00:00', 'Fall invitational debate tournament; novice and varsity divisions.'),
('2026-10-31', '13:00:00', 'Drama Club',              '17:00:00', 'Matinee performance at a professional theater followed by a cast Q&A.'),
('2026-11-07', '10:00:00', 'Entrepreneurship Club',   '13:00:00', 'Tour of a local startup incubator and a conversation with resident founders.'),
('2026-11-14', '09:00:00', 'Computer Science Club',   '21:00:00', 'Regional collegiate hackathon, day-long build sprint with mentors.'),
('2026-11-21', '09:00:00', 'Volunteer Corps',         '12:00:00', 'Morning sorting and packing shift at the regional food bank.'),

-- Upcoming (Dec 2026 - Apr 2027)
('2026-12-05', '11:00:00', 'Book Club',               '14:00:00', 'Visit to an independent used bookstore with a local author reading.'),
('2026-12-05', '12:00:00', 'Anime Club',              '18:00:00', 'Trip to a regional anime and gaming convention.'),
('2026-12-12', '09:00:00', 'Volunteer Corps',         '13:00:00', 'Holiday toy drive: sorting and wrapping donations for local families.'),
('2026-12-12', '18:00:00', 'Photography Club',        '21:00:00', 'Night photography session at a holiday light display; tripods recommended.'),
('2026-12-19', '09:00:00', 'Hiking & Outdoors Club',  '14:00:00', 'Winter solstice hike with hot cocoa at the summit.'),
('2027-01-16', '08:00:00', 'Chess Club',              '18:00:00', 'Winter Open chess tournament with four rated rounds.'),
('2027-01-23', '09:00:00', 'Robotics Club',           '15:00:00', 'Build season kickoff watch party and workshop at a partner high school.'),
('2027-01-30', '08:00:00', 'Debate Society',          '18:00:00', 'Winter invitational debate tournament.'),
('2027-02-06', '09:00:00', 'Environmental Action Club','12:00:00', 'Tree planting day at a city park.'),
('2027-02-13', '13:00:00', 'Drama Club',              '17:00:00', 'Matinee of a touring musical, with backstage tour.'),
('2027-02-20', '10:00:00', 'Entrepreneurship Club',   '16:00:00', 'Collegiate pitch competition; club teams present and watch finalists.'),
('2027-02-27', '10:00:00', 'Computer Science Club',   '14:00:00', 'Tour of a local software company with an engineering Q&A.'),
('2027-03-06', '10:00:00', 'Anime Club',              '18:00:00', 'Spring convention trip: artist alley, panels, and a cosplay meetup.'),
('2027-03-20', '08:00:00', 'Hiking & Outdoors Club',  '17:00:00', 'Spring full-day hike to a natural stone arch.'),
('2027-04-10', '09:00:00', 'Photography Club',        '13:00:00', 'Spring blossom photo walk at the arboretum.'),
('2027-04-17', '10:00:00', 'Book Club',               '16:00:00', 'Regional literary festival: author panels and book signings.'),
('2027-04-24', '08:00:00', 'Volunteer Corps',         '15:00:00', 'Home-building volunteer day with a local housing nonprofit.');


-- ---------------------------------------------------------------------------
-- Meetings: weekly weekday meetings, one fixed room per club (48 rows)
-- ---------------------------------------------------------------------------
insert into Meetings (meetingDate, startTime, clubName, endTime, classroom, meetingDescription) values
-- Chess Club: Mondays 3-4 PM, Hall 101
('2026-11-09', '15:00:00', 'Chess Club', '16:00:00', 'Hall 101', 'Opening principles review followed by casual rated games.'),
('2026-11-16', '15:00:00', 'Chess Club', '16:00:00', 'Hall 101', 'Endgame practice on king-and-pawn positions, then a ladder match.'),
('2026-12-07', '15:00:00', 'Chess Club', '16:00:00', 'Hall 101', 'Tournament prep: timed mock rounds ahead of the Winter Open.'),
('2027-01-11', '15:00:00', 'Chess Club', '16:00:00', 'Hall 101', 'Spring kickoff: rating ladder reset and new member pairings.'),

-- Robotics Club: Tuesdays 4-6 PM, Engineering Lab 210
('2026-11-10', '16:00:00', 'Robotics Club', '18:00:00', 'Engineering Lab 210', 'Design review of drivetrain prototypes and CAD cleanup.'),
('2026-11-17', '16:00:00', 'Robotics Club', '18:00:00', 'Engineering Lab 210', 'Build session: chassis assembly and electronics wiring.'),
('2026-12-08', '16:00:00', 'Robotics Club', '18:00:00', 'Engineering Lab 210', 'Programming workshop on autonomous routines and sensor calibration.'),
('2027-01-12', '16:00:00', 'Robotics Club', '18:00:00', 'Engineering Lab 210', 'Build season kickoff: game manual walkthrough and strategy brainstorm.'),

-- Debate Society: Wednesdays 3-4 PM, Hall 204
('2026-11-11', '15:00:00', 'Debate Society', '16:00:00', 'Hall 204', 'Practice round: public forum debate on renewable energy subsidies.'),
('2026-11-18', '15:00:00', 'Debate Society', '16:00:00', 'Hall 204', 'Workshop on rebuttals and cross-examination technique.'),
('2026-12-09', '15:00:00', 'Debate Society', '16:00:00', 'Hall 204', 'Mock tournament rounds judged by faculty volunteers.'),
('2027-01-13', '15:00:00', 'Debate Society', '16:00:00', 'Hall 204', 'Spring kickoff: topic announcement and research assignments.'),

-- Photography Club: Thursdays 3-4 PM, Art Studio 12
('2026-11-12', '15:00:00', 'Photography Club', '16:00:00', 'Art Studio 12', 'Critique night: members share and discuss their autumn shots.'),
('2026-11-19', '15:00:00', 'Photography Club', '16:00:00', 'Art Studio 12', 'Workshop on manual exposure: aperture, shutter speed, and ISO.'),
('2026-12-10', '15:00:00', 'Photography Club', '16:00:00', 'Art Studio 12', 'Editing session covering photo organization and color grading basics.'),
('2027-01-14', '15:00:00', 'Photography Club', '16:00:00', 'Art Studio 12', 'Planning session for winter photo walks and the spring exhibit.'),

-- Environmental Action Club: Fridays 12-1 PM, Science 305
('2026-11-13', '12:00:00', 'Environmental Action Club', '13:00:00', 'Science 305', 'Campus sustainability audit: review of recycling and energy findings.'),
('2026-11-20', '12:00:00', 'Environmental Action Club', '13:00:00', 'Science 305', 'Planning the tree planting event and collecting volunteer sign-ups.'),
('2026-12-11', '12:00:00', 'Environmental Action Club', '13:00:00', 'Science 305', 'Guest speaker from the city sustainability office on composting programs.'),
('2027-01-15', '12:00:00', 'Environmental Action Club', '13:00:00', 'Science 305', 'Spring kickoff: Earth Week goals and campus garden plan.'),

-- Computer Science Club: Mondays 5-6 PM, Computer Lab 118
('2026-11-09', '17:00:00', 'Computer Science Club', '18:00:00', 'Computer Lab 118', 'Intro to Git and GitHub: branching, merging, and pull requests.'),
('2026-11-16', '17:00:00', 'Computer Science Club', '18:00:00', 'Computer Lab 118', 'Algorithm study group focused on dynamic programming problems.'),
('2026-12-07', '17:00:00', 'Computer Science Club', '18:00:00', 'Computer Lab 118', 'Hackathon retrospective and project showcase.'),
('2027-01-11', '17:00:00', 'Computer Science Club', '18:00:00', 'Computer Lab 118', 'Spring kickoff: forming project teams for semester-long app builds.'),

-- Drama Club: Tuesdays 5-7 PM, Theater 100
('2026-11-10', '17:00:00', 'Drama Club', '19:00:00', 'Theater 100', 'Auditions for the winter showcase with cold readings.'),
('2026-11-17', '17:00:00', 'Drama Club', '19:00:00', 'Theater 100', 'Rehearsal: blocking for acts one and two.'),
('2026-12-08', '17:00:00', 'Drama Club', '19:00:00', 'Theater 100', 'Dress rehearsal with lighting and sound cues.'),
('2027-01-12', '17:00:00', 'Drama Club', '19:00:00', 'Theater 100', 'Spring kickoff: script selection vote and crew assignments.'),

-- Book Club: Wednesdays 12-1 PM, Library 2B
('2026-11-11', '12:00:00', 'Book Club', '13:00:00', 'Library 2B', 'Discussion of the first half of the month''s novel.'),
('2026-11-18', '12:00:00', 'Book Club', '13:00:00', 'Library 2B', 'Discussion of the final chapters and the book''s central themes.'),
('2026-12-09', '12:00:00', 'Book Club', '13:00:00', 'Library 2B', 'Holiday book swap and vote on the next reading list.'),
('2027-01-13', '12:00:00', 'Book Club', '13:00:00', 'Library 2B', 'Spring kickoff: choosing the reading list for the semester.'),

-- Anime Club: Thursdays 6-7 PM, Hall 210
('2026-11-12', '18:00:00', 'Anime Club', '19:00:00', 'Hall 210', 'Double-episode screening and discussion of animation styles.'),
('2026-11-19', '18:00:00', 'Anime Club', '19:00:00', 'Hall 210', 'Manga drawing workshop on panel layout and character design.'),
('2026-12-10', '18:00:00', 'Anime Club', '19:00:00', 'Hall 210', 'Costume and fan art planning for the upcoming convention trip.'),
('2027-01-14', '18:00:00', 'Anime Club', '19:00:00', 'Hall 210', 'Spring kickoff: members vote on the seasonal watch list.'),

-- Hiking & Outdoors Club: Fridays 4-5 PM, Gym Annex 3
('2026-11-13', '16:00:00', 'Hiking & Outdoors Club', '17:00:00', 'Gym Annex 3', 'Trail safety and gear checklist workshop.'),
('2026-11-20', '16:00:00', 'Hiking & Outdoors Club', '17:00:00', 'Gym Annex 3', 'Trip planning: route review and carpools for the solstice hike.'),
('2026-12-11', '16:00:00', 'Hiking & Outdoors Club', '17:00:00', 'Gym Annex 3', 'Map reading and compass navigation basics.'),
('2027-01-15', '16:00:00', 'Hiking & Outdoors Club', '17:00:00', 'Gym Annex 3', 'Spring kickoff: building the trail calendar for the semester.'),

-- Entrepreneurship Club: Tuesdays 12-1 PM, Business 120
('2026-11-10', '12:00:00', 'Entrepreneurship Club', '13:00:00', 'Business 120', 'Idea pitch night: three-minute startup pitches with peer feedback.'),
('2026-11-17', '12:00:00', 'Entrepreneurship Club', '13:00:00', 'Business 120', 'Workshop on building a lean business model canvas.'),
('2026-12-08', '12:00:00', 'Entrepreneurship Club', '13:00:00', 'Business 120', 'Guest speaker: a local founder shares first-year lessons.'),
('2027-01-12', '12:00:00', 'Entrepreneurship Club', '13:00:00', 'Business 120', 'Spring kickoff: forming teams for the pitch competition.'),

-- Volunteer Corps: Wednesdays 5-6 PM, Student Center 150
('2026-11-11', '17:00:00', 'Volunteer Corps', '18:00:00', 'Student Center 150', 'Planning the holiday toy drive: logistics and shift schedule.'),
('2026-11-18', '17:00:00', 'Volunteer Corps', '18:00:00', 'Student Center 150', 'Volunteer training on food bank safety and sorting guidelines.'),
('2026-12-09', '17:00:00', 'Volunteer Corps', '18:00:00', 'Student Center 150', 'Toy drive wrap-up and volunteer hour log review.'),
('2027-01-13', '17:00:00', 'Volunteer Corps', '18:00:00', 'Student Center 150', 'Spring kickoff: service project calendar and partner organizations.');


-- ---------------------------------------------------------------------------
-- Sanity check: row counts per table
-- Expected: Student 30, Faculty 8, Club 12, Advise 36, Member 165,
--           Events 31, Meetings 48
-- ---------------------------------------------------------------------------
-- select 'Student' as tbl, count(*) as n from Student
-- union all select 'Faculty',  count(*) from Faculty
-- union all select 'Club',     count(*) from Club
-- union all select 'Advise',   count(*) from Advise
-- union all select 'Member',   count(*) from Member
-- union all select 'Events',   count(*) from Events
-- union all select 'Meetings', count(*) from Meetings;