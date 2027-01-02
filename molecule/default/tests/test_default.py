import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_watchman_binary(host):
    watchman = host.run('/usr/local/bin/watchman --version')
    assert watchman.rc == 0
    assert watchman.stdout.strip()[0].isdigit()


def test_watchman_service_unit(host):
    f = host.file('/etc/systemd/system/watchman.service')

    assert f.exists
    assert f.contains('watchman --foreground')
