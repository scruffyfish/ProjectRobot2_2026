# Project Robot2 - K210 face recognition node
#
# Run from /sd/main.py on the Yahboom K210 module.
# Models are the official Yahboom/Kendryte pretrained models:
#   /sd/KPU/yolo_face_detect/face_detect_320x240.kmodel
#   /sd/KPU/face_recognization/ld5.kmodel
#   /sd/KPU/face_recognization/feature_extraction.kmodel
#
# Press the K210 BOOT key while one face is in view to enroll it.
# Up to three faces are stored.  Features are hashed with SHA-256 and
# never stored as raw face images.

import sensor
import image
import lcd
import time
import gc
import ubinascii
import uhashlib
import ustruct

from maix import KPU, GPIO
from fpioa_manager import fm
from board import board_info
from modules import ybserial

# ---------------------------------------------------------------- configuration
FACE_DETECT_MODEL = "/sd/KPU/yolo_face_detect/face_detect_320x240.kmodel"
LANDMARK_MODEL = "/sd/KPU/face_recognization/ld5.kmodel"
FEATURE_MODEL = "/sd/KPU/face_recognization/feature_extraction.kmodel"

FEATURE_FILE = "/sd/face_features.txt"
HASH_FILE = "/sd/face_hashes.txt"

MAX_FACES = 3
THRESHOLD = 80.5
CROP_MARGIN = 0.05

serial = ybserial()

# ------------------------------------------------------------------- init
lcd.init()
lcd.clear(lcd.BLUE)

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)
sensor.skip_frames(time=100)
clock = time.clock()

feature_img = image.Image(size=(64, 64), copy_to_fb=False)
feature_img.pix_to_ai()

FACE_PIC_SIZE = 64
dst_point = [
    (int(38.2946 * FACE_PIC_SIZE / 112), int(51.6963 * FACE_PIC_SIZE / 112)),
    (int(73.5318 * FACE_PIC_SIZE / 112), int(51.5014 * FACE_PIC_SIZE / 112)),
    (int(56.0252 * FACE_PIC_SIZE / 112), int(71.7366 * FACE_PIC_SIZE / 112)),
    (int(41.5493 * FACE_PIC_SIZE / 112), int(92.3655 * FACE_PIC_SIZE / 112)),
    (int(70.7299 * FACE_PIC_SIZE / 112), int(92.2041 * FACE_PIC_SIZE / 112)),
]

anchor = (
    0.1075, 0.126875, 0.126875, 0.175, 0.1465625, 0.2246875,
    0.1953125, 0.25375, 0.2440625, 0.351875, 0.341875, 0.4721875,
    0.5078125, 0.6696875, 0.8984375, 1.099687, 2.129062, 2.425937,
)

detector = KPU()
detector.load_kmodel(FACE_DETECT_MODEL)
detector.init_yolo2(
    anchor, anchor_num=9, img_w=320, img_h=240, net_w=320, net_h=240,
    layer_w=10, layer_h=8, threshold=0.7, nms_value=0.2, classes=1,
)

landmark = KPU()
landmark.load_kmodel(LANDMARK_MODEL)

feature_kpu = KPU()
feature_kpu.load_kmodel(FEATURE_MODEL)

# --------------------------------------------------------------- storage
record_ftrs = []


