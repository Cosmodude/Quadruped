"""Check a suspended front-right leg against the V1 CAD. No servo output."""
import math
from leg import L, R, cq, pose

# Angles in degrees. Positive bend is the magnitude of the negative CAD knee angle.
POSES = [
    ("Neutral", 22, 44),
    ("Back", 18, 44),
    ("Lift", 24, 56),
    ("Swing", 32, 56),
    ("Plant", 26, 44),
]


def toe(hip, bend):
    point = cq.Vertex.makeVertex(0, -R, 0)
    return pose(point, 2, hip, -bend).Center()


def main():
    neutral = toe(22, 44)
    points = {}
    print("Pose      hip  bend    dx mm    dy mm")
    for name, hip, bend in POSES:
        point = toe(hip, bend)
        # Independently check the two-link equations against the CAD transform.
        h, s = math.radians(hip), math.radians(hip - bend)
        x = L * math.sin(h) + R * math.sin(s)
        y = -L * math.cos(h) - R * math.cos(s)
        if math.hypot(x - point.x, y - point.y) > 1e-6:
            raise ValueError(f"{name}: CAD and planar equations disagree")
        delta = point - neutral
        points[name] = delta
        print(f"{name:8} {hip:4} {bend:5} {delta.x:8.2f} {delta.y:8.2f}")
    travel = points["Plant"].x - points["Back"].x
    lift = min(points[key].y for key in ("Lift", "Swing"))
    if not 11 < travel < 12 or not 3.5 < lift < 4.5:
        raise ValueError("Recheck the documented V1 travel and lift")


if __name__ == "__main__":
    main()
