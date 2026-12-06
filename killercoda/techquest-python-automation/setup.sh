#!/bin/bash
L=/var/log/tq-auth.log; : > $L
for i in 1 2 3 4 5; do echo "Dec  6 0$i:1$i:02 srv sshd[1$i]: Failed password for root from 203.0.113.5 port 22 ssh2" >> $L; done
for i in 1 2 3; do echo "Dec  6 0$i:2$i:02 srv sshd[2$i]: Failed password for admin from 198.51.100.7 port 22 ssh2" >> $L; done
echo "Dec  6 04:00:02 srv sshd[300]: Failed password for ana from 192.0.2.44 port 22 ssh2" >> $L
echo "Dec  6 04:05:12 srv sshd[301]: Accepted password for ana from 192.0.2.44 port 22 ssh2" >> $L
