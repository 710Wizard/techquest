#!/bin/bash
id ana >/dev/null 2>&1 && getent group support >/dev/null && id -nG ana | tr ' ' '\n' | grep -qx support
