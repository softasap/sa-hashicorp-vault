import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_vault_binary(host):
    f = host.file('/usr/local/bin/vault')

    assert f.exists
    assert f.is_symlink


def test_service_running_and_enabled(host):
    assert not host.ansible(
        "service",
        "name=vault-server enabled=true state=started")['changed']


def test_api_listens_on_8200(host):
    assert host.socket("tcp://8200").is_listening
