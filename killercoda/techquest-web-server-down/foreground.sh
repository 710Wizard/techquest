#!/bin/bash
echo "Preparing the broken server, please wait..."; while [ ! -f /tmp/tq-ready ]; do sleep 1; done; clear; echo "Ready. Users report: the intranet site is down."
