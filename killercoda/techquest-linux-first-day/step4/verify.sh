#!/bin/bash
systemctl is-active --quiet nginx && systemctl is-enabled --quiet nginx
