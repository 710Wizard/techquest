#!/bin/bash
fallocate -l 60M /var/log/inventory-sync.log 2>/dev/null || dd if=/dev/zero of=/var/log/inventory-sync.log bs=1M count=60 status=none
