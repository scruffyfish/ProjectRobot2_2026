# Run from CanMV IDE on the K210 if you want to enroll the three faces again.
# It removes only this project's feature/hash files.
# The vendor files in /sd/KPU are not touched.

import os

for path in ("/sd/face_features.txt", "/sd/face_hashes.txt"):
    try:
        os.remove(path)
        print("removed", path)
    except Exception as exc:
        print("skip", path, exc)
