# hello-robot

Forward kinematics for a 2-link planar robot arm, written in Python.

Given link lengths and joint angles (J1, J2), it calculates the X/Y position of the tool tip. This is the same math a robot controller runs when you jog in joint mode and the teach pendant shows world coordinates.

## Run it

```
py kinematics.py
```

## Output

```
J1=   0 J2=   0 -> X=  550.0 Y=    0.0 mm
J1=  45 J2=  45 -> X=  212.1 Y=  462.1 mm
J1=  90 J2= -90 -> X=  250.0 Y=  300.0 mm
```

## Next steps

- Inverse kinematics (X/Y → joint angles)
- Plot the arm with matplotlib
- Extend to a 6-axis arm
