# Product Backlog

Project: RobotProject2 - Using Agile with micro:bit Robot (Face Recognition)

## Epics

1. Robot platform and movement
2. LED number display
3. K210 face recognition
4. Face-to-number mapping and UART communication
5. Face data protection
6. Agile process and documentation

## User stories

| ID | Epic | User story | Acceptance criteria | Priority | Estimate | Sprint |
|---|---|---|---|---|---|---|
| US-01 | Robot platform | As a developer, I want to assemble the micro:bit and Tinybit car so that the robot can run a Python program. | The micro:bit is mounted on the Tinybit board; the car powers on; a Python program runs. | High | 3 | 1 |
| US-02 | LED display | As a user, I want the micro:bit LED matrix to show the numbers 1, 2 and 3 so that face identities are visible. | The LED matrix displays 1, 2 and 3 on demand. | High | 3 | 1 |
| US-03 | Robot movement | As a developer, I want the Tinybit car to move and stop so that the robot can be demonstrated. | Button A drives forward for 0.8 seconds and stops; button B stops the car. | High | 5 | 1 |
| US-04 | Face recognition | As a developer, I want the K210 to detect and recognise up to three faces using pretrained models. | The K210 loads the three .kmodel files and detects a face; the LCD shows a face rectangle. | High | 8 | 2 |
| US-05 | Face mapping | As a user, I want each recognised face to be mapped to a number so that the correct number is displayed. | Face IDs 01/02/03 are sent to the micro:bit and displayed as 1/2/3. | High | 5 | 2 |
| US-06 | Face data protection | As a privacy-conscious user, I want recognised face features to be hashed so that raw face images are not stored. | A SHA-256 digest is produced for each enrolled/matched feature and written to /sd/face_hashes.txt; no raw face images are saved. | High | 5 | 3 |
| US-07 | UART link | As a developer, I want the K210 to send face results over UART so that the micro:bit can display them. | Frames `$08Y01#`, `$08Y02#`, `$08Y03#`, `$08N-1#` and `$08N-2#` are received by the micro:bit. | High | 3 | 2 |
| US-08 | Agile process | As a team member, I want sprint plans, user stories and a burndown chart so that the Agile process can be evidenced. | Three sprints are time-boxed; the backlog, sprint plan and burndown data are in the Excel workbook. | Medium | 3 | 1 |
| US-09 | Integration | As a user, I want the complete face-recognition robot to work so that the project can be demonstrated in a video. | Recognised faces show 1/2/3; an unknown face shows NO; the car can move. | High | 5 | 3 |
| US-10 | Documentation | As a team member, I want a technical report, presentation and five-minute video so that the project can be submitted. | The report contains the required sections, screenshots and source-code links; the Bilibili video is linked. | Medium | 5 | 3 |

Total estimated effort: 45 story points.

## Prioritisation notes

The stories are ordered by the value of a working demonstration. The K210
face recognition and the face-to-number mapping are highest priority because
they are the core of the project. Motor control is needed for the robot
demonstration but is simpler than the vision pipeline. Face-data hashing and
documentation are delivered after the working recognition loop is stable.