def load_features():
    try:
        with open(FEATURE_FILE, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                raw = ubinascii.a2b_base64(line)
                values = ustruct.unpack("<%df" % (len(raw) // 4), raw)
                record_ftrs.append(list(values))
                if len(record_ftrs) >= MAX_FACES:
                    break
    except Exception as exc:
        print("feature load:", exc)


def digest_feature(feature):
    raw = ustruct.pack("<%df" % len(feature), *feature)
    digest = uhashlib.sha256(raw).digest()
    return ubinascii.hexlify(digest).decode()


def save_features():
    with open(FEATURE_FILE, "w") as f:
        for feature in record_ftrs:
            raw = ustruct.pack("<%df" % len(feature), *feature)
            f.write(ubinascii.b2a_base64(raw).decode().strip())
            f.write("\n")
    with open(HASH_FILE, "w") as f:
        for index, feature in enumerate(record_ftrs):
            f.write("enroll %d %s\n" % (index + 1, digest_feature(feature)))


load_features()

# --------------------------------------------------------------- board key
enroll_request = False


def on_boot_pressed(*args):
    global enroll_request
    enroll_request = True


fm.register(board_info.BOOT_KEY, fm.fpioa.GPIOHS0)
boot_key = GPIO(GPIO.GPIOHS0, GPIO.IN)
boot_key.irq(on_boot_pressed, GPIO.IRQ_RISING, GPIO.WAKEUP_NOT_SUPPORT)

# --------------------------------------------------------------- vision code
def expand_box(x, y, w, h, scale):
    x1 = int(x - scale * w)
    y1 = int(y - scale * h)
    x2 = int(x + w + scale * w)
    y2 = int(y + h + scale * h)
    if x1 < 1:
        x1 = 1
    if y1 < 1:
        y1 = 1
    if x2 > 319:
        x2 = 319
    if y2 > 239:
        y2 = 239
    return x1, y1, x2 - x1 + 1, y2 - y1 + 1


def extract_feature(img, rect):
    x1, y1, cw, ch = expand_box(rect[0], rect[1], rect[2], rect[3], CROP_MARGIN)
    face_cut = img.cut(x1, y1, cw, ch)
    face_cut_128 = face_cut.resize(128, 128)
    face_cut_128.pix_to_ai()

    points_out = landmark.run_with_output(face_cut_128, getlist=True)
    key_points = []
    for j in range(5):
        px = int(KPU.sigmoid(points_out[2 * j]) * cw + x1)
        py = int(KPU.sigmoid(points_out[2 * j + 1]) * ch + y1)
        if px < 0:
            px = 0
        elif px > 319:
            px = 319
        if py < 0:
            py = 0
        elif py > 239:
            py = 239
        key_points.append((px, py))

    transform = image.get_affine_transform(key_points, dst_point)
    image.warp_affine_ai(img, feature_img, transform)
    return feature_kpu.run_with_output(feature_img, get_feature=True)


def identify(feature):
    best_index = -1
    best_score = THRESHOLD
    for index in range(len(record_ftrs)):
        score = detector.feature_compare(record_ftrs[index], feature)
        if score > best_score:
            best_index = index
            best_score = score
    return best_index, best_score


# --------------------------------------------------------------- main loop
last_log_id = -1
last_log_time = 0

while True:
    gc.collect()
    clock.tick()
    img = sensor.snapshot()

    detector.run_with_output(img)
    faces = detector.regionlayer_yolo2()

    status = "Show face"
    label = "No face"
    hint = "BOOT: enroll %d/3" % len(record_ftrs)
    color = (255, 255, 255)

    if not faces:
        serial.send("$08N-2#")
    else:
        # Use the largest detected face when more than one is visible.
        faces.sort(key=lambda item: item[2] * item[3], reverse=True)
        rect = faces[0]
        img.draw_rectangle(rect[0], rect[1], rect[2], rect[3], color=(0, 255, 0))

        want_enroll = enroll_request
        enroll_request = False

        try:
            feature = extract_feature(img, rect)
        except Exception as exc:
            status = "Extract error"
            label = str(exc)[:18]
            feature = None

        if feature is not None:
            index, score = identify(feature)
            enrolled_now = False

            if want_enroll and len(record_ftrs) < MAX_FACES:
                if index < 0:
                    record_ftrs.append(feature)
                    index = len(record_ftrs) - 1
                    score = 100.0
                    enrolled_now = True
                    save_features()
                    status = "ENROLLED %d/3" % len(record_ftrs)
                    label = "ID %d" % len(record_ftrs)
                    print("enrolled %d hash %s" % (
                        len(record_ftrs), digest_feature(feature)))
                else:
                    status = "Already enrolled"
                    label = "ID %d" % (index + 1)
            elif want_enroll and len(record_ftrs) >= MAX_FACES:
                status = "Storage full"
                label = "Delete feature file"

            if index >= 0:
                face_id = index + 1
                serial.send("$08Y%02d#" % face_id)
                hash_text = digest_feature(feature)
                if index != last_log_id or time.ticks_diff(
                        time.ticks_ms(), last_log_time) > 3000:
                    try:
                        with open(HASH_FILE, "a") as f:
                            f.write("match %d %.1f %s\n" % (
                                face_id, score, hash_text))
                    except Exception as exc:
                        print("hash log:", exc)
                    last_log_id = index
                    last_log_time = time.ticks_ms()
                if not enrolled_now:
                    status = "Recognized"
                    label = "ID %d score %.1f" % (face_id, score)
                color = (0, 255, 0)
                hint = "H " + hash_text[:12]
            else:
                serial.send("$08N-1#")
                status = "Unknown face"
                label = "score %.1f" % score
                hint = "Press BOOT to enroll"

    img.draw_string(2, 2, "Saved %d/3" % len(record_ftrs),
                    color=(255, 255, 0), scale=2)
    img.draw_string(2, 28, status, color=(255, 255, 0), scale=2)
    img.draw_string(2, 54, label, color=color, scale=2)
    img.draw_string(2, 80, hint, color=(255, 160, 0), scale=1)
    lcd.display(img)

    if faces:
        time.sleep_ms(5)
    gc.collect()
