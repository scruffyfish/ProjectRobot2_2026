# Sprint Plan

Project: RobotProject2 - Using Agile with micro:bit Robot (Face Recognition)

The project uses three time-boxed Scrum sprints of three days each. The
same student acts as Product Owner, Scrum Master and Developer, using one
branch per role.

## Roles

| Role | Branch | Responsibility |
|---|---|---|
| Product Owner | `product-owner` | Product backlog, user stories, acceptance criteria, prioritisation |
| Scrum Master | `scrum-master` | Sprint plan, time-boxing, burndown tracking, retrospective |
| Developer | `developer` | K210 and micro:bit implementation, integration and testing |

## Sprint 1 - Platform and display

**Time-box:** Days 1-3

**Sprint goal:** Build a working micro:bit robot that can display numbers
and move.

**Selected stories:** US-01, US-02, US-03, US-08

**Tasks:**

1. Set up the project repository and role branches.
2. Assemble the micro:bit V2, Tinybit board and K210 module on the car.
3. Flash the Yahboom Tinybit MicroPython V2 firmware.
4. Implement a test program that shows 1, 2 and 3 on the LED matrix.
5. Implement button A forward / button B stop using the `tinybit` library.
6. Create the Excel backlog, sprint sheet and burndown sheet.

**Definition of Done:** The car powers on, the LED matrix can show 1/2/3,
the car moves and stops, and the sprint artefacts are committed.

## Sprint 2 - Vision and UART

**Time-box:** Days 4-6

**Sprint goal:** Recognise up to three faces on the K210 and send the
recognised ID to the micro:bit.

**Selected stories:** US-04, US-05, US-07

**Tasks:**

1. Verify the SD card and the three vendor .kmodel files.
2. Load the face-detection, landmark and feature-extraction models on the K210.
3. Implement face detection, alignment and feature extraction.
4. Implement BOOT-key enrolment of three faces.
5. Implement the K210-to-micro:bit UART frame protocol.
6. Parse `$08Y01#` / `$08Y02#` / `$08Y03#` on the micro:bit and display the number.
7. Test unknown-face (`NO`) handling.

**Definition of Done:** Three faces can be enrolled; recognised faces are
shown as 1/2/3 on the micro:bit; unknown faces show NO.

## Sprint 3 - Protection, integration and delivery

**Time-box:** Days 7-9

**Sprint goal:** Add face-data hashing, complete integration testing and
prepare the submission artefacts.

**Selected stories:** US-06, US-09, US-10

**Tasks:**

1. Hash the enrolled/matched face feature vectors with SHA-256.
2. Write digests to `/sd/face_hashes.txt`; ensure raw images are not saved.
3. Run the full integration test and record evidence.
4. Record the five-minute demonstration video.
5. Prepare the presentation and technical report.
6. Complete the socio-technical analysis, career development plan and
   burndown charts.
7. Merge all role branches into `main`.

**Definition of Done:** The complete robot demonstration works, the hash
log is produced, the video is uploaded to Bilibili, the report and
presentation are complete, and all role branches remain in the repository.

## Ceremonies

- **Sprint planning:** select stories and tasks for each sprint.
- **Short daily check:** inspect progress and blockers.
- **Sprint review:** demonstrate the working increment.
- **Sprint retrospective:** record what went well and what to improve.

## Time-boxing rule

Each sprint is limited to three days. Stories that are not completed move
to the next sprint or to the product backlog.

## Branch and merge policy

Each role uses its own branch. The branches are merged into `main` with
non-fast-forward merges when the final version is ready. The branches are
kept after the merge.
