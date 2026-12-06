#!/bin/bash
[ -f /root/incident.txt ] && [ "$(grep -c . /root/incident.txt)" -ge 4 ]
