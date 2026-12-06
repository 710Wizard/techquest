# Ticket 1: a new support technician

Create a user called **ana** and a group called **support**, and add ana to the group.

Useful commands:

```
useradd -m -s /bin/bash ana
groupadd support
usermod -aG support ana
id ana
```{{exec}}

`-aG` means **append** to the group. Without `-a`, `usermod -G` replaces the user's other groups, a classic mistake.
