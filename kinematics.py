import math

def forward_kinematics(l1, l2, theta1_deg, theta2_deg):
    """Return the X, Y tool position of a 2-link planar arm."""
    t1 = math.radians(theta1_deg)
    t2 = math.radians(theta2_deg)
    x = l1 * math.cos(t1) + l2 * math.cos(t1 + t2)
    y = l1 * math.sin(t1) + l2 * math.sin(t1 + t2)
    return x, y

if __name__ == "__main__":
    L1, L2 = 300, 250  # link lengths in mm
    for j1, j2 in [(0, 0), (45, 45), (90, -90)]:
        x, y = forward_kinematics(L1, L2, j1, j2)
        print(f"J1={j1:>4} J2={j2:>4} -> X={x:7.1f} Y={y:7.1f} mm")
        