#!/bin/bash
[ -d /srv/support ] && [ "$(stat -c '%U:%G %a' /srv/support)" = "root:support 2770" ]
