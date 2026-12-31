#!/usr/bin/env bash
# Provision the example single-node Vault server onto a reachable host with
# plain ansible-playbook (env-driven, no hardcoded credentials).
#
# Env overrides:
#   BOX_ADDRESS  target host (default 192.168.0.21)
#   BOX_USER     ssh user    (default from `whoami`)
set -euo pipefail

BOX_ADDRESS="${BOX_ADDRESS:-192.168.0.21}"
BOX_USER="${BOX_USER:-$(whoami)}"

ansible-playbook -i "${BOX_ADDRESS}," -u "${BOX_USER}" --become box.yml
