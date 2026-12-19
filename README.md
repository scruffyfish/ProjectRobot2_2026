# Project Robot2 - Using Agile with micro:bit Robot

## Project overview

This project is an Agile-based face-recognition robot built with:

- a **micro:bit V2** and a **Yahboom Tinybit** car
- a **Yahboom K210** vision module with an SD card
- Python code on both the K210 and the micro:bit

The K210 performs local face detection, face recognition and SHA-256
hashing of face features. It sends the recognised face ID to the micro:bit
over UART. The micro:bit displays the matching number on its LED matrix and
can drive the Tinybit car.

The recognition models are the vendor-provided pretrained models already
stored on the K210 SD card. The application code, serial protocol, face
enrolment, number mapping, hashing integration and micro:bit receiver were
written for this project.

## Hardware and wiring

- Yahboom K210 module with a working SD card
- micro:bit V2 with Yahboom Tinybit MicroPython V2 firmware
- Yahboom Tinybit car

The car's existing K210-to-micro:bit UART link is used:

```text
K210 TX -> micro:bit P2
K210 RX -> micro:bit P1
GND common
```

## SD-card model paths

The K210 expects these vendor model files (note the spelling
`face_recognization`):

```text
/sd/KPU/yolo_face_detect/face_detect_320x240.kmodel
/sd/KPU/face_recognization/ld5.kmodel
/sd/KPU/face_recognization/feature_extraction.kmodel
```

The K210 application is deployed as:

```text
/sd/main.py
```

The micro:bit application is deployed as:

```text
main.py
```

## Repository layout

```text
src/k210/main.py             K210 face recognition, hashing and UART output
src/k210/reset_features.py   remove the three enrolled faces
src/microbit/main.py         micro:bit UART receiver, display and car control
tools/flash_microbit_repl.py helper for writing main.py through the micro:bit REPL
docs/agile/                  product backlog, sprint plan and retrospective
agile/ProjectRobot2_Agile.xlsx  user stories, sprint plan and burndown charts
```

## Behaviour

- Recognised face 1, 2 or 3: micro:bit LED matrix shows `1`, `2` or `3`
- Unknown face: micro:bit shows `NO`
- No face: micro:bit clears the display
- micro:bit button A: drive forward for about 0.8 seconds, then stop
- micro:bit button B: stop

## Face enrolment

1. Point the K210 camera at one person's face.
2. Press the K210 BOOT key once while the face is visible.
3. Wait for the K210 LCD to show `ENROLLED 1/3`.
4. Repeat for the second and third people.
5. The features are saved to `/sd/face_features.txt`; the SHA-256 digests
   are saved to `/sd/face_hashes.txt`.

To enrol the faces again, run `src/k210/reset_features.py` from CanMV IDE
or delete the two files with a card reader.

## Face data protection

Raw face images are not written to the SD card. The system stores the face
feature vectors needed for recognition and SHA-256 digests of those
features. The digest log is `/sd/face_hashes.txt`.

## Agile process

The `docs/agile/` folder and `agile/ProjectRobot2_Agile.xlsx` contain the
Scrum process artefacts:

- product backlog and user stories
- three time-boxed sprints
- planned and actual burndown data
- sprint retrospective

The repository uses three role branches that are merged into `main` and
kept:

- `product-owner`
- `scrum-master`
- `developer`

## Build and run

1. Deploy `src/k210/main.py` to `/sd/main.py` on the K210 SD card.
2. Deploy `src/microbit/main.py` to the micro:bit as `main.py`.
3. Insert the SD card into the K210 and power both boards.
4. Enroll up to three faces using the K210 BOOT key.
5. Show a face to the camera and check the number on the micro:bit.
