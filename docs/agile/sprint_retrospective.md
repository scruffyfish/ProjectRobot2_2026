# Sprint Retrospective

Project: RobotProject2 - Using Agile with micro:bit Robot (Face Recognition)

## What went well

- The micro:bit V2 and Tinybit car were available and the motor library
  worked after the Tinybit MicroPython V2 firmware was installed.
- The K210 camera, LCD and SD-card models could be tested independently.
- The UART protocol between the K210 and the micro:bit was simple and
  allowed the visible number display to be tested separately from the
  vision pipeline.
- The face-recognition pipeline used pretrained models, which avoided a
  long training phase.
- The SHA-256 requirement was implemented by hashing the face feature
  vectors and writing a digest log without saving raw face images.

## What was difficult

- The first K210 module had a damaged TF card slot and card, so the
  original K210-side recognition could not load its models. A replacement
  K210 with a working SD card was used.
- Copying `main.py` to the micro:bit through the Windows MICROBIT drive did
  not reliably persist. The file was written through the micro:bit REPL
  instead.
- Face detection is sensitive to lighting, distance and face size. A face
  must be clearly visible and the BOOT key should only be pressed while the
  face rectangle is shown.
- Large serial output from the K210 was truncated by the IDE terminal, so
  the SD-card files were read through the computer serial port with a
  chunked transfer.

## Improvements for the next sprint

1. Keep the camera at a fixed distance and use consistent lighting during
   enrolment.
2. Test the UART link with a known frame before testing face recognition.
3. Back up the SD-card contents before changing programs.
4. Use the card reader for large SD-card files and the UART/REPL only for
   small files.
5. Record short video evidence after each completed sprint rather than
   only at the end.

## Action items

| Action | Owner | Status |
|---|---|---|
| Verify all three enrolled face IDs on the micro:bit | Developer | Done |
| Verify the SHA-256 log file exists | Developer | Done |
| Record the five-minute demonstration video | Product Owner / Developer | Planned |
| Merge all role branches into `main` | Scrum Master | Done |
| Complete the technical report and presentation | Product Owner | Planned |
