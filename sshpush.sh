#!/bin/bash
# sshpush.sh — run git-upload-pack over SSH with the right key
ssh -i '/c/Users/Nathans first comput/knox/id_ed25519' \
    -o BatchMode=yes \
    -o StrictHostKeyChecking=no \
    git@github.com \
    'git-upload-pack Aluminary/knox-demand.git'

