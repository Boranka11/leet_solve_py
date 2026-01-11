from imutils.video import VideoStream
from imutils.video import FPS
import argparse
import imutils
import time
import cv2
ap = argparse.ArgumentParser()
ap.add_argument("-v", "--video", type=str,help=" ")
ap.add_argument("-t", "--tracker", type=str, default="mosse",
                help="OpenCV tracker type (csrt, kcf, mosse, mil, etc.)")
args = vars(ap.parse_args())
(major, minor, subminor) = cv2.__version__.split(".")
OPENCV_OBJECT_TRACKERS = {
    "csrt": cv2.legacy.TrackerCSRT_create,
    "kcf": cv2.legacy.TrackerKCF_create,
    "boosting": cv2.legacy.TrackerBoosting_create,
    "mil": cv2.legacy.TrackerMIL_create,
    "tld": cv2.legacy.TrackerTLD_create,
    "medianflow": cv2.legacy.TrackerMedianFlow_create,
    "mosse": cv2.legacy.TrackerMOSSE_create
}
if int(major) == 3 and int(minor) < 3:
    tracker = cv2.Tracker_create("MOSSE")
else:
    tracker = OPENCV_OBJECT_TRACKERS[args["tracker"]]()
initBB = None

if not args.get("video", False):
    vs = VideoStream(src=0).start()
    time.sleep(1.0)

else:
    vs = cv2.VideoCapture(args["video"])
fps = None
while True:
    frame = vs.read()
    frame = frame[1] if args.get("video",False) else frame
    if frame is None:
        break
    frame = imutils.resize(frame, width=500)
    (H, W) = frame.shape[:2]
    if initBB is not None:
        (success, box) = tracker.update(frame)
        if success:
            (x,y,w,h) = [int(v)for v in box]
            cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
        else:
            cv2.putText(frame,"Track failure",(50,80), cv2.FONT_HERSHEY_PLAIN,1,(255,255,255),2)
            fps.update()
            fps.stop()
            info = [("Trackers", args["tracker"]), ("FPS", f"{fps.fps():.2f}")]
            for (i,(k,v)) in enumerate(info):
                text = f"{k}:{v}"
                cv2.putText(frame, text, (10, H - ((i * 20) + 20)),2)
    cv2.imshow("Tracking", frame)
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        initBB = cv2.selectROI("traccking", frame, fromCenter=False, showCrosshair=True)
        tracker.init(frame,initBB)
        fps= FPS().start()
    elif key == 27:
        break
if not args.get("video", False):
    vs.stop()
else:
    vs.release()

cv2.destroyAllWindows()